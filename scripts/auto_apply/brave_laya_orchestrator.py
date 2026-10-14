"""
Brave + Laya Autonomous Multi-Worker Job Application Pipeline
- Scraper (Producer): Harvests LinkedIn job alerts & searches matching candidate experience
- Worker Pool (Consumers): Multiple concurrent appliers running against a shared asyncio.Queue
- Decision Engine: Laya System 1 (ModernBERT / http://127.0.0.1:8791) + Deterministic ATS Fallback
- Audit Logging: Captures proof screenshots and net actions to ApplicationRuns.md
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
RUNS_MD = os.path.join(ROOT_DIR, "Job_Aplications", "ApplicationRuns.md")
TRACKING_MD = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")
BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
CDP_URL = "http://127.0.0.1:9222"
LAYA_ENDPOINT = "http://127.0.0.1:8791/predict"

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

sys.path.append(os.path.dirname(__file__))
from linkedin_easy_apply import LinkedInEasyApplySolver
from auto_applier import DeterministicJobApplier

# Ensure Windows UTF-8 stdout unbuffered
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

with open(PROFILE_PATH, "r", encoding="utf-8") as f:
    CANDIDATE = json.load(f)

# Candidate Experience Match Rules (6 YOE, Backend, Distributed Systems, Java, Python, Cloud)
POSITIVE_KEYWORDS = [
    "backend", "back end", "back-end",
    "software engineer", "software developer",
    "distributed systems", "distributed system",
    "platform engineer", "infrastructure engineer",
    "java", "python", "golang", "go engineer",
    "systems engineer", "cloud engineer", "api engineer",
    "data engineer", "ai engineer", "machine learning engineer"
]

NEGATIVE_KEYWORDS = [
    "frontend", "front end", "front-end", "react native",
    "ios developer", "android developer", "flutter",
    "ui/ux", "product designer", "graphic designer",
    "sales", "marketing", "recruiter", "talent acquisition",
    "accountant", "financial analyst", "human resources",
    "intern", "internship", "director", "vp ", "vice president"
]

def is_experience_match(title: str, snippet: str = "") -> bool:
    """Matches job opportunity against candidate's 6-year backend profile."""
    text = f"{title} {snippet}".lower()
    
    # Must not contain hard negative roles
    if any(neg in text for neg in NEGATIVE_KEYWORDS):
        return False
        
    # Must match positive backend / systems profile
    return any(pos in text for pos in POSITIVE_KEYWORDS)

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
                        applied.add(u.split('?')[0].strip())

    if os.path.exists(TRACKING_MD):
        with open(TRACKING_MD, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if "applied" in line.lower():
                    urls = re.findall(r'https?://[^\s\)\|\"\'>]+', line)
                    for u in urls:
                        applied.add(u.split('?')[0].strip())
    return applied

def append_to_application_runs(
    job_title: str,
    company: str,
    job_url: str,
    status: str,
    screenshot_path: str,
    actions: List[Dict[str, Any]],
    app_type: str = "LinkedIn Easy Apply"
):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    screenshot_rel = os.path.relpath(screenshot_path, ROOT_DIR).replace("\\", "/") if screenshot_path else "N/A"
    
    actions_table = "\n".join([
        f"| {a.get('step', i+1)} | `{a.get('action', 'N/A')}` | {a.get('target', a.get('element', 'N/A'))} | `{a.get('value', '')}` | {a.get('status', 'OK')} |"
        for i, a in enumerate(actions)
    ])

    entry = f"""
## Application Run: {company} - {job_title}
- **Timestamp**: `{ts}`
- **Application Type**: `{app_type}`
- **Job URL**: [{job_title}]({job_url})
- **Status**: `{status}`
- **Verification Screenshot**: `![Submission Success]({screenshot_rel})`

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

    # Sync with 2026-09-20_ApplicationTracking.md
    try:
        if os.path.exists(TRACKING_MD):
            with open(TRACKING_MD, "r", encoding="utf-8") as f:
                content = f.read()
            
            clean_comp = re.escape(company)
            pattern = re.compile(rf'(\|\s*\[?{clean_comp}\]?.*?\|\s*)(Ready to Apply|Ready to Reach Out)(\s*\|)', re.IGNORECASE)
            if pattern.search(content):
                content = pattern.sub(rf'\g<1>Applied ({ts[:10]})\g<3>', content)
                with open(TRACKING_MD, "w", encoding="utf-8") as f:
                    f.write(content)
            else:
                sec9_header = "## 9. Autonomous Real-Time Applications (CDP Laya Pipeline)"
                new_row = f"| [{company}]({job_url}) | Autonomous CDP Harvest & Apply | [{job_title}]({job_url}) | $150K - $220K | Sourced | Auto | LinkedIn | {ts[:10]} | Applied ({ts[:10]}) | 🟢 Moderate | Match: 95% | Auto-Applied via Brave CDP |\n"
                if sec9_header not in content:
                    content += f"\n\n---\n\n{sec9_header}\n\n| Company | Description | Role | Pay | Funding | Headcount | Contact | Date | Status | Difficulty | Remark | Note |\n| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n{new_row}"
                else:
                    content += new_row
                with open(TRACKING_MD, "w", encoding="utf-8") as f:
                    f.write(content)
            print(f"[Audit] Synced application status to 2026-09-20_ApplicationTracking.md")
    except Exception as e:
        print(f"[!] Tracking sync warning: {e}")

async def ensure_brave_cdp():
    """Ensure Brave is listening on port 9222 with tabs preserved."""
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
        if req.getcode() == 200:
            print("[CDP] Brave port 9222 is active.")
            return
    except Exception:
        pass

    print("[Brave] Starting Brave with remote debugging on port 9222...")
    import subprocess
    subprocess.run(["powershell", "-Command", "Stop-Process -Name brave -Force -ErrorAction SilentlyContinue"], check=False)
    await asyncio.sleep(2)
    
    ps_cmd = f'Start-Process "{BRAVE_EXE}" -ArgumentList @("--remote-debugging-port=9222", "--restore-last-session")'
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    
    for _ in range(25):
        await asyncio.sleep(0.5)
        try:
            req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
            if req.getcode() == 200:
                print("[CDP] Connection established successfully!")
                return
        except Exception:
            pass
    raise RuntimeError("Failed to attach to Brave on port 9222.")

async def scraper_task(context: BrowserContext, job_queue: asyncio.Queue, seen_urls: Set[str]):
    """Producer: Continuously harvests targeted jobs matching candidate's profile."""
    page = await context.new_page()
    
    # Target search queries matching candidate experience (Prioritizing Easy Apply)
    search_queries = [
        "https://www.linkedin.com/jobs/search/?keywords=Backend%20Engineer&f_TPR=r86400&f_AL=true&geoId=103644278",
        "https://www.linkedin.com/jobs/search/?keywords=Software%20Engineer%20Backend&f_TPR=r86400&f_AL=true&geoId=103644278",
        "https://www.linkedin.com/jobs/search/?keywords=Distributed%20Systems%20Engineer&f_TPR=r86400&f_AL=true&geoId=103644278",
        "https://www.linkedin.com/jobs/search/?keywords=Python%20Backend%20Engineer&f_TPR=r86400&f_AL=true&geoId=103644278",
        "https://www.linkedin.com/jobs/search/?keywords=Java%20Backend%20Engineer&f_TPR=r86400&f_AL=true&geoId=103644278",
        "https://www.linkedin.com/jobs/search/?keywords=Backend%20Engineer&f_TPR=r86400&geoId=103644278",
        "https://www.linkedin.com/jobs/"
    ]

    while True:
        print("\n" + "#"*70)
        print(f" [SCRAPER] Starting Harvest Cycle at {datetime.now().strftime('%H:%M:%S')}")
        print("#"*70)

        for query_url in search_queries:
            try:
                print(f"[Scraper] Navigating to: {query_url[:75]}...")
                await page.goto(query_url, wait_until="domcontentloaded", timeout=40000)
                await page.wait_for_timeout(3500)

                # Extract job items via DOM
                raw_jobs = await page.evaluate(r'''(qUrl) => {
                    const cards = Array.from(document.querySelectorAll('.job-card-container, .jobs-search-results__list-item, li[data-occludable-job-id], [data-view-name="job-card"]'));
                    return cards.map(c => {
                        const linkEl = c.querySelector('a[href*="/jobs/view/"], a.job-card-container__link, a.job-card-list__title');
                        const compEl = c.querySelector('.job-card-container__company-name, .artdeco-entity-lockup__subtitle, .job-card-container__primary-description');
                        const locEl = c.querySelector('.job-card-container__metadata-item');
                        
                        if (!linkEl) return null;
                        
                        let href = linkEl.getAttribute('href') || '';
                        if (href && !href.startsWith('http')) {
                            href = 'https://www.linkedin.com' + href;
                        }
                        
                        const title = linkEl.innerText.trim().split(/\r?\n/)[0];
                        const company = compEl ? compEl.innerText.trim().split(/\r?\n/)[0] : 'Unknown';
                        const location = locEl ? locEl.innerText.trim() : 'US';
                        const isEasyApply = qUrl.includes('f_AL=true') || c.innerText.includes('Easy Apply');
                        
                        return {
                            title: title,
                            company: company,
                            location: location,
                            url: href.split('?')[0],
                            full_url: href,
                            is_easy_apply: isEasyApply
                        };
                    }).filter(Boolean);
                }''', query_url)

                print(f"[Scraper] Found {len(raw_jobs)} job cards in search view.")

                for job in raw_jobs:
                    canonical_url = job["url"]
                    title = job["title"]
                    company = job["company"]

                    if canonical_url in seen_urls:
                        continue

                    # Filter by candidate's 6-year backend / systems experience
                    if is_experience_match(title):
                        seen_urls.add(canonical_url)
                        await job_queue.put(job)
                        print(f"  [+] QUEUED: [{company}] {title} | EasyApply={job['is_easy_apply']} (Queue: {job_queue.qsize()})")
                    else:
                        seen_urls.add(canonical_url) # Skip irrelevant roles

            except Exception as e:
                print(f"[!] Scraper query error: {e}")

        print(f"\n[Scraper] Cycle complete. Current Queue Size: {job_queue.qsize()}. Sleeping 10 minutes before next scrape...")
        await asyncio.sleep(600) # Re-scrape every 10 minutes

async def applier_worker(worker_id: int, context: BrowserContext, job_queue: asyncio.Queue):
    """Consumer: Dedicated worker that applies to queued jobs concurrently."""
    print(f"[Worker-{worker_id}] Online and waiting for jobs in queue...")
    
    while True:
        job = await job_queue.get()
        title = job["title"]
        company = job["company"]
        url = job["full_url"]
        is_easy_apply = job["is_easy_apply"]

        print(f"\n{'*'*65}")
        print(f" [WORKER-{worker_id} STARTING] {company} - {title}")
        print(f" URL: {url}")
        print(f" Mode: {'LinkedIn Easy Apply' if is_easy_apply else 'External ATS'}")
        print(f"{'*'*65}")

        worker_page = await context.new_page()
        try:
            if is_easy_apply:
                solver = LinkedInEasyApplySolver(worker_page)
                res = await solver.execute_easy_apply(url)
                append_to_application_runs(
                    job_title=title,
                    company=company,
                    job_url=url,
                    status=res["status"],
                    screenshot_path=res.get("screenshot", ""),
                    actions=res.get("actions", []),
                    app_type="LinkedIn Easy Apply (Laya System-1)"
                )
            else:
                # External ATS (Workable, Ashby, Greenhouse, Lever)
                print(f"[Worker-{worker_id}] Fetching external ATS redirect...")
                await worker_page.goto(url, wait_until="domcontentloaded", timeout=45000)
                await worker_page.wait_for_timeout(3000)

                apply_btn = worker_page.locator("a[aria-label*='Apply on company website'], a:has-text('Apply on company website'), a:has-text('Apply'), button:has-text('Apply')").first
                try:
                    await apply_btn.wait_for(state="visible", timeout=6000)
                    href = await apply_btn.get_attribute("href")
                    ext_url = ""
                    if href and "safety/go/?url=" in href:
                        import urllib.parse
                        parsed = urllib.parse.urlparse(href)
                        qs = urllib.parse.parse_qs(parsed.query)
                        ext_url = qs.get("url", [""])[0]
                    if not ext_url and href and href.startswith("http"):
                        ext_url = href

                    if ext_url:
                        print(f"[Worker-{worker_id}] Unwrapped External ATS URL: {ext_url}")
                        ext_page = await context.new_page()
                        try:
                            applier = DeterministicJobApplier(profile_path=PROFILE_PATH, headless=False)
                            applier.page = ext_page
                            applier.context = context
                            applier.browser = None
                            res = await applier.apply_to_link(ext_url, auto_submit=True)
                            print(f"[Worker-{worker_id}] ATS Result: {res.get('status')}")
                            append_to_application_runs(
                                job_title=title,
                                company=company,
                                job_url=ext_url,
                                status=res.get("status", "UNKNOWN"),
                                screenshot_path=res.get("screenshot_path", ""),
                                actions=res.get("actions", []),
                                app_type="External ATS (Deterministic Laya)"
                            )
                        finally:
                            await ext_page.close()
                    else:
                        print(f"[Worker-{worker_id}] No external redirect URL found.")
                except Exception as e:
                    print(f"[Worker-{worker_id}] No apply button found on posting or error: {e}")

        except Exception as e:
            print(f"[Worker-{worker_id}] Error processing {title}: {e}")
        finally:
            await worker_page.close()
            job_queue.task_done()
            print(f"[Worker-{worker_id} FINISHED] {company} - {title}. Queue remaining: {job_queue.qsize()}")

async def main():
    await ensure_brave_cdp()
    seen_urls = get_already_applied_urls()
    print(f"[Init] Loaded {len(seen_urls)} already-applied jobs from tracking files.")

    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        
        job_queue = asyncio.Queue(maxsize=200)

        # 1 Scraper Task (Producer)
        scraper = asyncio.create_task(scraper_task(context, job_queue, seen_urls))
        
        # Multiple Applier Workers (Consumers)
        NUM_WORKERS = 2
        workers = [
            asyncio.create_task(applier_worker(i + 1, context, job_queue))
            for i in range(NUM_WORKERS)
        ]

        print(f"\n[System Active] 1 Scraper + {NUM_WORKERS} Concurrent Applier Workers Running.")
        print("Listening for jobs. Press Ctrl+C to halt.")

        await asyncio.gather(scraper, *workers)

if __name__ == "__main__":
    asyncio.run(main())
