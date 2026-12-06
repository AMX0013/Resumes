"""MCP tools for finding jobs and applying to them on any portal. Claude Code agents and subagents call these tools.

find_jobs lists open engineering postings from the job boards that have not been applied to, one per company in turn.
apply_job works one posting through its portal with the profile-gated agent. It is a dry run unless submit is true.

Routing inside apply_job:
  System 1 (phi4-mini): profile topics and option picks, answered from the profile only.
  System 2 (headless Claude): anything else, answered only from the resume, with evidence checked in code.
  Code: legal status, years of experience, EEO declines, submit gates, loop guards and confirmation checks.
Parallel calls queue behind one lock, because they share one browser profile.
"""

import asyncio
import json
import os
import sys
import time
from typing import Any

sys.path.append(os.path.dirname(__file__))
from mcp.server.fastmcp import FastMCP  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

import ats_apply  # noqa: E402
import system1_agent  # noqa: E402
from autonomous_loop import AUTO_PROFILE_DIR, get_already_applied_urls  # noqa: E402
from greenhouse_orchestrator import is_matching_role  # noqa: E402

CACHE_PATH = os.path.join(os.path.dirname(__file__), "job_board_cache.json")
CACHE_SECONDS = 6 * 60 * 60

server = FastMCP(
    "job-apply",
    instructions=(
        "find_jobs lists open engineering postings from the job boards that have not been applied to. apply_job works one "
        "posting through its portal: a dry run unless submit is true. It stops, and says why, on any question it cannot "
        "answer from the candidate's profile or resume."
    ),
)
_apply_lock = asyncio.Lock()


def _load_cache() -> list[dict[str, str]] | None:
    try:
        with open(CACHE_PATH, encoding="utf-8") as handle:
            cached = json.load(handle)
    except (OSError, ValueError):
        return None
    return cached["jobs"] if time.time() - cached["saved_at"] < CACHE_SECONDS else None


def _spread(jobs: list[dict[str, str]]) -> list[dict[str, str]]:
    """One posting per company in turn, so a single large board cannot fill a list."""
    by_company: dict[str, list[dict[str, str]]] = {}
    for job in jobs:
        by_company.setdefault(job["company"], []).append(job)
    spread: list[dict[str, str]] = []
    while any(by_company.values()):
        for company in list(by_company):
            if by_company[company]:
                spread.append(by_company[company].pop(0))
    return spread


@server.tool()
async def find_jobs(limit: int = 20, refresh: bool = False) -> list[dict[str, str]]:
    """Open engineering postings from the Greenhouse, Ashby and Lever boards that have not been applied to.

    Returns title, company, location, url and ats for each, one per company in turn. Results come from a cache
    refreshed every six hours; pass refresh=true to re-read the boards (this takes several minutes).
    """
    jobs = None if refresh else _load_cache()
    if jobs is None:
        jobs = await asyncio.to_thread(ats_apply.harvest_all)
        with open(CACHE_PATH, "w", encoding="utf-8") as handle:
            json.dump({"saved_at": time.time(), "jobs": jobs}, handle)
    applied = {ats_apply._normal(url) for url in get_already_applied_urls()}
    matching = [
        job for job in jobs
        # Managers are not the individual-contributor software-engineer roles this search is for.
        if is_matching_role(job["title"], job["location"])
        and "manager" not in job["title"].lower()
        and ats_apply._normal(job["url"]) not in applied
    ]
    picks = _spread(matching)[: max(1, min(limit, 100))]
    return [{key: job[key] for key in ("title", "company", "location", "url", "ats")} for job in picks]


@server.tool()
async def apply_job(url: str, submit: bool = False) -> dict[str, Any]:
    """Work one job posting through its portal, whatever the portal is.

    A dry run unless submit is true. Returns the status (READY_TO_SUBMIT, SUBMITTED, STOPPED_NEEDS_CANDIDATE and so on),
    the fit grade, the questions left for the candidate, and the steps taken, with the system that answered each.
    A submission is recorded only when the portal shows a confirmation message.
    """
    if not url.startswith("https://"):
        raise ValueError("url must be an https address")
    # Without the local model every posting would be skipped as unknown, so say so once, plainly, and do nothing.
    if not await asyncio.to_thread(system1_agent.model_io.model_available):
        raise RuntimeError("the local System 1 model is not answering on 127.0.0.1:11434; start Ollama, then retry")
    async with _apply_lock:
        async with async_playwright() as playwright:
            context = await playwright.chromium.launch_persistent_context(
                user_data_dir=AUTO_PROFILE_DIR,
                headless=system1_agent.headless_mode(),
                channel="chrome",
                args=["--start-maximized", "--no-first-run", "--no-default-browser-check"],
            )
            try:
                run = await system1_agent.run_posting(context, url, submit)
            finally:
                await context.close()
    return {
        "status": run.status,
        "company": run.company,
        "title": run.title,
        "fit": run.fit,
        "unanswered": run.unanswered,
        "steps": run.steps,
    }


if __name__ == "__main__":
    server.run(transport="stdio")
