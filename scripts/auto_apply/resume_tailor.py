"""Tailors a resume to one job posting. Every decision is made by a language model; code only applies the edits the model names.

    python resume_tailor.py tailor < request.json

The request (JSON on stdin) holds the source resume's Markdown, the job (title, company, description), the candidate's own
facts about skills the resume does not yet show (optional), and where to write the files. The last line of output is the
result: the tailored Markdown, the edits that were applied, the edits that were dropped and why, and the skill gaps.

Two model passes, both with no tools:
  1. The tailor proposes edits. Each edit quotes the exact source text it replaces (`before`) and gives the new text (`after`).
     A skill the job wants and the resume already shows is named with the job's own term. A skill the resume does not show is
     elaborated only from evidence the resume or the candidate's facts contain; otherwise it becomes a question for the candidate.
  2. An auditor checks every edit against the source resume and the candidate's facts. An edit it cannot support is dropped.

Code checks only the mechanics: that `before` is really in the text when the edit is applied, and that the output has the
expected shape. What is kept, and what is worded how, is the model's decision.
"""

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from system2 import _claude  # noqa: E402  the headless Claude call: no tools, no MCP servers, structured output

EDIT_SCHEMA = {
    "type": "object",
    "properties": {
        "edits": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "section": {"type": "string"},
                    "kind": {"type": "string", "enum": ["keyword", "gap_elaboration"]},
                    "before": {"type": "string"},
                    "after": {"type": "string"},
                    "why": {"type": "string"},
                },
                "required": ["section", "kind", "before", "after", "why"],
            },
        },
        "gaps": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "skill": {"type": "string"},
                    "status": {"type": "string", "enum": ["elaborated", "needs_candidate"]},
                    "question": {"type": "string"},
                    "closest_evidence": {"type": "string"},
                },
                "required": ["skill", "status", "question", "closest_evidence"],
            },
        },
    },
    "required": ["edits", "gaps"],
}

AUDIT_SCHEMA = {
    "type": "object",
    "properties": {
        "verdicts": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "index": {"type": "integer"},
                    "supported": {"type": "boolean"},
                    "reason": {"type": "string"},
                },
                "required": ["index", "supported", "reason"],
            },
        }
    },
    "required": ["verdicts"],
}

TAILOR_RULES = """You tailor a candidate's resume to one job posting. The resume and the candidate's facts are the only truth.

Return edits. Each edit replaces one exact passage of the resume:
- `before` must be copied character for character from the resume, a phrase or a whole bullet. Never paraphrase `before`.
- `after` is the replacement, in the same Markdown form.
- `section` names the resume section the passage is in.
- `why` says, in one sentence, what the edit does for this job.

Two kinds of edit:
1. kind "keyword": the resume already shows the skill or experience the job asks for. Rewrite the passage so it uses the job's own
   term for that skill (for example the job says "distributed systems" and the resume says "event-driven pipelines"). Keep every
   claim the passage makes. Add nothing new. Never replace a precise term with a vaguer one: "fault-tolerant" stays precise, and
   a swap is only an improvement when it says the same thing in the job's words.
2. kind "gap_elaboration": the job asks for a skill the resume does not show. Elaborate it only if the resume or the candidate's
   facts contain real evidence for it, and name only tools and results that appear there. State the closest real work plainly.
   Never write that the candidate has a skill, tool, employer, date or metric that neither the resume nor the facts contain.

Never change a job title, company name or date. Never add a tool, certification or metric that is not in the source.
Keep the resume to its current length.

For every job skill or experience the resume does not show, add a gap entry:
- status "elaborated" when you made a gap_elaboration edit for it;
- status "needs_candidate" otherwise.

Write a needs_candidate question the way a product manager would ask a candidate, in three parts:
1. Name what the role needs, in plain words.
2. Name the closest experience the resume does show, and set closest_evidence to that passage copied character for character.
3. Ask whether the candidate did the specific thing the role needs, and what a yes would look like (which tool, what it covered,
   how often, how large). A worked example: a role needs infrastructure-as-code; the resume shows Kubernetes clusters on GKE. The
   question: "This role needs infrastructure-as-code. Your resume shows Kubernetes clusters on GKE. Did you write the cluster or
   cloud setup as code, for example with Terraform or Pulumi? If so, which tool, and what did it manage?"
If the resume has nothing close, closest_evidence is an empty string and the question asks plainly whether the candidate has
the experience at all. The question must never state the answer, and it must never assume the candidate has the skill.
"""

AUDIT_RULES = """You audit edits to a candidate's resume. For each numbered edit, decide whether its `after` text is supported.

An edit is supported only when every claim in `after` appears in the source resume or in the candidate's facts, with the same
meaning. A keyword edit is supported when the source already describes that same work, even under a different name. A gap
elaboration is supported only when the evidence it relies on is in the source or the facts, and it names no tool, employer,
date or metric the source and facts do not contain.

Give the index of each edit, supported true or false, and one sentence of reason. Judge every edit; do not skip any.
"""


def _job_block(job: dict) -> str:
    description = (job.get("description") or "").strip()[:6000]
    return f"Job title: {job.get('title', '')}\nCompany: {job.get('company', '')}\nJob description:\n{description}"


def _facts_block(facts: list[str]) -> str:
    if not facts:
        return "Candidate's facts: none supplied."
    return "Candidate's facts (true, supplied by the candidate):\n" + "\n".join(f"- {fact}" for fact in facts)


def propose(resume_md: str, job: dict, facts: list[str]) -> dict | None:
    prompt = (
        f"{TAILOR_RULES}\n\n{_job_block(job)}\n\n{_facts_block(facts)}\n\n"
        f"RESUME (Markdown):\n<<<\n{resume_md}\n>>>\n\nReturn the edits and the gaps."
    )
    return _claude(prompt, EDIT_SCHEMA, "resume_tailor")


def audit(resume_md: str, facts: list[str], edits: list[dict]) -> dict | None:
    numbered = "\n".join(
        f"[{index}] kind={edit['kind']} section={edit['section']}\n  before: {edit['before']}\n  after: {edit['after']}"
        for index, edit in enumerate(edits)
    )
    prompt = (
        f"{AUDIT_RULES}\n\n{_facts_block(facts)}\n\nSOURCE RESUME (Markdown):\n<<<\n{resume_md}\n>>>\n\n"
        f"EDITS TO AUDIT:\n{numbered}\n\nReturn one verdict per edit."
    )
    return _claude(prompt, AUDIT_SCHEMA, "resume_audit")


def apply_edits(source: str, edits: list[dict]) -> tuple[str, list[dict], list[dict]]:
    """Applies edits in order. An edit whose `before` text is not in the text at that point is recorded as dropped."""
    text = source
    applied, dropped = [], []
    for edit in edits:
        if edit["before"] and edit["before"] in text and edit["before"] != edit["after"]:
            text = text.replace(edit["before"], edit["after"], 1)
            applied.append(edit)
        else:
            dropped.append({**edit, "dropped_because": "the quoted text is not in the resume at this point"})
    return text, applied, dropped


def tailor(request: dict) -> dict:
    source = request["resume_md"]
    job = request["job"]
    facts = [fact.strip() for fact in request.get("candidate_facts", []) if fact and fact.strip()]

    proposal = propose(source, job, facts)
    if not proposal:
        return {"status": "failed", "error": "the model did not return edits"}
    edits = proposal.get("edits", [])
    gaps = proposal.get("gaps", [])

    verdicts = {}
    if edits:
        judged = audit(source, facts, edits) or {}
        verdicts = {verdict["index"]: verdict for verdict in judged.get("verdicts", [])}
    supported, rejected = [], []
    for index, edit in enumerate(edits):
        verdict = verdicts.get(index)
        if verdict and verdict["supported"]:
            supported.append(edit)
        else:
            reason = verdict["reason"] if verdict else "the auditor returned no verdict for this edit"
            rejected.append({**edit, "dropped_because": f"audit: {reason}"})

    tailored, applied, mechanical = apply_edits(source, supported)
    for gap in gaps:
        # The evidence a question points at must be a real passage of the resume; anything else is not shown as evidence.
        if gap.get("closest_evidence") and gap["closest_evidence"] not in source:
            gap["closest_evidence"] = ""
    # A skill stays "elaborated" only when an applied edit names it. Otherwise it goes back to a question for the candidate.
    for gap in gaps:
        if gap["status"] == "elaborated" and not any(
            edit["kind"] == "gap_elaboration" and gap["skill"].lower() in edit["after"].lower() for edit in applied
        ):
            gap["status"] = "needs_candidate"
    return {
        "status": "ok",
        "resume_md": tailored,
        "edits_applied": applied,
        "edits_dropped": rejected + mechanical,
        "gaps": gaps,
    }


def render(markdown_text: str, out_dir: Path, name: str, source_html: Path) -> dict:
    """Writes the Markdown, an HTML page in the resume's style, and a Letter PDF beside it."""
    import markdown as markdown_lib
    from playwright.sync_api import sync_playwright

    out_dir.mkdir(parents=True, exist_ok=True)
    md_path = out_dir / f"{name}.md"
    html_path = out_dir / f"{name}.html"
    pdf_path = out_dir / f"{name}.pdf"
    md_path.write_text(markdown_text, encoding="utf-8")
    style = re.search(r"<style>.*?</style>", source_html.read_text(encoding="utf-8"), re.S)
    body = markdown_lib.markdown(markdown_text, extensions=["extra", "sane_lists"])
    html_path.write_text(
        f"<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"UTF-8\"><title>{name}</title>"
        f"{style.group(0) if style else ''}</head><body><main class=\"resume\">{body}</main></body></html>",
        encoding="utf-8",
    )
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri(), wait_until="load")
        page.pdf(path=str(pdf_path), format="Letter", print_background=True, margin={"top": "0.4in", "bottom": "0.4in", "left": "0.5in", "right": "0.5in"})
        browser.close()
    return {"md": str(md_path), "html": str(html_path), "pdf": str(pdf_path)}


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] != "tailor":
        raise SystemExit("usage: resume_tailor.py tailor < request.json")
    request = json.load(sys.stdin)
    try:
        result = tailor(request)
        if result["status"] == "ok" and request.get("render"):
            files = render(result["resume_md"], Path(request["out_dir"]), request["name"], Path(request["source_html"]))
            result["files"] = files
    except Exception as error:  # the service always gets a result line
        result = {"status": "failed", "error": f"{type(error).__name__}: {str(error)[:300]}"}
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
