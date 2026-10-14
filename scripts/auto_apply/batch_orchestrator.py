"""
Batch Application Orchestrator
Iterates over 2026-09-20_ApplicationTracking.md and applies to each job autonomously
using the zero-LLM deterministic engine (DeterministicJobApplier).

Halts and reports immediately on the first failing link.
"""

import os
import re
import sys
import json
import asyncio
import argparse
from datetime import datetime
from urllib.parse import urlparse
sys.path.insert(0, os.path.dirname(__file__))
from auto_applier import DeterministicJobApplier, DEFAULT_PROFILE_PATH

# Console UTF-8 setup
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TRACKING_FILE = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")

def parse_tracking_file(filepath: str):
    """Extracts job entries from the tracking markdown file."""
    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()

    entries = []
    for line_idx, line in enumerate(lines):
        if not line.startswith("|") or "---" in line or "clickable link" in line:
            continue
        cols = [c.strip() for c in line.split("|")[1:-1]]
        if len(cols) < 5:
            continue

        # Determine status
        status = ""
        for c in cols:
            if any(s in c.lower() for s in ["ready to apply", "applied", "ready to reach out", "interviewing", "rejected"]):
                status = c
                break

        # Look for role link in col 2 (Roles) or anywhere in line
        role_col = cols[2] if len(cols) > 2 else ""
        role_links = re.findall(r'\[([^\]]+)\]\((https?://[^\)]+)\)', role_col)
        
        if not role_links:
            links = re.findall(r'\[([^\]]+)\]\((https?://[^\)]+)\)', line)
            role_links = [(t, l) for t, l in links if any(ats in l for ats in [
                "ashbyhq.com", "greenhouse.io", "lever.co", "workable.com", 
                "workatastartup.com", "ycombinator.com/companies", "smartrecruiters.com", 
                "rippling.com", "bamboohr.com", "oraclecloud.com"
            ])]

        if role_links:
            title, url = role_links[0]
            company_raw = cols[0]
            m = re.search(r'\[([^\]]+)\]', company_raw)
            company = m.group(1) if m else company_raw

            is_applied = "applied" in status.lower()

            entries.append({
                "line_idx": line_idx,
                "line_content": line,
                "company": company,
                "role": title,
                "url": url,
                "status": status,
                "is_applied": is_applied
            })

    return entries, lines

async def run_orchestrator(headless: bool = False, dry_run: bool = False):
    print("==================================================================")
    print(" 🚀 Autonomous Application Orchestrator (Zero LLM / Zero Tokens)")
    print(f" Source Tracking: {TRACKING_FILE}")
    print(f" Mode: {'Dry-Run (Pause on Review)' if dry_run else 'Auto-Submit (Fire & Forget)'}")
    print(f" Headless: {headless}")
    print("==================================================================")

    if not os.path.exists(TRACKING_FILE):
        print(f"[!] Tracking file not found: {TRACKING_FILE}")
        return

    entries, all_lines = parse_tracking_file(TRACKING_FILE)
    print(f"[+] Loaded {len(entries)} total trackable opportunities.")

    pending_entries = [e for e in entries if not e["is_applied"]]
    already_done = len(entries) - len(pending_entries)
    print(f"[✓] {already_done} already applied.")
    print(f"[▶] {len(pending_entries)} pending applications queued.")

    applier = DeterministicJobApplier(headless=headless)
    successful_count = 0
    first_failure = None

    try:
        for idx, entry in enumerate(pending_entries, 1):
            company = entry["company"]
            role = entry["role"]
            url = entry["url"]

            print(f"\n------------------------------------------------------------------")
            print(f"[{idx}/{len(pending_entries)}] TARGET: {company} — {role}")
            print(f"URL: {url}")
            print(f"Current Status: {entry['status']}")
            print(f"------------------------------------------------------------------")

            result = await applier.apply_to_link(url, auto_submit=not dry_run)

            if result.get("success"):
                successful_count += 1
                print(f"[✓] SUCCESS: Applied to {company}!")
                # Update status in markdown
                today_str = datetime.now().strftime("%Y-%m-%d")
                # We can update the tracking file line if desired
            else:
                first_failure = {
                    "index": idx,
                    "company": company,
                    "role": role,
                    "url": url,
                    "error": result.get("error", "Unknown error"),
                    "screenshot": result.get("screenshot_path")
                }
                print(f"\n[!] FAILURE DETECTED ON TARGET #{idx} ({company}):")
                print(f"    URL: {url}")
                print(f"    Reason: {first_failure['error']}")
                print(f"[!] Halting run immediately to report first failing link as requested.")
                break

    finally:
        await applier.close()

    print("\n==================================================================")
    print(" 📊 ORCHESTRATION RUN SUMMARY")
    print(f" Successful applications completed: {successful_count}")
    if first_failure:
        print(f" Stopped at First Failing Link:")
        print(f"   Company:    {first_failure['company']}")
        print(f"   Role:       {first_failure['role']}")
        print(f"   URL:        {first_failure['url']}")
        print(f"   Error:      {first_failure['error']}")
        if first_failure.get('screenshot'):
            print(f"   Screenshot: {first_failure['screenshot']}")
    else:
        print(" All queued applications completed successfully with zero failures!")
    print("==================================================================")

    return first_failure

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch Application Orchestrator")
    parser.add_argument("--headless", action="store_true", help="Run browser in headless mode")
    parser.add_argument("--dry-run", action="store_true", help="Pause on review step without submitting")
    args = parser.parse_args()

    asyncio.run(run_orchestrator(headless=args.headless, dry_run=args.dry_run))
