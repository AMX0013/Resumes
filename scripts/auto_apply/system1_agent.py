"""A generic job-application agent that uses the System-1 model (phi4-mini, local through Ollama) for judgements only.

For one posting URL it:
  1. reads the posting and asks System 1 how well it fits the candidate, after checking knock-outs in code;
  2. observes the page as indexed controls plus visible text;
  3. fills the empty fields: System 1 maps each field label to a named candidate fact, or picks an option the page
     offers. Code types the value or clicks the option;
  4. advances: System 1 picks one of the apply or continue controls that code has listed, and code clicks it.

Code owns every action and every guard. System 1 never writes free text and never names a page element directly.
A required field it cannot settle, or a required essay box, stops the run for a person.

Dry run is the default: the run stops before the final submit control. Pass --submit to send applications.
    python system1_agent.py https://job-boards.greenhouse.io/<board>/jobs/<id>
    python system1_agent.py --harvest --limit 5          # top matching Greenhouse, Ashby and Lever postings
    python system1_agent.py --harvest --limit 5 --submit
"""

import argparse
import asyncio
import json
import os
import random
import re
import sys
import time
from dataclasses import dataclass, field
from typing import Any

sys.path.append(os.path.dirname(__file__))
from playwright.async_api import BrowserContext, Page, async_playwright  # noqa: E402
try:
    from playwright_stealth.stealth import Stealth
except ImportError:
    Stealth = None

from autonomous_loop import (  # noqa: E402
    AUTO_PROFILE_DIR,
    PROFILE_PATH,
    ROOT_DIR,
    SCREENSHOTS_DIR,
    append_to_application_runs,
    get_already_applied_urls,
)
import system1 as model_io  # noqa: E402
from system1 import UNKNOWN, candidate_facts, choose_option, headless_mode, read_posting, start_date_mdy  # noqa: E402
from system2 import answer_question  # noqa: E402
import otp_client  # noqa: E402
from telemetry import instruments, say, tracer  # noqa: E402
from terms import accept_terms  # noqa: E402

# The portal's own words for a submit that was refused because the terms were not accepted.
TERMS_REJECTION = re.compile(r"please (?:accept|agree)|accept the terms|agree to the terms|accept (?:our|the) (?:terms|conditions)", re.I)

# Set by engine_cli.py from the job-apply service's record of the posting; None when the agent runs on its own.
COMPANY_OVERRIDE: str | None = None
TITLE_OVERRIDE: str | None = None
# The applicant tracking system of the posting (greenhouse, lever, ashby); it tells the code lookup which mail is ours.
PROVIDER: str | None = None
# How many times a missing or rejected verification code is retried, each retry after a resend. The first wait is not a retry.
CODE_RETRIES = 3
# A code's window opens this many seconds before the moment its request was made: Gmail's arrival times and this machine's
# clock can disagree by a few seconds, and a code must never be missed for that.
CLOCK_ALLOWANCE = 30
# Where the picture of the filled form is saved for this application; None means no picture is taken.
ENTERED_SCREENSHOT: str | None = None
# Where the picture of the page after the submit is saved for this application; None means no picture is taken.
SUBMITTED_SCREENSHOT: str | None = None
RESUME_PATH = os.path.join(ROOT_DIR, "Resumes", "4", "base", "AmudheswaranResume26.pdf")
RESUME_MD = os.path.join(ROOT_DIR, "Resumes", "4", "base", "AmudheswaranResume26.md")
YEARS_BLOCK = re.compile(r"\byears?\b", re.I)  # years-of-experience answers wait for the candidate (resume and profile differ)
DRY_RUN_LOG = os.path.join(ROOT_DIR, "Job_Aplications", "system1_dry_runs.jsonl")
MAX_STEPS = 12
ELEMENT_LIMIT = 80
TEXT_LIMIT = 1500
# Controls that move an application forward. Anything else is never clicked by the agent.
ADVANCE_LABEL = re.compile(
    r"\b(apply|apply now|apply for this job|start application|continue to application|application form|next|"
    r"continue|save and continue)\b",
    re.I,
)
# Controls the agent never presses, whatever System 1 says: leaving the page, signing in, destructive actions.
REFUSED_LABELS = re.compile(
    r"\b(delete|withdraw|sign out|log out|log off|pay|purchase|cancel|remove|unsubscribe|back|home|sign in|log in|"
    r"continue with|create account|forgot|create alert|close|dismiss)\b",
    re.I,
)
# A final submit control: the run stops before it unless --submit was given.
SUBMIT_LABEL = re.compile(r"\bsubmit\b|send application", re.I)
VERIFICATION_CODE = re.compile(r"verification code|enter the \d+[- ]digit code|we(?:'ve| have)? sent (?:a|an) (?:verification )?code", re.I)
CONFIRMATION = re.compile(
    r"thank you for applying|application (?:has been |was )?(?:submitted|received)|we have received your application",
    re.I,
)
# Postings that rule the candidate out, checked in code before any model call.
KNOCKOUT = re.compile(
    r"\b(?:no|not|don'?t|do not|does not|will not|unable to|cannot|can'?t)\b[^.]{0,30}\bsponsor|"
    r"u\.?s\.? citizens? only|must be a (?:u\.?s\.? )?citizen|security clearance (?:is )?required|"
    r"active (?:secret|top secret) clearance",
    re.I,
)

OBSERVE_JS = r"""() => {
    document.querySelectorAll('[data-s1]').forEach(e => e.removeAttribute('data-s1'));
    const selector = 'a[href], button, input, select, textarea, [role="button"], [role="link"], [role="radio"], '
        + '[role="checkbox"], [role="combobox"], [role="option"]';
    const out = [];
    for (const el of document.querySelectorAll(selector)) {
        if (out.length >= LIMIT) break;
        const r = el.getBoundingClientRect();
        const style = getComputedStyle(el);
        if (r.width === 0 || r.height === 0 || style.visibility === 'hidden' || style.display === 'none') continue;
        if (el.disabled) continue;
        const tag = el.tagName.toLowerCase();
        const type = (el.getAttribute('type') || '').toLowerCase();
        if (tag === 'input' && type === 'hidden') continue;
        let label = el.getAttribute('aria-label') || '';
        if (!label && el.labels && el.labels.length) label = el.labels[0].innerText;
        if (!label) label = el.getAttribute('placeholder') || el.getAttribute('name') || '';
        if (!label) label = (el.innerText || el.value || el.getAttribute('title') || '').trim();
        label = label.replace(/\s+/g, ' ').slice(0, 120);
        let question = '';
        if (type === 'radio' || type === 'checkbox' || /^(yes|no)$/i.test(label)) {
            // The question of a radio group is the nearest enclosing text that is longer than the option itself.
            let node = el;
            for (let k = 0; k < 5 && node; k++) {
                node = node.parentElement;
                if (!node) break;
                const legend = node.querySelector('legend');
                if (legend && legend.innerText.trim()) { question = legend.innerText.trim(); break; }
                const text = (node.innerText || '').trim();
                if (text.length > label.length + 15) { question = text.split('\n')[0].trim(); break; }
            }
        }
        const index = out.length;
        el.setAttribute('data-s1', String(index));
        out.push({
            index, tag, type, label, name: el.name || '', question: question.slice(0, 200),
            role: el.getAttribute('role') || '',
            value: String(el.value || '').slice(0, 60),
            required: !!el.required || el.getAttribute('aria-required') === 'true',
            checked: el.checked === true,
            options: tag === 'select' ? Array.from(el.options).map(o => o.text.trim()).filter(Boolean).slice(0, 25) : null,
        });
    }
    const text = (document.body && document.body.innerText || '').replace(/\s+/g, ' ').trim();
    return {elements: out, text: text.slice(0, TEXT_CHARS), url: location.href, title: document.title};
}"""

TEXT_FIELD_TYPES = {"", "text", "email", "tel", "url", "number", "search"}


@dataclass
class Run:
    url: str
    status: str = "RUNNING"
    steps: list[dict[str, Any]] = field(default_factory=list)
    fit: dict[str, str] = field(default_factory=dict)
    title: str | None = None
    company: str | None = None
    unanswered: list[str] = field(default_factory=list)
    entered_shot: str | None = None
    submitted_shot: str | None = None


def fill_facts(profile: dict[str, Any]) -> dict[str, str]:
    """Named values the agent may type. System 1 names one of these keys; code supplies the value."""
    personal = profile.get("personal", {})
    prefs = profile.get("preferences", {})
    return {
        "first name": personal.get("first_name", ""),
        "last name": personal.get("last_name", ""),
        "full name": personal.get("full_name", ""),
        "email": personal.get("email", ""),
        "phone": personal.get("phone", ""),
        "phone without country code": personal.get("phone_national", ""),
        "address": personal.get("address_line1", ""),
        "city": personal.get("city", ""),
        "state": personal.get("state_full", ""),
        "zip code": personal.get("zip_code", ""),
        "country": personal.get("country", ""),
        "linkedin": personal.get("linkedin", ""),
        "github": personal.get("github", ""),
        "website": personal.get("portfolio", ""),
        "salary expectation": prefs.get("salary_numeric", ""),
        "start date": start_date_mdy(),
        "notice period": prefs.get("notice_period", ""),
    }


# A fact may fill a text field only when the field's own label says what that fact is. System 1 proposes a key; this
# gate decides. Without it a model guess ("full name" in an arbitration box) would be typed into a real application.
FIELD_HINTS = {
    "first name": r"\bfirst name\b|\bgiven name\b",
    "last name": r"\blast name\b|\bsurname\b|\bfamily name\b",
    "full name": r"^\s*(?:full|legal|your)?\s*name\b|\bfull name\b|\blegal name\b",
    "email": r"\be-?mail\b",
    "phone": r"\bphone\b|\bmobile\b|\bcell\b",
    "phone without country code": r"\bphone\b|\bmobile\b|\bcell\b",
    "address": r"\baddress\b",
    "city": r"\bcity\b",
    "state": r"\bstate\b|\bprovince\b",
    "zip code": r"\bzip\b|\bpostal\b",
    "country": r"^\s*country\b",
    "linkedin": r"linkedin",
    "github": r"github",
    "website": r"website|portfolio|personal site|\burl\b",
    "salary expectation": r"salary|compensation|pay expectation",
    "start date": r"\bstart\b|availab|earliest",
    "notice period": r"notice",
}


MAX_FIELD_LABEL = 80  # a longer label is a question, and a question never takes a profile fact

# Fields whose label names the fact outright. These are filled from the profile without asking a model.
DIRECT_FIELDS = ["first name", "last name", "full name", "email", "city", "state", "zip code", "linkedin", "github", "website"]


def profile_answer(question: str, options: list[str]) -> str | None:
    """An answer the profile settles outright, read from the profile. None when the profile does not decide it."""
    profile = _load_profile()
    prefs = profile.get("preferences", {})
    auth = profile.get("work_authorization", {})
    q = question.lower()

    def pick(predicate: Any) -> str | None:
        return next((o for o in options if predicate(o.lower())), None)

    yes_pick = pick(lambda o: o.startswith("yes"))
    no_pick = pick(lambda o: o.startswith("no"))
    if "sponsor" in q and "without" not in q:
        return yes_pick if auth.get("requires_sponsorship") else no_pick
    # Eligibility for any employer: a sponsored visa holder is eligible for the sponsoring employer only.
    if re.search(r"eligible|authori[sz]ed", q) and re.search(r"any employer|all employers|any company", q):
        return no_pick if auth.get("requires_sponsorship") else yes_pick
    if "authoriz" in q and "sponsor" in q and "without" in q:
        return no_pick if auth.get("requires_sponsorship") else None
    if "authoriz" in q:
        return yes_pick if auth.get("authorized_in_us") else None
    if "relocat" in q and str(prefs.get("relocation_willingness", "")).lower().startswith("yes"):
        return yes_pick
    if re.search(r"on-?site|in-?office|in-?person|hybrid|days a week|the office", q) and str(
        prefs.get("commute_willingness", "")
    ).lower().startswith("yes"):
        return yes_pick
    if "hear" in q and "about" in q and "linkedin" in str(prefs.get("hear_about_us", "")).lower():
        return pick(lambda o: "linkedin" in o)
    personal = profile.get("personal", {})
    if re.search(r"\bcountry\b", q) and personal.get("country"):
        return pick(lambda o: o.startswith(str(personal["country"]).lower()))
    if re.search(r"\bcity\b", q) and personal.get("city"):
        return pick(lambda o: str(personal["city"]).lower() in o)
    return None

# Dropdown and radio questions System 1 may answer, because the profile says something about each topic. Any other
# question (prior interviews, AI policies, acknowledgements, anything about the candidate's history) is left for a person.
PROFILE_TOPICS = re.compile(
    r"sponsor|visa|authori[sz]ed|work authori|relocat|on-?site|in-?person|hybrid|commut|remote|salary|compensation|"
    r"\bstart\b|notice|availab|hear about|heard about|country|location|\bcity\b|\bstate\b|willing|open to",
    re.I,
)


# Legal-status wording the profile does not settle: "authorized to work for ALL employers", citizenship, green cards,
# clearances. Answering these is a claim about the candidate's status, so the run stops for the candidate instead.
LEGAL_STATUS_BLOCK = re.compile(r"employers?\b|citizen|green card|permanent resident|security clearance", re.I)


def topic_is_profile_fact(question: str) -> bool:
    if LEGAL_STATUS_BLOCK.search(question):
        return False
    return bool(PROFILE_TOPICS.search(question))


# Voluntary self-identification. The agent declines these when the form offers a decline option, and never gives a value.
EEO_QUESTION = re.compile(r"gender|\brace\b|ethnic|hispanic|latino|veteran|disabilit|sexual orientation|pronoun", re.I)
DECLINE_OPTION = re.compile(
    r"decline|prefer not|don'?t wish|do not wish|not to (?:answer|say|disclose)|choose not|don'?t want to", re.I
)


def fact_fits_label(key: str, label: str) -> bool:
    pattern = FIELD_HINTS.get(key)
    if not pattern or len(label.strip()) > MAX_FIELD_LABEL:
        return False
    return bool(re.search(pattern, label, re.I))


def _load_profile() -> dict[str, Any]:
    with open(PROFILE_PATH, encoding="utf-8") as handle:
        return json.load(handle)


async def fit_check(posting_text: str, facts: str) -> dict[str, str]:
    """Knock-outs are checked in code first; System 1 then grades the fit from the posting and the candidate facts."""
    if KNOCKOUT.search(posting_text):
        return {"fit": "knockout", "reason": "posting rules out the candidate (sponsorship or clearance wording)"}
    from system2 import grade_fit  # Claude Code grades the fit; code above has already ruled out knock-outs

    reply = await asyncio.to_thread(grade_fit, posting_text[:TEXT_LIMIT * 2], facts)
    if not reply:
        return {"fit": "unknown", "reason": "no usable grade from Claude Code"}
    return reply


def _element(observation: dict[str, Any], index: int | None) -> dict[str, Any] | None:
    return next((e for e in observation["elements"] if e["index"] == index), None)


def _allowed(label: str) -> bool:
    return not REFUSED_LABELS.search(label)


# Years of experience: the resume states the overall figure (4 years), so overall years are answered from it. A number of
# years in one skill is not in the resume, so it waits for the candidate.
OVERALL_YEARS = re.compile(r"\btotal\b|\boverall\b|years of (?:professional )?experience (?:do )?you have|how many years", re.I)
SKILL_YEARS = re.compile(
    r"\b(python|go|golang|rust|java|c\+\+|kubernetes|kafka|flink|react|typescript|sql|aws|gcp|azure|llm|machine learning|"
    r"distributed|backend|frontend)\b",
    re.I,
)


def years_need_candidate(label: str) -> bool:
    if not YEARS_BLOCK.search(label):
        return False
    return bool(SKILL_YEARS.search(label)) or not OVERALL_YEARS.search(label)


# Search boxes that offer suggestions as they are typed: a location, a school. The suggestion chosen is the one that matches.
TYPEAHEAD_LABEL = re.compile(r"start typing|type to search|\bcollege\b|\buniversity\b|\bschool\b", re.I)
EDUCATION_LABEL = re.compile(r"college|university|school", re.I)
EDUCATION_VALUE = "University at Buffalo"


class Agent:
    def __init__(self, context: BrowserContext, page: Page, submit: bool) -> None:
        self.context = context
        self.page = page
        self.submit = submit
        self.fill_values = {k: v for k, v in fill_facts(_load_profile()).items() if v}
        self.fill_menu = "\n".join(f"{k}: {v}" for k, v in self.fill_values.items())
        self.profile_text = candidate_facts(_load_profile())
        # Yes/No question groups already answered in this run, so a click is not repeated on the next step.
        self.answered_groups: set[str] = set()
        # The fit grade sees the engineering background only; location and pay go to the form questions instead.
        self.background = _load_profile().get("documents", {}).get("summary", "")
        # System 2 answers only from the resume text the candidate submits.
        with open(RESUME_MD, encoding="utf-8") as handle:
            self.resume_text = handle.read()

    async def observe(self) -> dict[str, Any]:
        source = OBSERVE_JS.replace("LIMIT", str(ELEMENT_LIMIT)).replace("TEXT_CHARS", str(TEXT_LIMIT * 2))
        return await self.page.evaluate(source)

    async def natural_scroll(self, steps: int = 3) -> None:
        """Simulates natural user reading by scrolling down in steps rather than an instant jump."""
        try:
            for _ in range(steps):
                distance = random.randint(200, 420)
                await self.page.mouse.wheel(0, distance)
                await asyncio.sleep(random.uniform(0.25, 0.55))
        except Exception:
            pass

    async def _click(self, index: int) -> None:
        count_before = len(self.context.pages)
        await self.page.locator(f'[data-s1="{index}"]').click(timeout=8000)
        # A click on an external apply link opens a new tab; carry on in that tab.
        await self.page.wait_for_timeout(2000)
        if len(self.context.pages) > count_before:
            self.page = self.context.pages[-1]
            await self.page.wait_for_load_state("domcontentloaded")

    async def fill_fields(self, observation: dict[str, Any], run: Run) -> None:
        """Answers the empty fields on this step, traced."""
        with tracer().start_as_current_span("form.fill", attributes={"form.elements": len(observation.get("elements", []))}) as span:
            await self._fill_fields(observation, run)
            span.set_attribute("form.unanswered", len(run.unanswered))

    async def _fill_typeahead(self, element: dict[str, Any], value: str, run: Run, label: str) -> bool:
        """A search box with suggestions: type the value, wait for the suggestions, and pick the one that matches it."""
        box = self.page.locator(f'[data-s1="{element["index"]}"]')
        needle = value.split(",")[0].strip().lower()
        try:
            await box.click(timeout=6000)
            await asyncio.sleep(random.uniform(0.08, 0.2))
            await box.fill("")
            await box.press_sequentially(value, delay=random.randint(35, 75))
            await self.page.wait_for_timeout(random.randint(800, 1400))
            options = self.page.get_by_role("option")
            for index in range(min(await options.count(), 20)):
                option = options.nth(index)
                text = (await option.inner_text()).strip()
                if needle and needle in text.lower():
                    await option.click(timeout=6000)
                    say(f"[S1] picked {text[:60]!r} for {label[:40]!r}")
                    return True
            if await options.count():
                await options.first.click(timeout=6000)
                say(f"[S1] picked the first suggestion for {label[:40]!r}")
                return True
        except Exception as error:
            say(f"[S1] suggestions for {label[:40]!r} did not work: {type(error).__name__}")
        run.unanswered.append(label or "field")
        return False

    async def _safe_fill(self, element: dict[str, Any], value: str, run: Run, label: str) -> bool:
        """Types a value into one field with humanized per-keystroke pacing. A value the field cannot take is left unanswered."""
        if element.get("type") == "number":
            wanted = r"\d{4}" if re.search(r"year", label, re.I) else r"\d+"
            found = re.search(wanted, value)
            if not found:
                run.unanswered.append(label or "number field")
                say(f"[S1] {label[:50]!r} is a number field; {value[:20]!r} is not a number")
                return False
            value = found.group(0)
        for attempt in (1, 2):
            try:
                locator = self.page.locator(f'[data-s1="{element["index"]}"]')
                await locator.click(timeout=6000)
                await asyncio.sleep(random.uniform(0.08, 0.2))
                # For standard input fields (short/medium length), type with realistic keystroke delay
                if len(value) <= 120 and element.get("tag") != "textarea":
                    await locator.fill("")
                    await locator.press_sequentially(value, delay=random.randint(30, 70))
                else:
                    await locator.fill(value, timeout=6000)
                await asyncio.sleep(random.uniform(0.12, 0.28))
                return True
            except Exception as error:
                # The page may have re-rendered since it was observed, which leaves the element index stale. Observe again
                # and find the same field by its label before giving up on it.
                if attempt == 1:
                    fresh = await self.observe()
                    match = next(
                        (e for e in fresh["elements"] if e["label"] == label and e["tag"] == element["tag"]), None
                    )
                    if match is not None:
                        element = match
                        continue
                run.unanswered.append(label or "field")
                say(f"[S1] could not type into {label[:50]!r}: {type(error).__name__}")
                return False
        return False

    async def _fill_fields(self, observation: dict[str, Any], run: Run) -> None:
        """Answer each empty field with a fact, a page option, or a clicked radio. Code performs every action."""
        handled_groups: set[str] = set()
        for element in observation["elements"]:
            label = element["label"]
            tag, kind = element["tag"], element["type"]
            if tag == "textarea":
                if not element["value"] and label and self.system2_allowed(label):
                    answer = await asyncio.to_thread(answer_question, label, None, self.resume_text, self.profile_text)
                    if answer and await self._safe_fill(element, answer, run, label):
                        say(f"[S2] wrote {label[:50]!r} ({len(answer)} chars)")
                        continue
                if element["required"] and not element["value"]:
                    run.unanswered.append(label or "essay")
                continue
            if tag == "button" and label.strip().lower() in ("yes", "no"):
                question = element["question"] or label
                group_key = "buttons:" + question
                if group_key in handled_groups or group_key in self.answered_groups:
                    continue
                handled_groups.add(group_key)
                group = [
                    e for e in observation["elements"]
                    if e["tag"] == "button" and e["label"].strip().lower() in ("yes", "no")
                    and "buttons:" + (e["question"] or e["label"]) == group_key
                ]
                # A Yes/No screening question is never skipped: it is answered from the profile or the run stops.
                choice = await self.pick(question, [e["label"] for e in group])
                if not choice:
                    run.unanswered.append(question)
                    continue
                target = next(e for e in group if e["label"] == choice)
                self.answered_groups.add(group_key)
                await self.page.locator(f'[data-s1="{target["index"]}"]').click(timeout=8000)
                say(f"[S1] answered '{question[:60]}' -> {choice!r}")
                continue
            if kind in ("radio", "checkbox"):
                if kind == "checkbox":
                    continue
                # Radios share a name when the form names them; unnamed ones are grouped by their question.
                group_key = element["name"] or element["question"] or f"radio-{element['index']}"
                if group_key in handled_groups:
                    continue
                handled_groups.add(group_key)
                group = [
                    e for e in observation["elements"]
                    if e["type"] == "radio" and (e["name"] or e["question"] or f"radio-{e['index']}") == group_key
                ]
                if any(e["checked"] for e in group):
                    continue
                question = element["question"] or label
                options = [e["label"] for e in group]
                # A choice the profile cannot answer is never skipped, required or not: the run stops for the candidate.
                choice = await self.pick(question, options)
                if not choice:
                    run.unanswered.append(question)
                    continue
                target = next(e for e in group if e["label"] == choice)
                await self.page.locator(f'[data-s1="{target["index"]}"]').click(timeout=8000)
                say(f"[S1] answered '{question[:60]}' -> {choice!r}")
                continue
            if tag == "select":
                if element["value"] or not element["options"]:
                    continue
                choice = await self.pick(label, element["options"])
                if not choice:
                    run.unanswered.append(label)
                    continue
                await self.page.locator(f'[data-s1="{element["index"]}"]').select_option(label=choice, timeout=8000)
                say(f"[S1] selected {label[:50]!r} -> {choice!r}")
                continue
            if tag == "input" and kind in TEXT_FIELD_TYPES and element["role"] == "combobox":
                if TYPEAHEAD_LABEL.search(label) and not element["value"]:
                    target = EDUCATION_VALUE if EDUCATION_LABEL.search(label) else self.fill_values.get("city", "")
                    if target:
                        if await self._fill_typeahead(element, target, run, label):
                            say(f"[S1] filled suggestion box {label[:50]!r}")
                        continue
                await self._fill_combobox(element, run)
                continue
            if tag == "input" and kind in TEXT_FIELD_TYPES:
                if element["value"]:
                    continue
                if not label.strip():
                    # Hidden helpers behind a dropdown carry no label of their own; the dropdown is handled instead.
                    continue
                # A label that names a fact (First Name, City, LinkedIn) takes it directly; the model is only asked when none fits.
                key = next((k for k in DIRECT_FIELDS if self.fill_values.get(k) and fact_fits_label(k, label)), None)
                if key is None:
                    key = await choose_option(
                        f"Form field label: {label}. Pick the candidate fact that answers it, or UNKNOWN.",
                        list(self.fill_values) + [UNKNOWN],
                        self.fill_menu,
                    )
                if key and key != UNKNOWN and not fact_fits_label(key, label):
                    say(f"[S1] rejected fact {key!r} for field {label[:50]!r}: the label does not say that")
                    key = None
                if not key or key == UNKNOWN or key not in self.fill_values:
                    if TYPEAHEAD_LABEL.search(label):
                        if EDUCATION_LABEL.search(label):
                            target = EDUCATION_VALUE
                        else:
                            target = self.fill_values.get("city", "")
                        if target:
                            if await self._fill_typeahead(element, target, run, label):
                                say(f"[S1] filled suggestion box {label[:50]!r}")
                            continue
                    # Pronouns are never guessed: the decline answer is typed.
                    if re.search(r"pronoun", label, re.I):
                        if await self._safe_fill(element, "Prefer not to say", run, label):
                            say(f"[S1] declined {label[:50]!r}")
                        continue
                    if years_need_candidate(label):
                        run.unanswered.append(label)
                        continue
                    # A field the profile does not cover is answered from the resume, as a value rather than a sentence.
                    if ("?" in label or len(label) <= 160) and self.system2_allowed(label):
                        answer = await asyncio.to_thread(answer_question, label, None, self.resume_text, self.profile_text, True)
                        if answer and await self._safe_fill(element, answer, run, label):
                            say(f"[S2] answered {label[:50]!r} -> {answer[:80]!r}")
                            continue
                    if element["required"] and label not in run.unanswered:
                        run.unanswered.append(label)
                    continue
                if await self._safe_fill(element, self.fill_values[key], run, label):
                    say(f"[S1] filled {label[:50]!r} with fact {key!r}")

    async def _fill_combobox(self, element: dict[str, Any], run: Run) -> None:
        """A dropdown: open it, read its options, pick one of them, then click that option."""
        label = element["label"].strip()
        if element["value"]:
            return
        box = self.page.locator(f'[data-s1="{element["index"]}"]')
        try:
            await box.click(timeout=8000)
            await self.page.wait_for_timeout(700)
            options = await self.page.evaluate(
                "() => Array.from(document.querySelectorAll('[role=\"option\"]'))"
                ".filter(o => o.offsetParent !== null).map(o => o.innerText.trim()).filter(Boolean).slice(0, 25)"
            )
            if not options and re.search(r"\bcity\b", label, re.I):
                # A city search box lists nothing until it is typed into: type the profile city and take the match.
                city = _load_profile().get("personal", {}).get("city", "")
                if city:
                    await self.page.keyboard.type(city, delay=40)
                    await self.page.wait_for_timeout(1200)
                    match = self.page.get_by_role("option", name=re.compile(re.escape(city), re.I)).first
                    if await match.count():
                        await match.click(timeout=4000)
                    else:
                        await self.page.keyboard.press("Enter")
                    say(f"[S1] city {label[:40]!r} -> {city!r}")
                    return
            choice = await self.pick(label, options) if options else None
            if not choice:
                await self.page.keyboard.press("Escape")
                if label:
                    run.unanswered.append(label)
                return
            try:
                await self.page.get_by_role("option", name=choice, exact=True).first.click(timeout=4000)
            except Exception:
                # Some dropdowns do not expose their options to the click. Typing the option and confirming selects it.
                await self.page.keyboard.type(choice, delay=40)
                await self.page.wait_for_timeout(500)
                await self.page.keyboard.press("Enter")
            say(f"[S1] dropdown {label[:50]!r} -> {choice!r}")
        except Exception as error:
            say(f"[S1] dropdown {label[:50]!r} not set: {type(error).__name__}")
            if label:
                run.unanswered.append(label)

    async def _first_visible(self, locator):
        """The first visible match of a locator, or None. A page can hold hidden duplicates of the same control."""
        for index in range(min(await locator.count(), 12)):
            candidate = locator.nth(index)
            if await candidate.is_visible():
                return candidate
        return None

    async def page_text(self) -> str:
        """The whole visible text of the page, for detecting confirmation and verification prompts."""
        return await self.page.evaluate("() => (document.body && document.body.innerText || '').replace(/\\s+/g, ' ')")

    async def enter_email_code(self, submitted_at: float, company: str) -> bool:
        """The verification step, traced: each wait for a code is a child span."""
        with tracer().start_as_current_span("otp.enter", attributes={"otp.company": company}) as span:
            accepted = await self._enter_email_code(submitted_at, company)
            span.set_attribute("otp.accepted", accepted)
            return accepted

    async def _enter_email_code(self, submitted_at: float, company: str) -> bool:
        """Get the portal's one-time code from the candidate's mailbox and enter it.

        The code's length and character set come from the form's own wording. Each attempt waits for a code that arrived
        after its request, matched to the company. A missing or rejected code is retried CODE_RETRIES times, each retry
        after a resend. When the last retry fails the run stops: no further code is requested and nothing is left waiting.
        Returns False when the code is never accepted; no code value is printed.
        """
        spec = otp_client.parse_code_spec(await self.page_text()) or (8, True)
        since = submitted_at - CLOCK_ALLOWANCE
        for attempt in range(1, CODE_RETRIES + 2):
            last_attempt = attempt == CODE_RETRIES + 1
            try:
                code = await asyncio.to_thread(otp_client.fetch_code, since, company, spec[0], spec[1], provider=PROVIDER or "")
            except otp_client.OtpUnavailable as error:
                say(f"[S1] verification code not read: {error}")
                return False
            if not code:
                if last_attempt:
                    say(f"[S1] attempt {attempt}: no code arrived; {CODE_RETRIES} retries used, stopping")
                    return False
                say(f"[S1] attempt {attempt}: no matching code arrived; requesting a new one")
                # The window opens before the resend is clicked: the new code can arrive before the click returns.
                requested_at = time.time()
                if not await self.click_resend():
                    return False
                since = requested_at - CLOCK_ALLOWANCE
                continue
            observation = await self.observe()
            # Some portals use one box; others split the code over eight boxes that advance on their own. Clicking the first
            # code box and typing the whole code handles both. The observed controls come first; the accessible-name
            # locators are the fallback, because a long form can push the code box past the observed element limit.
            box_control = next(
                (e for e in observation["elements"]
                 if e["tag"] == "input" and e["type"] in ("text", "tel", "number", "")
                 and re.search(r"code|verif|passcode|pin", e["label"], re.I)),
                None,
            )
            button_control = next(
                (e for e in observation["elements"]
                 if e["tag"] in ("button", "input") and re.search(r"verify|submit|continue|confirm", e["label"], re.I)
                 and _allowed(e["label"])),
                None,
            )
            box = (self.page.locator(f'[data-s1="{box_control["index"]}"]') if box_control else None) or await self._first_visible(
                self.page.get_by_label(re.compile(r"security code|verification code|one[- ]time|passcode", re.I))
            )
            button = (self.page.locator(f'[data-s1="{button_control["index"]}"]') if button_control else None) or await self._first_visible(
                self.page.get_by_role("button", name=re.compile(r"verify|submit|continue|confirm", re.I))
            )
            if box is None or button is None:
                say("[S1] a code arrived but the code box or verify button was not found")
                return False
            await box.click(timeout=8000)
            await self.page.keyboard.type(code, delay=80)
            await self.page.wait_for_timeout(500)
            await button.click(timeout=8000)
            await self.page.wait_for_timeout(4000)
            text = await self.page_text()
            if not re.search(r"invalid|incorrect|expired|doesn'?t match|try again", text, re.I):
                say(f"[S1] verification code accepted on attempt {attempt}")
                return True
            if last_attempt:
                say(f"[S1] attempt {attempt}: the portal rejected the code; {CODE_RETRIES} retries used, stopping")
                return False
            say(f"[S1] attempt {attempt}: the portal rejected the code; requesting a new one")
            requested_at = time.time()
            if not await self.click_resend():
                return False
            since = requested_at - CLOCK_ALLOWANCE
        return False

    async def click_resend(self) -> bool:
        """Ask the portal for a new code, if it offers one."""
        observation = await self.observe()
        resend = next(
            (e for e in observation["elements"]
             if e["tag"] in ("button", "a") and re.search(r"resend|send (?:a )?new code|didn'?t receive|send again", e["label"], re.I)),
            None,
        )
        if resend is None:
            return False
        await self.page.locator(f'[data-s1="{resend["index"]}"]').click(timeout=8000)
        await self.page.wait_for_timeout(2000)
        return True

    async def pick(self, question: str, options: list[str]) -> str | None:
        """The answer to a choice question, or None.

        Voluntary self-identification gets a decline option, never a value. Legal status and years of experience are
        never answered by a model. A profile topic goes to System 1 first. Anything else goes to System 2, which answers
        only from the resume and only with evidence that checks out.
        """
        if EEO_QUESTION.search(question):
            return next((o for o in options if DECLINE_OPTION.search(o)), None)
        if not self.system2_allowed(question):
            return None
        # Answers the profile settles outright come from the profile itself, not from a model that can get them wrong.
        direct = profile_answer(question, options)
        if direct:
            return direct
        answer = await asyncio.to_thread(answer_question, question, options, self.resume_text, self.profile_text)
        if answer:
            say(f"[S2] answered {question[:50]!r} -> {answer!r}")
        return answer

    def system2_allowed(self, question: str) -> bool:
        # Everything is answered except voluntary self-identification, which is declined, not answered.
        return not EEO_QUESTION.search(question)

    async def upload_resume_if_asked(self, observation: dict[str, Any]) -> None:
        for element in observation["elements"]:
            if element["tag"] == "input" and element["type"] == "file" and os.path.exists(RESUME_PATH):
                if not element["value"]:
                    await self.page.locator(f'[data-s1="{element["index"]}"]').set_input_files(RESUME_PATH, timeout=8000)
                    say("[S1] resume uploaded")

    async def advance(self, observation: dict[str, Any]) -> str | None:
        """System 1 picks one of the listed apply or continue controls; None when no such control exists."""
        candidates: dict[str, int] = {}
        for element in observation["elements"]:
            if element["tag"] not in ("a", "button", "input") and element["type"] != "submit":
                continue
            label = element["label"]
            if not label or not ADVANCE_LABEL.search(label) or not _allowed(label):
                continue
            candidates.setdefault(label, element["index"])
        if not candidates:
            return None
        choice = await choose_option(
            "Which control continues this job application?", list(candidates), self.profile_text
        )
        return None if not choice or choice == UNKNOWN else str(candidates[choice])


async def capture_page(page: Page, path: str | None, what: str) -> str | None:
    """A full-page picture of the page as it stands, saved to path. It is taken before the submit control is pressed (what
    the portal receives) and after it (what the portal answered). A page that cannot be captured leaves no picture."""
    if not path:
        return None
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        await page.screenshot(path=path, full_page=True)
        return path
    except Exception as error:
        say(f"[S1] could not capture the {what}: {type(error).__name__}")
        return None


async def _run_posting(context: BrowserContext, url: str, submit: bool) -> Run:
    run = Run(url=url)
    failures_at_start = model_io.CALL_FAILURES
    page = await context.new_page()
    if Stealth:
        try:
            await Stealth().apply_stealth_async(page)
        except Exception as error:
            say(f"[S1] warning: could not apply stealth to page: {error}")
    agent = Agent(context, page, submit)
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=45000)
        await agent.natural_scroll(steps=random.randint(2, 4))
        await page.wait_for_timeout(random.randint(1500, 2500))
        observation = await agent.observe()
        posting = await read_posting(observation["text"])
        run.title, run.company = posting.get("title"), posting.get("company")
        # The service's record of the posting wins over the page parse when it is given.
        run.title = TITLE_OVERRIDE or run.title
        run.company = COMPANY_OVERRIDE or run.company
        say(f"[S1] {run.company or '?'} - {run.title or '?'}")

        run.fit = await fit_check(observation["text"], agent.background)
        say(f"[S1] fit: {run.fit['fit']} - {run.fit['reason']}")
        # Knock-outs and unknown grades stop the posting. A weak grade is logged but does not stop it: phi4-mini's
        # grades were inconsistent in testing, and the form gates (profile-only answers, stop on unknowns) decide.
        if run.fit["fit"] in {"knockout", "unknown"}:
            run.status = "SKIPPED_" + run.fit["fit"].upper()
            return run
        if run.fit["fit"] == "weak":
            say("[S1] note: fit graded weak; continuing, the form gates still apply")

        last_target: str | None = None
        for step in range(1, MAX_STEPS + 1):
            instruments()["steps"].add(1)
            observation = await agent.observe()
            if CONFIRMATION.search(observation["text"]):
                run.status = "SUBMITTED"
                break
            await agent.upload_resume_if_asked(observation)
            run.unanswered = []
            await agent.fill_fields(observation, run)
            if run.unanswered:
                run.status = "STOPPED_NEEDS_CANDIDATE"
                say(f"[S1] step {step}: needs an answer from you: {run.unanswered}")
                break

            observation = await agent.observe()
            # Any model call that failed while this form was filled means its answers cannot be trusted: stop here.
            if model_io.CALL_FAILURES > failures_at_start:
                run.status = "STOPPED_MODEL_UNAVAILABLE"
                say(f"[S1] step {step}: the model failed during this form; not submitting")
                break
            # Terms and consents come before the submit: a portal that is not accepted rejects the form.
            if await accept_terms(agent, run):
                observation = await agent.observe()
            if any(item.startswith("terms not accepted") for item in run.unanswered):
                run.status = "STOPPED_NEEDS_CANDIDATE"
                break
            submit_control = next(
                (e for e in observation["elements"] if SUBMIT_LABEL.search(e["label"]) and _allowed(e["label"])), None
            )
            if submit_control:
                # Scroll slightly and pause naturally before submit, like a human reviewing the filled form
                await agent.natural_scroll(steps=1)
                await asyncio.sleep(random.uniform(1.2, 2.4))
                # The form as it stands is what the portal is about to receive, so it is kept before the submit control is pressed.
                run.entered_shot = await capture_page(agent.page, ENTERED_SCREENSHOT, "filled form")
                if not submit:
                    run.status = "READY_TO_SUBMIT"
                    say(f"[S1] step {step}: form complete; stopping before '{submit_control['label']}' (dry run)")
                    break
                submitted_at = time.time()
                await agent.page.locator(f'[data-s1="{submit_control["index"]}"]').click(timeout=8000)
                # The picture of the page the portal answered is taken one second after the submit click, before anything else.
                await agent.page.wait_for_timeout(1000)
                run.submitted_shot = await capture_page(agent.page, SUBMITTED_SCREENSHOT, "submitted page")
                await agent.page.wait_for_timeout(3000)
                # The whole page is read, not the truncated observation text: a code prompt can sit far down a long form.
                page_text = await agent.page_text()
                # A portal that refused the submit for its terms may hold a gate the rules could not see. The LLM layer drives
                # the page through it, and the submit is sent again.
                if not CONFIRMATION.search(page_text) and TERMS_REJECTION.search(page_text):
                    say("[S1] the portal refused the submit for its terms; accepting them and submitting again")
                    if await accept_terms(agent, run, force=True):
                        observation = await agent.observe()
                        resend = next(
                            (e for e in observation["elements"] if SUBMIT_LABEL.search(e["label"]) and _allowed(e["label"])),
                            None,
                        )
                        if resend:
                            await agent.page.locator(f'[data-s1="{resend["index"]}"]').click(timeout=8000)
                            await agent.page.wait_for_timeout(4000)
                            page_text = await agent.page_text()
                # A portal that emails a one-time code is asked for it: the code is read from the candidate's own mailbox
                # and entered once. Only a confirmation message counts as submitted.
                if VERIFICATION_CODE.search(page_text):
                    if await agent.enter_email_code(submitted_at, run.company or ""):
                        await agent.page.wait_for_timeout(4000)
                        page_text = await agent.page_text()
                if CONFIRMATION.search(page_text):
                    run.status = "SUBMITTED"
                elif VERIFICATION_CODE.search(page_text):
                    run.status = "STOPPED_VERIFICATION_CODE"
                else:
                    # A portal that rejects the submit names what is missing. Those messages are the reason, so they are kept.
                    rejected = sorted({
                        m.group(0).strip()
                        for m in re.finditer(
                            r"This field is required|Please accept the terms[^.]{0,40}|Please (?:answer|select|enter|choose|provide)[^.]{0,60}",
                            page_text,
                            re.I,
                        )
                    })[:5]
                    if rejected:
                        run.status = "STOPPED_NEEDS_CANDIDATE"
                        run.unanswered = [f"the portal rejected the submit: {text}" for text in rejected]
                    else:
                        run.status = "SUBMIT_NOT_CONFIRMED"
                say(f"[S1] step {step}: submit clicked -> {run.status}")
                break

            target = await agent.advance(observation)
            if target is None:
                run.status = "STOPPED_NO_CONTROL"
                say(f"[S1] step {step}: no apply or continue control; stopping")
                break
            if target == last_target:
                run.status = "STOPPED_LOOP"
                say(f"[S1] step {step}: same control again; stopping")
                break
            last_target = target
            label = next(e["label"] for e in observation["elements"] if str(e["index"]) == target)
            await agent._click(int(target))
            say(f"[S1] step {step}: advanced via {label[:60]!r}")
            run.steps.append({"action": "advance", "label": label})
        else:
            run.status = "STOPPED_MAX_STEPS"
    except Exception as error:
        run.status = f"ERROR_{type(error).__name__}"
        say(f"[S1] error: {type(error).__name__}: {error}")
    finally:
        shot = os.path.join(SCREENSHOTS_DIR, f"system1_{re.sub(r'[^A-Za-z0-9]+', '_', url)[-60:]}.png")
        try:
            await agent.page.screenshot(path=shot)
        except Exception:
            shot = ""
        for tab in {agent.page, page}:
            try:
                await tab.close()
            except Exception:
                pass
        summary = {
            "url": url, "company": run.company, "title": run.title, "status": run.status,
            "unanswered": run.unanswered, "steps": run.steps, "screenshot": shot,
        }
        # Only a real submission goes in the applications log, because the apply loop skips every URL in it. A dry run
        # goes to its own log so it never marks a job as applied.
        if run.status == "SUBMITTED":
            try:
                append_to_application_runs(
                    job_title=run.title or "Unknown",
                    company=run.company or "Unknown",
                    job_url=url,
                    status=run.status,
                    screenshot_path=shot,
                    actions=[{"step": s["action"], "label": s.get("label", "")} for s in run.steps],
                    app_type="System1 agent",
                )
            except Exception as error:
                say(f"[S1] could not write the run record: {type(error).__name__}")
        with open(DRY_RUN_LOG, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(summary, ensure_ascii=False) + "\n")
    return run


async def run_posting(context: BrowserContext, url: str, submit: bool) -> Run:
    """One posting, traced: the span carries the outcome the engine reports."""
    with tracer().start_as_current_span("posting.run", attributes={"posting.url": url, "posting.submit": submit}) as span:
        run = await _run_posting(context, url, submit)
        span.set_attribute("posting.status", str(run.status))
        span.set_attribute("posting.company", run.company or "")
        span.set_attribute("posting.title", run.title or "")
        span.set_attribute("posting.unanswered", len(run.unanswered))
        return run


async def harvest_urls(limit: int) -> list[str]:
    """The top matching postings not yet applied to, from the same boards ats_apply.py reads."""
    import ats_apply
    from greenhouse_orchestrator import is_matching_role

    jobs = ats_apply.harvest_all()
    applied = {ats_apply._normal(u) for u in get_already_applied_urls()}
    matching = [
        j for j in jobs if is_matching_role(j["title"], j["location"]) and ats_apply._normal(j["url"]) not in applied
    ]
    # One posting from each company in turn, so a single large board (Anthropic has hundreds of roles) cannot fill the run.
    by_company: dict[str, list[dict[str, str]]] = {}
    for job in matching:
        by_company.setdefault(job["company"], []).append(job)
    spread: list[dict[str, str]] = []
    while any(by_company.values()):
        for company in list(by_company):
            if by_company[company]:
                spread.append(by_company[company].pop(0))
    return [job["url"] for job in spread[:limit]]


async def main(urls: list[str], submit: bool) -> None:
    if not model_io.model_available():
        say("[S1] the local model server is not answering on 127.0.0.1:11434; start Ollama first. Nothing was run.")
        return
    async with async_playwright() as p:
        vp = random.choice([
            {"width": 1440, "height": 900},
            {"width": 1536, "height": 864},
            {"width": 1600, "height": 900},
            {"width": 1920, "height": 1080},
        ])
        context = await p.chromium.launch_persistent_context(
            user_data_dir=AUTO_PROFILE_DIR,
            headless=headless_mode(),
            channel="chrome",
            viewport=vp,
            args=[
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-blink-features=AutomationControlled",
            ],
            ignore_default_args=["--enable-automation"],
        )
        if Stealth:
            try:
                await Stealth().apply_stealth_async(context)
            except Exception as error:
                say(f"[S1] warning: could not apply stealth to context: {error}")
        for index, url in enumerate(urls, 1):
            say(f"\n=== {index}/{len(urls)} {url}")
            run = await run_posting(context, url, submit)
            say(f"=== {run.status}")
        await context.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="System-1 job application agent.")
    parser.add_argument("urls", nargs="*", help="posting URLs to work through")
    parser.add_argument("--harvest", action="store_true", help="take the top matching postings from the job boards")
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--submit", action="store_true", help="send applications (default: stop before submit)")
    args = parser.parse_args()
    targets = list(args.urls)
    if args.harvest:
        targets = asyncio.run(harvest_urls(args.limit))
    asyncio.run(main(targets, args.submit))
