"""
Autonomous LinkedIn Job Alert Harvester & Mass-Applier Loop
Runs 100% locally with zero LLM token consumption.
- Profile: amudhes@gmail.com via Chrome Directory Junction
- Dual Engine: LinkedIn Easy Apply + External ATS (Workable, Ashby, Greenhouse, Lever)
- Automated 15-minute continuous cycle
"""

import os
import sys
import time
import json
import argparse
import asyncio
from datetime import datetime
from typing import Dict, Any, List, Set
from playwright.async_api import async_playwright, BrowserContext, Page

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
AUTO_PROFILE_DIR = r"C:\Users\Amudh\.chrome_auto_profile"
PROFILE_PATH = os.path.join(os.path.dirname(__file__), "profile.json")
RUNS_MD = os.path.join(ROOT_DIR, "Job_Aplications", "ApplicationRuns.md")
TRACKING_MD = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")

sys.path.append(os.path.dirname(__file__))
from linkedin_easy_apply import LinkedInEasyApplySolver
from auto_applier import DeterministicJobApplier

# Ensure Windows UTF-8 stdout
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

with open(PROFILE_PATH, "r", encoding="utf-8") as f:
    CANDIDATE = json.load(f)

def ensure_profile_dir():
    os.makedirs(AUTO_PROFILE_DIR, exist_ok=True)

def get_already_applied_urls() -> Set[str]:
    """Reads both ApplicationRuns.md and 2026-09-20_ApplicationTracking.md to prevent duplicate applications."""
    applied = set()
    for md_file in [RUNS_MD, TRACKING_MD]:
        if os.path.exists(md_file):
            with open(md_file, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
                # Find all markdown links [text](url) and plain urls
                import re
                urls = re.findall(r'https?://[^\s\)\|\"\'>]+', content)
                for u in urls:
                    applied.add(u.strip())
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
    """Logs run history into ApplicationRuns.md."""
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

### Credentials & Context Used
- **Email**: `{CANDIDATE['personal']['email']}`
- **Phone**: `{CANDIDATE['personal']['phone']}`
- **Address**: `{CANDIDATE['personal']['address_line1']}, {CANDIDATE['personal']['city']}, {CANDIDATE['personal']['state']} {CANDIDATE['personal']['zip_code']}`
- **Visa Sponsorship**: `Requires Sponsorship: YES (H-1B Processing / Transfer)`
- **EEO Demographics**: `Gender: Male | Veteran: No | Disability: No | Race: Asian`

### Net Actions Taken
| Step | Action | Element / Field | Value / Choice | Status |
|:---:|:---|:---|:---|:---:|
{actions_table}

---
"""
    with open(RUNS_MD, "a", encoding="utf-8") as f:
        f.write(entry)
    print(f"[Audit] Application run logged to ApplicationRuns.md")

async def ensure_authenticated_session(context: BrowserContext, page: Page) -> bool:
    """Verifies that the LinkedIn authentication cookie li_at exists."""
    cookies = await context.cookies(["https://www.linkedin.com"])
    has_li_at = any(c["name"] == "li_at" for c in cookies)
    
    if has_li_at:
        print("[Auth SUCCESS] LinkedIn session active (li_at cookie present).")
        return True

    print("\n" + "="*75)
    print(" [LINKEDIN LOGIN REQUIRED]")
    print(" Side-by-side Chrome automation window is open on your screen.")
    print(" Please sign into LinkedIn in that window (password or 'Continue with Google').")
    print(" Waiting for your login...")
    print("="*75 + "\n")
    
    await page.goto("https://www.linkedin.com/login", wait_until="domcontentloaded")
    
    # Pre-fill email if empty. The stored password is not submitted: LinkedIn rejected it, and retrying a rejected
    # password risks locking the account, so sign-in stays manual until the stored login is corrected.
    try:
        email_inp = page.locator("input[type='email']:visible, input#username:visible").first
        if await email_inp.count() and not await email_inp.input_value():
            await email_inp.fill("amudhes@gmail.com")
    except Exception:
        pass
            
    # Poll for authentication (up to 10 minutes)
    for i in range(300):
        await asyncio.sleep(2)
        cookies = await context.cookies(["https://www.linkedin.com"])
        has_li_at = any(c["name"] == "li_at" for c in cookies)
        cur_url = page.url
        has_feed = "feed" in cur_url or ("jobs" in cur_url and "login" not in cur_url)
        
        if has_li_at or has_feed:
            print(f"[Auth SUCCESS] Authenticated into LinkedIn! Current URL: {cur_url}")
            await page.wait_for_timeout(3000)
            return True
        if i % 15 == 0 and i > 0:
            print(f"[Auth] Waiting for user to complete LinkedIn login... ({i*2}s elapsed)")
            
    raise TimeoutError("Timed out waiting for LinkedIn authentication.")

async def harvest_jobs(page: Page, applied_urls: Set[str]) -> List[Dict[str, Any]]:
    """Navigates to LinkedIn Job Alerts & Collections, extracting unapplied jobs."""
    print("\n[Harvester] Checking LinkedIn Job Alerts...")
    if "linkedin.com/jobs" not in page.url:
        await page.goto("https://www.linkedin.com/jobs/", wait_until="domcontentloaded", timeout=45000)
    await page.wait_for_timeout(3000)

    # Check for "Job alerts" tab or button
    alert_links = page.locator("a:has-text('Job alerts'), a[href*='/jobs/alerts/'], a[href*='/jobs/tracker/']")
    if await alert_links.first.is_visible():
        print("[Harvester] Found Job Alerts section. Opening...")
        await alert_links.first.click()
        await page.wait_for_timeout(3000)

    # Harvest job cards
    print("[Harvester] Extracting active job opportunities...")
    jobs = await page.evaluate(r'''() => {
        const cards = document.querySelectorAll('.job-card-container, .jobs-search-results__list-item, li[data-occludable-job-id], .jobs-job-board-list__item, a[data-control-name="job_card_title"]');
        const results = [];
        
        cards.forEach(card => {
            const titleEl = card.querySelector('.job-card-list__title, a.job-card-container__link, .artdeco-entity-lockup__title a') || card;
            const companyEl = card.querySelector('.job-card-container__company-name, .artdeco-entity-lockup__subtitle, .job-card-container__primary-description');
            const locEl = card.querySelector('.job-card-container__metadata-item');
            
            if (titleEl && titleEl.innerText) {
                const title = titleEl.innerText.trim().split(/\r?\n/)[0];
                let href = titleEl.getAttribute('href') || '';
                if (href && !href.startsWith('http')) {
                    href = 'https://www.linkedin.com' + href;
                }
                const company = companyEl ? companyEl.innerText.trim().split(/\r?\n/)[0] : 'Unknown';
                const loc = locEl ? locEl.innerText.trim() : 'US / Remote';
                const cardText = card.innerText || '';
                const isEasyApply = cardText.includes('Easy Apply');
                
                if (href && href.includes('/jobs/view/')) {
                    results.push({
                        title: title,
                        company: company,
                        location: loc,
                        url: href.split('?')[0],
                        full_url: href,
                        is_easy_apply: isEasyApply
                    });
                }
            }
        });
        return results;
    }''')

    # Deduplicate against applied URLs and within current list
    unique_jobs = []
    seen = set()
    for j in jobs:
        url = j["url"]
        if url not in applied_urls and url not in seen:
            seen.add(url)
            unique_jobs.append(j)

    print(f"[Harvester] Discovered {len(unique_jobs)} new unapplied job alerts.")
    return unique_jobs

async def process_job(context: BrowserContext, page: Page, job: Dict[str, Any]):
    """Processes a single job via LinkedIn Easy Apply or External ATS applier."""
    url = job["full_url"]
    title = job["title"]
    company = job["company"]
    is_easy_apply = job["is_easy_apply"]

    print(f"\n{'='*70}")
    print(f" [APPLYING] {company} - {title}")
    print(f" URL: {url}")
    print(f" Mode: {'LinkedIn Easy Apply' if is_easy_apply else 'External ATS'}")
    print(f"{'='*70}")

    if is_easy_apply:
        solver = LinkedInEasyApplySolver(page)
        res = await solver.execute_easy_apply(url)
        append_to_application_runs(
            job_title=title,
            company=company,
            job_url=url,
            status=res["status"],
            screenshot_path=res.get("screenshot", ""),
            actions=res.get("actions", []),
            app_type="LinkedIn Easy Apply"
        )
    else:
        # Navigate to LinkedIn job page to get the external redirect link
        print(f"[External] Opening LinkedIn job page to retrieve external ATS link...")
        await page.goto(url, wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(3000)
        
        apply_btn = page.locator("button.jobs-apply-button, a:has-text('Apply on company website'), button:has-text('Apply')").first
        if await apply_btn.is_visible():
            # Catch new tab
            async with context.expect_page(timeout=10000) as new_page_info:
                await apply_btn.click()
            ext_page = await new_page_info.value
            await ext_page.wait_for_load_state("domcontentloaded")
            ext_url = ext_page.url
            print(f"[External] Redirected to external ATS: {ext_url}")
            await ext_page.close()
            
            # Delegate to DeterministicJobApplier
            applier = DeterministicJobApplier(profile_path=PROFILE_PATH, headless=False)
            applier.page = page
            applier.context = context
            applier.browser = None
            res = await applier.apply_to_link(ext_url, auto_submit=True)
            print(f"[External] ATS application complete: {res.get('status')}")
        else:
            print("[External] No apply button found on job posting.")

async def run_harvest_and_apply_cycle():
    """Executes a single end-to-end harvest and apply pass."""
    ensure_profile_dir()
    applied_urls = get_already_applied_urls()
    print(f"[Loop] Current applied registry contains {len(applied_urls)} jobs.")

    async with async_playwright() as p:
        print(f"[Loop] Launching dedicated automation Chrome profile ({AUTO_PROFILE_DIR})...")
        context = await p.chromium.launch_persistent_context(
            user_data_dir=AUTO_PROFILE_DIR,
            headless=False,
            channel="chrome",
            args=[
                "--start-maximized",
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-blink-features=AutomationControlled"
            ]
        )
        page = context.pages[0] if context.pages else await context.new_page()

        # Step 1: Authentication verification
        await ensure_authenticated_session(context, page)

        # Step 2: Harvest job alerts
        jobs = await harvest_jobs(page, applied_urls)

        # Step 3: Apply to each discovered job
        for idx, job in enumerate(jobs, 1):
            print(f"\n>>> Processing Job {idx}/{len(jobs)} <<<")
            try:
                await process_job(context, page, job)
            except Exception as e:
                print(f"[!] Error processing job {job['title']}: {e}")

        print("\n[Loop] Pass completed successfully.")
        await context.close()

async def main():
    parser = argparse.ArgumentParser(description="Autonomous LinkedIn Job Harvester & Mass-Applier")
    parser.add_argument("--once", action="store_true", help="Run a single pass and exit")
    parser.add_argument("--interval", type=int, default=900, help="Interval between runs in seconds (default: 900s / 15 mins)")
    args = parser.parse_args()

    if args.once:
        print("[Mode] Running single harvest & apply pass...")
        await run_harvest_and_apply_cycle()
    else:
        print(f"[Mode] Autonomous continuous loop active. Spawning every {args.interval}s (15 mins)...")
        cycle = 1
        while True:
            print(f"\n{'#'*75}")
            print(f" CYCLE {cycle} STARTED AT {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"{'#'*75}")
            try:
                await run_harvest_and_apply_cycle()
            except TimeoutError as e:
                # A login that needs a person will not be fixed by retrying, and repeated attempts risk a lockout.
                print(f"[!] {e} Stopping the loop; start it again once LinkedIn is signed in.")
                break
            except Exception as e:
                print(f"[!] Cycle {cycle} encountered an error: {e}")

            print(f"\n[Scheduler] Cycle {cycle} finished. Sleeping {args.interval} seconds before next cycle...")
            for remaining in range(args.interval, 0, -30):
                print(f" [Next Cycle In]: {remaining}s...", end="\r", flush=True)
                await asyncio.sleep(min(30, remaining))
            print()
            cycle += 1

if __name__ == "__main__":
    asyncio.run(main())
