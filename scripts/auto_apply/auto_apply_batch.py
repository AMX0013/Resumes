"""Apply to open engineering postings automatically, with the 4/base resume and the profile-gated agent. No intervention.

Each posting goes through apply_job with submit=True. A posting is submitted only when every question is answered from the
profile or the resume and the portal confirms the submission. Everything else is skipped and logged with its reason.
    python auto_apply_batch.py --limit 20
Results are appended to Job_Aplications/auto_apply_runs.jsonl.
"""

import argparse
import asyncio
import json
import os
import sys
from datetime import datetime

sys.path.append(os.path.dirname(__file__))
import job_apply_mcp  # noqa: E402

RUNS_LOG = os.path.join(os.path.dirname(__file__), "..", "..", "Job_Aplications", "auto_apply_runs.jsonl")


async def main(limit: int) -> None:
    postings = await job_apply_mcp.find_jobs(limit=limit)
    print(f"[batch] {len(postings)} postings selected at {datetime.now():%Y-%m-%d %H:%M}")
    for index, posting in enumerate(postings, 1):
        print(f"\n[batch] {index}/{len(postings)} {posting['company']} - {posting['title']}")
        try:
            result = await job_apply_mcp.apply_job(posting["url"], submit=True)
        except Exception as error:  # one posting failing must not stop the batch
            result = {"status": f"ERROR_{type(error).__name__}", "unanswered": [], "steps": [], "fit": {}}
        record = {"at": datetime.now().isoformat(timespec="seconds"), "url": posting["url"], **posting, **result}
        with open(RUNS_LOG, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
        print(f"[batch] result: {result['status']}")
    print("\n[batch] finished")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Apply to open engineering postings automatically.")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()
    asyncio.run(main(args.limit))
