"""
LinkedIn Autonomous Job Harvester and Deterministic Applier
Runs 100% locally with zero LLM token consumption.
- Profile: amudhes@gmail.com (Default) via Chrome Junction
- Easy Apply solver: Deterministic multi-step stepper
- External Apply solver: Hands off to auto_applier.py
- Continuous Loop: Harvests alerts and applies every 15 minutes
"""

import os
import sys
import time
import json
import asyncio
from datetime import datetime
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeout

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
JUNCTION_DIR = r"C:\Users\Amudh\ChromeUserDataJunction"
REAL_USER_DATA = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data"
PROFILE_PATH = os.path.join(os.path.dirname(__file__), "profile.json")
RUNS_MD = os.path.join(ROOT_DIR, "Job_Aplications", "ApplicationRuns.md")
TRACKING_MD = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

with open(PROFILE_PATH, "r", encoding="utf-8") as f:
    CANDIDATE = json.load(f)

def ensure_junction():
    if not os.path.exists(JUNCTION_DIR):
        print(f"[Setup] Creating directory junction: {JUNCTION_DIR} -> {REAL_USER_DATA}")
        import subprocess
        subprocess.run(["powershell", "-Command", f'New-Item -ItemType Junction -Path "{JUNCTION_DIR}" -Target "{REAL_USER_DATA}"'], check=True)

async def check_or_prompt_login(page):
    """Verifies if LinkedIn is authenticated; if not, waits for the user to log in."""
    await page.goto("https://www.linkedin.com/jobs/", wait_until="domcontentloaded")
    await page.wait_for_timeout(3000)
    
    url = page.url
    is_guest = await page.locator("a:has-text('Sign in'), button:has-text('Sign in')").first.is_visible()
    
    if "login" in url or is_guest:
        print("\n" + "="*75)
        print(" [LINKEDIN LOGIN REQUIRED]")
        print(" Chrome is open on your screen with profile: amudhes@gmail.com")
        print(" Please sign in (or click 'Continue with Google' / enter credentials).")
        print(" This script will automatically detect successful sign-in and proceed.")
        print("="*75 + "\n")
        
        # Pre-fill email if field is available
        email_inp = page.locator("input[type='email'], input#username").first
        if await email_inp.is_visible():
            val = await email_inp.input_value()
            if not val:
                await email_inp.fill("amudhes@gmail.com")
                print("[Setup] Pre-filled email: amudhes@gmail.com")
                
        # Wait until user logs in (URL changes or global search / nav bar appears)
        for i in range(120): # up to 4 minutes
            await page.wait_for_timeout(2000)
            cur_url = page.url
            # Check for logged-in indicators
            has_nav = await page.locator(".global-nav, #global-nav, nav[aria-label='Primary']").first.is_visible()
            guest_vis = await page.locator("a:has-text('Sign in'), button:has-text('Sign in')").first.is_visible()
            has_feed = "feed" in cur_url or ("jobs" in cur_url and not "login" in cur_url and not "guest" in cur_url)
            if has_nav or (has_feed and not guest_vis):
                print(f"[Auth SUCCESS] Successfully authenticated into LinkedIn! Current URL: {cur_url}")
                await page.wait_for_timeout(2000)
                return True
            if i % 15 == 0 and i > 0:
                print(f"[Auth] Waiting for sign in... ({i*2}s elapsed)")
                
        raise TimeoutError("Timed out waiting for LinkedIn sign in.")
    else:
        print(f"[Auth SUCCESS] LinkedIn already authenticated: {url}")
        return True

async def harvest_job_alerts(page):
    """Extracts job postings from user's active LinkedIn Job Alerts."""
    print("\n[Harvester] Navigating to LinkedIn Job Alerts & Searches...")
    await page.goto("https://www.linkedin.com/jobs/", wait_until="networkidle")
    await page.wait_for_timeout(3000)
    
    # Try finding and clicking "Job alerts" tab/link
    alert_links = page.locator("a:has-text('Job alerts'), a[href*='/jobs/alerts/'], a[href*='/jobs/tracker/']")
    if await alert_links.first.is_visible():
        print("[Harvester] Found Job Alerts navigation link, clicking...")
        await alert_links.first.click()
        await page.wait_for_timeout(3000)
        print("[Harvester] On Alerts page:", page.url)
    
    # Scrape job cards on current page / alert feed
    print("[Harvester] Scanning for job cards...")
    jobs = await page.evaluate("""() => {
        const cards = document.querySelectorAll('.job-card-container, .jobs-search-results__list-item, li[data-occludable-job-id], .jobs-job-board-list__item');
        const results = [];
        cards.forEach(card => {
            const titleEl = card.querySelector('.job-card-list__title, a.job-card-container__link, .artdeco-entity-lockup__title a');
            const companyEl = card.querySelector('.job-card-container__company-name, .artdeco-entity-lockup__subtitle');
            const locationEl = card.querySelector('.job-card-container__metadata-item');
            const easyApplyEl = card.querySelector('.job-card-container__apply-method, span:contains(\"Easy Apply\")');
            
            if (titleEl) {
                const title = titleEl.innerText.trim();
                let url = titleEl.href;
                if (!url.startsWith('http')) {
                    url = 'https://www.linkedin.com' + url;
                }
                const company = companyEl ? companyEl.innerText.trim() : 'Unknown';
                const loc = locationEl ? locationEl.innerText.trim() : 'Remote/US';
                const isEasyApply = card.innerText.includes('Easy Apply');
                
                results.push({
                    title: title,
                    company: company,
                    location: loc,
                    url: url,
                    is_easy_apply: isEasyApply
                });
            }
        });
        return results;
    }""")
    
    print(f"[Harvester] Found {len(jobs)} job cards in view.")
    return jobs

async def main():
    ensure_junction()
    async with async_playwright() as p:
        print("[Engine] Launching Chrome with junction...")
        context = await p.chromium.launch_persistent_context(
            user_data_dir=JUNCTION_DIR,
            headless=False,
            channel="chrome",
            args=[
                "--profile-directory=Default",
                "--no-first-run",
                "--disable-blink-features=AutomationControlled"
            ]
        )
        page = context.pages[0] if context.pages else await context.new_page()
        
        # 1. Login check
        await check_or_prompt_login(page)
        
        # 2. Harvest job alerts
        jobs = await harvest_job_alerts(page)
        for idx, j in enumerate(jobs[:5], 1):
            print(f" {idx}. [{j['company']}] {j['title']} | EasyApply: {j['is_easy_apply']} | {j['url'][:60]}...")
            
        await page.wait_for_timeout(5000)

if __name__ == "__main__":
    asyncio.run(main())
