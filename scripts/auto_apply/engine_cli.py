"""The apply engine that the job-apply service runs for each queued application.

    python engine_cli.py apply <posting-url> [--submit] [--company NAME] [--title TITLE]

It reads the candidate's preferences and default resume from the job-apply service (JOB_APPLY_BASE), fills the application
in a browser, asks Claude Code for the answers that need judgment, reads verification codes from the service, and prints
one JSON line as its last output. The service stores that line as the application's outcome.

Without --submit it stops before the final submit control: a dry run. With --submit it sends the application, and it is
reported as submitted only when the portal confirms it. The whole run is one trace, continuing the service's trace.
"""

import argparse
import asyncio
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import telemetry  # noqa: E402
from opentelemetry.trace import Status, StatusCode  # noqa: E402

BASE = os.environ.get("JOB_APPLY_BASE", "http://127.0.0.1:8765").rstrip("/")

# The engine's own status names, mapped to the statuses the service stores. Anything not listed is a failure.
OUTCOME = {
    "SUBMITTED": "sent",  # the page said so; only a confirmation email makes it submitted
    "READY_TO_SUBMIT": "ready",
    "STOPPED_NEEDS_CANDIDATE": "needs_you",
    "STOPPED_VERIFICATION_CODE": "needs_you",
    "SUBMIT_NOT_CONFIRMED": "sent",  # sent, but no page confirmation and no rejection: the email decides
    "SKIPPED_KNOCKOUT": "skipped",
    "SKIPPED_UNKNOWN": "skipped",
}


def _api(method: str, path: str, body: object = None, timeout: float = 30) -> object:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = telemetry.outgoing_headers({"content-type": "application/json", "accept": "application/json"})
    request = Request(BASE + path, data=data, method=method, headers=headers)
    with urlopen(request, timeout=timeout) as response:
        raw = response.read()
    return json.loads(raw) if raw else None


def _apply(
    url: str,
    submit: bool,
    company: str | None,
    title: str | None,
    entered_shot: str | None,
    submitted_shot: str | None,
    profile_dir: str | None,
) -> dict:
    base = {"url": url, "submit": submit}
    try:
        preferences = _api("GET", "/api/v1/preferences") or {}
        resume = _api("GET", "/api/v1/resumes/default")
    except (URLError, HTTPError) as error:
        return {**base, "status": "failed", "error": f"job-apply service did not answer: {error}"}

    workdir = Path(tempfile.mkdtemp(prefix="job-apply-"))
    profile_path = workdir / "profile.json"
    profile_path.write_text(json.dumps(preferences, ensure_ascii=False), encoding="utf-8")
    resume_md = workdir / "resume.md"
    resume_md.write_text(resume["text"], encoding="utf-8")

    import system1_agent as agent

    # The agent reads its profile, resume text and PDF from these module settings, so this run uses the service's copies.
    agent.PROFILE_PATH = str(profile_path)
    agent.RESUME_MD = str(resume_md)
    pdf = Path(resume["path"]).with_suffix(".pdf")
    agent.RESUME_PATH = str(pdf) if pdf.exists() else ""
    # The company and title the service recorded win over what the page parse says.
    agent.COMPANY_OVERRIDE = company or None
    agent.TITLE_OVERRIDE = title or None
    agent.ENTERED_SCREENSHOT = entered_shot or None
    agent.SUBMITTED_SCREENSHOT = submitted_shot or None
    # Each parallel worker has its own browser profile: a Chrome profile can be open in one process only.
    if profile_dir:
        agent.AUTO_PROFILE_DIR = profile_dir

    if not agent.model_io.model_available():
        return {**base, "status": "failed", "error": "the local model server (Ollama on 127.0.0.1:11434) is not answering"}

    from playwright.async_api import async_playwright

    async def drive():
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                user_data_dir=agent.AUTO_PROFILE_DIR,
                headless=agent.headless_mode(),
                channel="chrome",
                args=["--start-maximized", "--no-first-run", "--no-default-browser-check"],
            )
            try:
                return await agent.run_posting(context, url, submit)
            finally:
                await context.close()

    run = asyncio.run(drive())
    screenshot = Path(agent.SCREENSHOTS_DIR) / f"system1_{re.sub(r'[^A-Za-z0-9]+', '_', url)[-60:]}.png"
    return {
        **base,
        "status": OUTCOME.get(run.status, "failed"),
        "engine_status": run.status,
        "title": run.title,
        "company": run.company,
        "fit": getattr(run, "fit", None),
        "unanswered": run.unanswered,
        "steps": len(run.steps),
        "screenshot": str(screenshot) if screenshot.exists() else None,
        "entered_screenshot": run.entered_shot,
        "submitted_screenshot": run.submitted_shot,
    }


def apply(
    url: str,
    submit: bool,
    company: str | None = None,
    title: str | None = None,
    entered_shot: str | None = None,
    submitted_shot: str | None = None,
    profile_dir: str | None = None,
) -> dict:
    """One application, as one span under the trace the service started for it."""
    attributes = {"posting.url": url, "posting.submit": submit, "posting.company": company or "", "posting.title": title or ""}
    with telemetry.tracer().start_as_current_span("engine.apply", context=telemetry.parent_context(), attributes=attributes) as span:
        outcome = _apply(url, submit, company, title, entered_shot, submitted_shot, profile_dir)
        status = outcome.get("status", "failed")
        span.set_attribute("engine.status", status)
        span.set_attribute("engine.engine_status", outcome.get("engine_status") or "")
        if status == "failed":
            span.set_status(Status(StatusCode.ERROR, str(outcome.get("error", "failed"))[:300]))
        telemetry.instruments()["outcomes"].add(1, {"status": status, "submit": submit})
        return outcome


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply to one job posting through the job-apply service.")
    commands = parser.add_subparsers(dest="command", required=True)
    apply_cmd = commands.add_parser("apply", help="fill one application; with --submit, send it")
    apply_cmd.add_argument("url")
    apply_cmd.add_argument("--submit", action="store_true")
    apply_cmd.add_argument("--company", default=None)
    apply_cmd.add_argument("--title", default=None)
    apply_cmd.add_argument("--entered-screenshot", default=None, help="file for the full-page picture of the filled form")
    apply_cmd.add_argument("--submitted-screenshot", default=None, help="file for the full-page picture after the submit")
    apply_cmd.add_argument("--profile-dir", default=None, help="the browser profile this worker uses")
    args = parser.parse_args()
    telemetry.setup()
    try:
        outcome = apply(
            args.url,
            args.submit,
            args.company,
            args.title,
            args.entered_screenshot,
            args.submitted_screenshot,
            args.profile_dir,
        )
    except Exception as error:  # the service must always get an outcome line
        outcome = {"url": args.url, "submit": args.submit, "status": "failed", "error": f"{type(error).__name__}: {error}"}
    finally:
        telemetry.shutdown()
    # The last line of output is the outcome; the service reads it.
    print(json.dumps(outcome, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
