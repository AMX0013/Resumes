"""
Brave + Greenhouse Autonomous Job Application Pipeline
- Dedicated to Greenhouse job boards (boards.greenhouse.io & job-boards.greenhouse.io)
- Continuous Scraper (Producer): Discovers & filters live Greenhouse backend roles across top tech & AI companies
- Multi-Worker Appliers (Consumers): Multiple concurrent workers driving forms to submission on Brave CDP
- Google Sign-In: Automatically handles 'Sign in with Google' with candidate profile
- Zero Gemini token burn: 100% deterministic heuristics + local system-1
"""

import os
import sys
import json
import asyncio
import re
import urllib.request
from datetime import datetime
from typing import Dict, Any, List, Set, Optional
from playwright.async_api import async_playwright, BrowserContext, Page

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROFILE_PATH = os.path.join(os.path.dirname(__file__), "profile.json")
RUNS_MD = os.path.join(ROOT_DIR, "Job_Aplications", f"{datetime.now().strftime('%Y-%m-%d')}_ApplicationRuns.md")
TRACKING_MD = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")
BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
CDP_URL = "http://127.0.0.1:9222"

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

# Ensure line-buffered UTF-8 stdout
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

sys.path.append(os.path.dirname(__file__))
from auto_applier import DeterministicJobApplier

with open(PROFILE_PATH, "r", encoding="utf-8") as f:
    CANDIDATE = json.load(f)

# Top tech & AI scaleups using Greenhouse
GREENHOUSE_BOARDS = [
    "heygen", "togetherai", "scaleai", "launchdarkly", "cresta", "chime",
    "figma", "reddit", "datadog", "brex", "cloudflare", "anthropic", "databricks",
    "discord", "pinterest", "gusto", "instacart", "airtable", "dbtlabs",
    "couchbase", "branch", "sourcegraph", "sentry", "mongodb", "elastic",
    "cockroachlabs", "confluent", "temporalio", "retool", "vanta", "duolingo",
    "box", "carta", "benchling", "hashicorp", "postman"
]

ENGINEER_KEYWORDS = ["engineer", "developer", "architect", "swe", "sre"]

NEGATIVE_KEYWORDS = [
    "intern", "internship", "director", "vp", "vice president", "head of", "chief",
    "sales", "marketing", "recruiter", "recruiting", "talent", "accountant", "accounting",
    "counsel", "legal", "attorney", "lawyer", "operations", "strategy", "account executive",
    "people", "hr", "human resources", "finance", "billing", "tax", "payroll", "compliance",
    "analyst", "product manager", "program manager", "project manager", "community", "support",
    "technical writer", "office manager", "hardware", "ios", "android", "flutter",
    "designer", "art", "animator", "video editor", "growth", "business development", "bdr", "sdr"
]

DOMAIN_KEYWORDS = [
    "backend", "back-end", "distributed", "systems", "infrastructure",
    "platform", "software engineer", "infra", "cloud", "data engineer",
    "python", "go", "golang", "java", "inference", "ai engineer",
    "full stack", "fullstack", "server", "core", "pipeline"
]

def is_matching_role(title: str, location: str) -> bool:
    t_lower = title.lower()
    loc_lower = (location or "").lower()

    # Must be an engineering role
    if not any(eng in t_lower for eng in ENGINEER_KEYWORDS):
        return False

    # Reject hard negatives
    if any(neg in t_lower for neg in NEGATIVE_KEYWORDS):
        return False

    # Check domain/skills match
    if not any(pos in t_lower for pos in DOMAIN_KEYWORDS):
        return False

    # Location check: Prefer US / Remote US / major hubs
    us_indicators = ["us", "united states", "remote", "san francisco", "sf", "ca", "new york", "ny", "austin", "seattle"]
    if loc_lower and not any(ind in loc_lower for ind in us_indicators):
        intl = ["uk", "london", "india", "bangalore", "germany", "amsterdam", "paris", "singapore", "sydney", "tokyo"]
        if any(i in loc_lower for i in intl):
            return False

    return True

def get_already_applied_urls() -> Set[str]:
    applied = set()
    if os.path.exists(RUNS_MD):
        with open(RUNS_MD, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
            blocks = content.split("## Application Run:")
            for b in blocks[1:]:
                if "SUBMISSION_VERIFIED" in b or "SUBMITTED" in b:
                    urls = re.findall(r'https?://[^\s\)\|\"\'>]+', b)
                    for u in urls:
                        applied.add(u.split('?')[0].strip().lower())

    if os.path.exists(TRACKING_MD):
        with open(TRACKING_MD, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if "applied" in line.lower():
                    urls = re.findall(r'https?://[^\s\)\|\"\'>]+', line)
                    for u in urls:
                        applied.add(u.split('?')[0].strip().lower())
    return applied

def append_to_application_runs(
    job_title: str,
    company: str,
    job_url: str,
    status: str,
    screenshot_path: str,
    actions: List[Dict[str, Any]]
):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    screenshot_rel = os.path.relpath(screenshot_path, os.path.dirname(RUNS_MD)).replace("\\", "/") if screenshot_path else "N/A"
    is_submitted = status.startswith("SUBMITTED")
    img_caption = "Submission Confirmation Proof" if is_submitted else "Validation / Run Snapshot"
    
    actions_table = "\n".join([
        f"| {a.get('step', i+1)} | `{a.get('action', 'N/A')}` | {a.get('element', 'N/A')} | `{a.get('value', '')}` | {a.get('status', 'OK')} |"
        for i, a in enumerate(actions)
    ])

    entry = f"""
## Application Run: {company} - {job_title}
- **Timestamp**: `{ts}`
- **Application Type**: `Greenhouse ATS (Deterministic Autonomous)`
- **Job URL**: [{job_title}]({job_url})
- **Status**: `{status}`
- **Verification Screenshot**: 
![{img_caption}]({screenshot_rel})

### Candidate Profile Used
- **Candidate**: `{CANDIDATE['personal']['full_name']}`
- **Email**: `{CANDIDATE['personal']['email']}`
- **Phone**: `{CANDIDATE['personal']['phone']}`
- **Visa Sponsorship**: `Requires Sponsorship: YES (H-1B)`
- **EEO**: `Gender: Male | Veteran: No | Disability: No | Race: Asian`

### Net Actions Taken
| Step | Action | Element / Field | Value / Choice | Status |
|:---:|:---|:---|:---|:---:|
{actions_table}

---
"""
    with open(RUNS_MD, "a", encoding="utf-8") as f:
        f.write(entry)
    print(f"[Audit] Logged run for {company} - {job_title} to ApplicationRuns.md")

    # Only register for Email Confirmation Check if actually submitted with verified DOM
    if is_submitted:
        try:
            from email_verifier import register_pending_application
            register_pending_application(company, job_title, job_url, screenshot_rel)
        except Exception as e:
            print(f"[!] Email verification registration notice: {e}")

    # Sync with 2026-09-20_ApplicationTracking.md
    try:
        if os.path.exists(TRACKING_MD):
            with open(TRACKING_MD, "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            updated = False
            for i, line in enumerate(lines):
                if company.lower() in line.lower() and ("ready to apply" in line.lower() or "ready to reach out" in line.lower() or "failed_validation" in line.lower()):
                    if is_submitted:
                        lines[i] = re.sub(r'Ready to Apply|Ready to Reach Out|FAILED_VALIDATION[^\s|]*', f'Submitted (Pending Email) [📸 Proof]({screenshot_rel})', line, flags=re.IGNORECASE)
                    else:
                        lines[i] = re.sub(r'Ready to Apply|Ready to Reach Out', f'FAILED_VALIDATION [📸 Proof]({screenshot_rel})', line, flags=re.IGNORECASE)
                    updated = True
                    break
            
            if updated:
                with open(TRACKING_MD, "w", encoding="utf-8") as f:
                    f.writelines(lines)
                print(f"[Audit] Synced application status to 2026-09-20_ApplicationTracking.md ({status})")
    except Exception as e:
        print(f"[!] Tracking sync warning: {e}")


DEDICATED_PROFILE_DIR = os.path.join(os.path.dirname(__file__), "playwright_gh_profile")

async def greenhouse_scraper_task(job_queue: asyncio.Queue, seen_urls: Set[str]):
    """Producer: Continuously harvests targeted jobs directly from Greenhouse boards."""
    while True:
        print("\n" + "="*70)
        print(f" [GREENHOUSE SCRAPER] Starting Harvest Cycle at {datetime.now().strftime('%H:%M:%S')}")
        print("="*70)

        # 1. Harvest from known Greenhouse tracking sheet links first
        if os.path.exists(TRACKING_MD):
            with open(TRACKING_MD, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
                gh_sheet_urls = re.findall(r'https?://(?:job-)?boards\.greenhouse\.io/[^\s\)\|\"\'>]+', content)
                for u in gh_sheet_urls:
                    canonical = u.split('?')[0].strip().lower()
                    if canonical not in seen_urls:
                        seen_urls.add(canonical)
                        # Extract company name from URL
                        parts = canonical.replace("https://", "").split("/")
                        comp = parts[1] if len(parts) > 1 else "Tech"
                        await job_queue.put({
                            "company": comp.capitalize(),
                            "title": "Software Engineer",
                            "location": "US",
                            "url": u
                        })
                        print(f"  [+] QUEUED (Tracking): [{comp.capitalize()}] -> {u}")

        # 2. Query Greenhouse boards via public API
        for board in GREENHOUSE_BOARDS:
            try:
                api_url = f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs"
                req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=8) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                    jobs = data.get("jobs", [])

                    for j in jobs:
                        title = j.get("title", "")
                        loc_name = j.get("location", {}).get("name", "US")
                        abs_url = j.get("absolute_url", "")
                        if not abs_url:
                            continue

                        canonical = abs_url.split('?')[0].strip().lower()
                        if canonical in seen_urls:
                            continue

                        if is_matching_role(title, loc_name):
                            seen_urls.add(canonical)
                            job_item = {
                                "company": board.capitalize(),
                                "title": title,
                                "location": loc_name,
                                "url": abs_url
                            }
                            await job_queue.put(job_item)
                            print(f"  [+] QUEUED [{board.capitalize()}]: {title} ({loc_name}) (Queue Size: {job_queue.qsize()})")
                        else:
                            seen_urls.add(canonical)
            except Exception as e:
                pass
            await asyncio.sleep(0.2)

        print(f"\n[Greenhouse Scraper] Harvest complete. Total queued jobs: {job_queue.qsize()}. Sleeping 15m before next cycle...")
        await asyncio.sleep(900)

async def greenhouse_applier_worker(worker_id: int, context: BrowserContext, job_queue: asyncio.Queue):
    """Consumer: Dedicated worker that navigates to Greenhouse postings and applies."""
    print(f"[Worker-{worker_id}] Online and listening for Greenhouse jobs...")
    
    while True:
        job = await job_queue.get()
        title = job["title"]
        company = job["company"]
        url = job["url"]

        if not is_matching_role(title, job.get("location", "")):
            print(f"[Worker-{worker_id}] Skipping non-engineering/out-of-scope role: {company} - {title}")
            job_queue.task_done()
            continue

        print(f"\n{'*'*65}")
        print(f" [WORKER-{worker_id} STARTING] {company} - {title}")
        print(f" Location: {job.get('location', 'US')}")
        print(f" URL: {url}")
        print(f"{'*'*65}")

        worker_page = await context.new_page()
        try:
            import importlib
            import auto_applier
            importlib.reload(auto_applier)
            from auto_applier import DeterministicJobApplier

            applier = DeterministicJobApplier(profile_path=PROFILE_PATH, headless=False)
            applier.page = worker_page
            applier.context = context
            applier.browser = None

            res = await applier.apply_to_link(url, auto_submit=True)
            status = res.get("status", "SUBMITTED" if res.get("success") else "FAILED")
            print(f"[Worker-{worker_id}] Result: {status}")

            append_to_application_runs(
                job_title=title,
                company=company,
                job_url=url,
                status=status,
                screenshot_path=res.get("screenshot_path", ""),
                actions=res.get("actions", res.get("detailed_actions", []))
            )
        except Exception as e:
            print(f"[Worker-{worker_id}] Error processing {title}: {e}")
        finally:
            try:
                await worker_page.close()
            except Exception:
                pass
            job_queue.task_done()
            print(f"[Worker-{worker_id} FINISHED] {company} - {title}. Remaining in Queue: {job_queue.qsize()}")

async def main():
    seen_urls = get_already_applied_urls()
    print(f"[Init] Loaded {len(seen_urls)} already-applied jobs from tracking records.")

    os.makedirs(DEDICATED_PROFILE_DIR, exist_ok=True)
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=DEDICATED_PROFILE_DIR,
            headless=False,
            args=["--start-maximized", "--no-first-run", "--disable-blink-features=AutomationControlled"]
        )
        
        job_queue = asyncio.Queue(maxsize=300)

        # 1 Scraper Task (Producer)
        scraper = asyncio.create_task(greenhouse_scraper_task(job_queue, seen_urls))
        
        # 2 Concurrent Applier Workers (Consumers)
        NUM_WORKERS = 2
        workers = [
            asyncio.create_task(greenhouse_applier_worker(i + 1, context, job_queue))
            for i in range(NUM_WORKERS)
        ]

        print(f"\n[Greenhouse Pipeline Active] 1 Scraper + {NUM_WORKERS} Concurrent Appliers Running.")
        print("Continuously applying to Greenhouse roles. Zero token burn.")

        await asyncio.gather(scraper, *workers)

if __name__ == "__main__":
    asyncio.run(main())
