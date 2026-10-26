"""Apply to Greenhouse, Lever and Ashby postings first: those forms are the company's own, not LinkedIn's Easy Apply.

Harvests open roles from each company's public job-board API, keeps the engineering roles that is_matching_role accepts,
drops anything already in the applied registry, and applies with DeterministicJobApplier.

Dry run by default: the forms are filled and checked but not sent. Pass --submit to send them.
    python ats_apply.py                  # dry run, first 3 matching postings
    python ats_apply.py --submit --limit 25
"""

import argparse
import asyncio
import json
import os
import re
import sys
import urllib.request
from typing import Any

sys.path.append(os.path.dirname(__file__))
from playwright.async_api import async_playwright  # noqa: E402

from auto_applier import DeterministicJobApplier  # noqa: E402
from autonomous_loop import (  # noqa: E402
    AUTO_PROFILE_DIR,
    PROFILE_PATH,
    append_to_application_runs,
    get_already_applied_urls,
)
from greenhouse_orchestrator import GREENHOUSE_BOARDS, is_matching_role  # noqa: E402

# Ashby and Lever boards seen in the application trackers.
ASHBY_BOARDS = [
    "sentry", "pinecone", "langchain", "clickhouse", "baseten", "anyscale", "vapi", "trychroma", "tavus", "retellai",
    "prefect", "modal", "mercor", "fireworks", "elevenlabs", "decagon", "datologyai", "cursor", "cognition",
    "character", "cartesia", "artisan", "artie", "apollo-graphql", "airbyte",
]
LEVER_BOARDS = ["palantir"]
# Greenhouse boards the trackers link to that are not in the built-in list.
GREENHOUSE_EXTRA = ["checkr", "imbue", "gleanwork", "vercel"]


def _get_json(url: str) -> Any:
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read())


def _normal(url: str) -> str:
    return url.split("?")[0].rstrip("/").lower()


def harvest_greenhouse(board: str) -> list[dict[str, str]]:
    data = _get_json(f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs")
    return [
        {"company": board, "title": j["title"], "location": (j.get("location") or {}).get("name", ""),
         "url": j["absolute_url"], "ats": "greenhouse"}
        for j in data.get("jobs", [])
    ]


def harvest_ashby(board: str) -> list[dict[str, str]]:
    data = _get_json(f"https://api.ashbyhq.com/posting-api/job-board/{board}")
    return [
        {"company": board, "title": j["title"], "location": j.get("location") or "", "url": j["jobUrl"], "ats": "ashby"}
        for j in data.get("jobs", []) if j.get("isListed", True)
    ]


def harvest_lever(board: str) -> list[dict[str, str]]:
    data = _get_json(f"https://api.lever.co/v0/postings/{board}?mode=json")
    return [
        {"company": board, "title": j["text"], "location": (j.get("categories") or {}).get("location", ""),
         "url": j["hostedUrl"], "ats": "lever"}
        for j in data
    ]


def harvest_all() -> list[dict[str, str]]:
    jobs: list[dict[str, str]] = []
    sources = [
        (harvest_greenhouse, sorted(set(GREENHOUSE_BOARDS + GREENHOUSE_EXTRA))),
        (harvest_ashby, ASHBY_BOARDS),
        (harvest_lever, LEVER_BOARDS),
    ]
    for harvest, boards in sources:
        for board in boards:
            try:
                found = harvest(board)
            except Exception as error:  # a board that is down or renamed must not stop the others
                print(f"[ATS] {board}: {type(error).__name__}")
                continue
            print(f"[ATS] {board}: {len(found)} open roles")
            jobs.extend(found)
    return jobs


async def main(submit: bool, limit: int) -> None:
    jobs = harvest_all()
    applied = {_normal(u) for u in get_already_applied_urls()}
    matching = [
        j for j in jobs
        if is_matching_role(j["title"], j["location"]) and _normal(j["url"]) not in applied
    ]
    # Greenhouse first, then Ashby and Lever, since the trackers show Greenhouse as the best-returning source.
    order = {"greenhouse": 0, "ashby": 1, "lever": 2}
    matching.sort(key=lambda j: order[j["ats"]])
    targets = matching[:limit]
    print(f"[ATS] {len(jobs)} open roles harvested, {len(matching)} new matches, applying to {len(targets)} "
          f"({'SUBMIT' if submit else 'dry run'})")

    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=AUTO_PROFILE_DIR,
            headless=False,
            channel="chrome",
            args=["--start-maximized", "--no-first-run", "--no-default-browser-check"],
        )
        for index, job in enumerate(targets, 1):
            print(f"\n>>> {index}/{len(targets)} [{job['ats']}] {job['company']} - {job['title']} ({job['location']})")
            page = await context.new_page()
            try:
                applier = DeterministicJobApplier(profile_path=PROFILE_PATH, headless=False)
                applier.page = page
                applier.context = context
                applier.browser = None
                result = await applier.apply_to_link(job["url"], auto_submit=submit)
                status = result.get("status", "SUBMITTED" if result.get("success") else "FAILED")
                print(f"[ATS] Result: {status}")
                append_to_application_runs(
                    job_title=job["title"],
                    company=job["company"],
                    job_url=job["url"],
                    status=status,
                    screenshot_path=result.get("screenshot_path", ""),
                    actions=result.get("actions", result.get("detailed_actions", [])),
                    app_type=f"ATS ({job['ats']})",
                )
            except Exception as error:
                print(f"[!] {job['company']} - {job['title']}: {type(error).__name__}: {error}")
            finally:
                try:
                    await page.close()
                except Exception:
                    pass
        print("\n[ATS] Run completed.")
        await context.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Apply to Greenhouse, Lever and Ashby postings.")
    parser.add_argument("--submit", action="store_true", help="send the applications (default: dry run)")
    parser.add_argument("--limit", type=int, default=3, help="most postings to apply to in one run")
    args = parser.parse_args()
    asyncio.run(main(args.submit, args.limit))
