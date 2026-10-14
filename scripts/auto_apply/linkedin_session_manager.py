"""
LinkedIn Session Manager via Chrome CDP
Connects to the user's Chrome profile (Default: amudhes@gmail.com) via an NTFS junction.
If logged in, proceeds immediately. If on the login screen, keeps the window open
and waits until the session is authenticated.
"""

import os
import sys
import time
import subprocess
import asyncio
from playwright.async_api import async_playwright

CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
JUNCTION_DIR = r"C:\Users\Amudh\ChromeUserDataJunction"
REAL_USER_DATA = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data"
CDP_URL = "http://127.0.0.1:9222"

def ensure_junction():
    """Ensure NTFS directory junction exists to bypass default user-data-dir restriction."""
    if not os.path.exists(JUNCTION_DIR):
        print(f"[Setup] Creating directory junction: {JUNCTION_DIR} -> {REAL_USER_DATA}")
        subprocess.run(["powershell", "-Command", f'New-Item -ItemType Junction -Path "{JUNCTION_DIR}" -Target "{REAL_USER_DATA}"'], check=True)

def is_cdp_ready():
    """Check if CDP endpoint is responding."""
    import urllib.request
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=2)
        return req.getcode() == 200
    except Exception:
        return False

def launch_chrome_cdp(target_url="https://www.linkedin.com/jobs/"):
    """Launch Chrome with remote debugging on port 9222 using the junction."""
    ensure_junction()
    if is_cdp_ready():
        print("[Chrome] CDP is already running on port 9222.")
        return None

    print(f"[Chrome] Launching Chrome with profile 'Default' (amudhes@gmail.com) on port 9222...")
    cmd = [
        CHROME_EXE,
        "--remote-debugging-port=9222",
        f"--user-data-dir={JUNCTION_DIR}",
        "--profile-directory=Default",
        "--restore-last-session=false",
        "--no-first-run",
        "--no-default-browser-check",
        target_url
    ]
    DETACHED_PROCESS = 0x00000008
    CREATE_NEW_PROCESS_GROUP = 0x00000200
    proc = subprocess.Popen(cmd, creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP)
    
    # Wait for CDP to respond
    for _ in range(25):
        time.sleep(0.5)
        if is_cdp_ready():
            print("[Chrome] CDP connection established successfully!")
            return proc
            
    print("[Chrome] Warning: CDP did not respond within 10 seconds.")
    return proc

async def get_authenticated_linkedin_page(playwright_instance):
    """Connects to CDP, navigates to LinkedIn, and waits until authenticated."""
    browser = await playwright_instance.chromium.connect_over_cdp(CDP_URL)
    context = browser.contexts[0]
    
    # Reuse an existing tab or open a new one
    page = None
    for p in context.pages:
        if "linkedin.com" in p.url:
            page = p
            break
            
    if not page:
        page = context.pages[0] if context.pages else await context.new_page()

    await page.goto("https://www.linkedin.com/jobs/", timeout=45000, wait_until="domcontentloaded")
    await page.wait_for_timeout(3000)

    url = page.url
    if "login" in url or "authwall" in url or "checkpoint" in url:
        print("\n" + "="*70)
        print(" [ACTION REQUIRED] Chrome has opened to LinkedIn Sign-in.")
        print(" Please log in or click 'Sign in with Google' in the Chrome window.")
        print(" Waiting for active session...")
        print("="*70 + "\n")
        
        # Wait up to 180 seconds for user to sign in
        for i in range(90):
            await page.wait_for_timeout(2000)
            cur_url = page.url
            if "feed" in cur_url or "jobs" in cur_url or "mynetwork" in cur_url:
                print(f"[Auth] Successfully authenticated! Current URL: {cur_url}")
                break
            if i % 10 == 0 and i > 0:
                print(f"[Auth] Still waiting for login... ({i*2}s elapsed)")
        else:
            raise TimeoutError("Timed out waiting for LinkedIn authentication.")

    print(f"[Auth] LinkedIn session verified: {page.url}")
    return browser, context, page

if __name__ == "__main__":
    launch_chrome_cdp()
    async def test():
        async with async_playwright() as p:
            browser, context, page = await get_authenticated_linkedin_page(p)
            print("Session ready for job harvesting.")
    asyncio.run(test())
