"""
Pop up foreground Chrome window for LinkedIn authentication.
Waits until user signs in, then triggers the autonomous harvester and applier.
"""

import os
import sys
import time
import subprocess
import asyncio
from playwright.async_api import async_playwright

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
JUNCTION_DIR = r"C:\Users\Amudh\ChromeUserDataJunction"
REAL_USER_DATA = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data"
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CDP_URL = "http://127.0.0.1:9222"

sys.path.append(os.path.dirname(__file__))
from autonomous_loop import run_harvest_and_apply_cycle

def ensure_junction():
    if not os.path.exists(JUNCTION_DIR):
        print(f"[Setup] Creating directory junction: {JUNCTION_DIR} -> {REAL_USER_DATA}")
        subprocess.run(["powershell", "-Command", f'New-Item -ItemType Junction -Path "{JUNCTION_DIR}" -Target "{REAL_USER_DATA}"'], check=True)

def bring_chrome_to_foreground():
    ps_cmd = """
    $chrome = Get-Process chrome -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowTitle -ne '' } | Select-Object -First 1
    if ($chrome) {
        $sig = '[DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr hWnd);'
        Add-Type -MemberDefinition $sig -Name Win32SetForeground -Namespace Win32Functions -ErrorAction SilentlyContinue
        [Win32Functions.Win32SetForeground]::SetForegroundWindow($chrome.MainWindowHandle)
    }
    """
    try:
        subprocess.run(["powershell", "-Command", ps_cmd], capture_output=True)
    except Exception:
        pass

async def wait_for_login():
    ensure_junction()
    
    # Launch Chrome visibly via PowerShell
    print("[1/3] Launching Chrome in the foreground with profile amudhes@gmail.com...")
    ps_launch = f"""
    Get-Process chrome -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue
    Start-Sleep -Seconds 1
    $proc = Start-Process "{CHROME_EXE}" -ArgumentList @(
        "--remote-debugging-port=9222",
        "--user-data-dir=`"{JUNCTION_DIR}`"",
        "--profile-directory=`"Default`"",
        "--restore-last-session=false",
        "https://www.linkedin.com/login"
    ) -PassThru
    Start-Sleep -Seconds 2
    """
    subprocess.run(["powershell", "-Command", ps_launch], check=True)
    bring_chrome_to_foreground()
    
    print("\n" + "="*75)
    print(" [ACTION NEEDED] CHROME IS NOW OPEN IN FRONT OF YOU.")
    print(" 1. Sign in to LinkedIn in the open Chrome window.")
    print(" 2. Enter password or click 'Continue with Google'.")
    print(" The script is actively waiting and will start automatically.")
    print("="*75 + "\n")

    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        
        # Poll for li_at cookie or navigation to feed/jobs
        authenticated = False
        for tick in range(300): # up to 10 minutes
            await asyncio.sleep(2)
            
            # Check cookies
            cookies = await context.cookies(["https://www.linkedin.com"])
            has_li_at = any(c["name"] == "li_at" for c in cookies)
            
            # Check URLs of open pages
            page_urls = [page.url for page in context.pages]
            has_feed = any("feed" in u or ("jobs" in u and "login" not in u) for u in page_urls)
            
            if has_li_at or has_feed:
                print("\n[2/3] [Auth SUCCESS] LinkedIn session authenticated successfully!")
                authenticated = True
                break
                
            if tick % 15 == 0 and tick > 0:
                print(f" [Waiting for login]: {tick * 2}s elapsed...", flush=True)
                bring_chrome_to_foreground()

        if not authenticated:
            print("[!] Authentication timed out after 10 minutes.")
            return

        # Keep browser context alive and proceed to harvest and apply!
        print("[3/3] Proceeding to harvest LinkedIn Job Alerts and apply autonomously...")
        # Get active page
        page = context.pages[0] if context.pages else await context.new_page()
        
        from autonomous_loop import harvest_jobs, process_job, get_already_applied_urls
        applied_urls = get_already_applied_urls()
        print(f"[Loop] Applied registry contains {len(applied_urls)} jobs.")
        
        jobs = await harvest_jobs(page, applied_urls)
        for idx, job in enumerate(jobs, 1):
            print(f"\n>>> Applying to Job {idx}/{len(jobs)} <<<")
            try:
                await process_job(context, page, job)
            except Exception as e:
                print(f"[!] Error on job {job['title']}: {e}")

        print("\n[Done] All new alerts processed!")

if __name__ == "__main__":
    asyncio.run(wait_for_login())
