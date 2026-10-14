"""
Connect to User's Active Brave Browser Session via CDP.
Restarts Brave with remote debugging on port 9222, preserving all open tabs.
Accesses the active LinkedIn session directly with zero login prompts.
"""

import os
import sys
import time
import subprocess
import asyncio
from playwright.async_api import async_playwright

BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
CDP_URL = "http://127.0.0.1:9222"

sys.path.append(os.path.dirname(__file__))
from autonomous_loop import harvest_jobs, process_job, get_already_applied_urls

async def restart_brave_with_cdp():
    import urllib.request
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
        if req.getcode() == 200:
            print("[CDP] Brave debugging port 9222 is already active! Reusing session.")
            return
    except Exception:
        pass

    print("[1/4] Closing current Brave instance to attach debugging socket...")
    subprocess.run(["powershell", "-Command", "Stop-Process -Name brave -Force -ErrorAction SilentlyContinue"], check=False)
    await asyncio.sleep(2)

    print("[2/4] Restarting Brave with remote debugging enabled (restoring all your tabs)...")
    ps_launch = f"""
    $proc = Start-Process "{BRAVE_EXE}" -ArgumentList @(
        "--remote-debugging-port=9222",
        "--restore-last-session"
    ) -PassThru
    """
    subprocess.run(["powershell", "-Command", ps_launch], check=True)
    
    # Wait for CDP endpoint
    for _ in range(20):
        await asyncio.sleep(0.5)
        try:
            req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=2)
            if req.getcode() == 200:
                print("[3/4] CDP connection active on port 9222!")
                break
        except Exception:
            pass
    else:
        raise RuntimeError("Failed to connect to Brave CDP on port 9222.")

async def run_brave_harvest():
    await restart_brave_with_cdp()
    
    async with async_playwright() as p:
        print("[4/4] Attaching Playwright to your live Brave session...")
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        
        # Open a new tab for LinkedIn alerts without touching user's existing tabs
        page = await context.new_page()
        
        print("[Engine] Navigating to LinkedIn with your active profile...")
        await page.goto("https://www.linkedin.com/jobs/", wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(3000)
        
        url = page.url
        title = await page.title()
        print(f"[Session] URL: {url}")
        print(f"[Session] Title: {title}")
        
        # Verify authenticated
        cookies = await context.cookies(["https://www.linkedin.com"])
        has_li_at = any(c["name"] == "li_at" for c in cookies)
        print(f"[Session] li_at cookie present: {has_li_at}")
        
        screenshot_path = os.path.abspath("brave_linkedin_session.png")
        await page.screenshot(path=screenshot_path)
        print(f"[Session] Screenshot saved to: {screenshot_path}")
        
        # Harvest alerts
        applied_urls = get_already_applied_urls()
        print(f"[Loop] Applied registry contains {len(applied_urls)} jobs.")
        
        jobs = await harvest_jobs(page, applied_urls)
        print(f"[Harvester] Found {len(jobs)} unapplied job alerts to process.")
        
        for idx, job in enumerate(jobs, 1):
            print(f"\n>>> Processing Job {idx}/{len(jobs)} <<<")
            try:
                await process_job(context, page, job)
            except Exception as e:
                print(f"[!] Error on job {job['title']}: {e}")
                
        print("\n[Done] All new LinkedIn alerts processed in your Brave profile!")

if __name__ == "__main__":
    asyncio.run(run_brave_harvest())
