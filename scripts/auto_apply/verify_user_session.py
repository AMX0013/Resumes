import os
import sys
import asyncio
import subprocess
from playwright.async_api import async_playwright

JUNCTION_DIR = r"C:\Users\Amudh\ChromeUserDataJunction"
REAL_USER_DATA = r"C:\Users\Amudh\AppData\Local\Google\Chrome\User Data"

def ensure_junction():
    if not os.path.exists(JUNCTION_DIR):
        print(f"[Setup] Creating directory junction: {JUNCTION_DIR} -> {REAL_USER_DATA}")
        subprocess.run(["powershell", "-Command", f'New-Item -ItemType Junction -Path "{JUNCTION_DIR}" -Target "{REAL_USER_DATA}"'], check=True)

async def verify():
    ensure_junction()
    
    # Close any running Chrome so the profile lock is released
    print("[1/3] Releasing lock on Chrome User Data directory...")
    subprocess.run(["powershell", "-Command", "Get-Process chrome -ErrorAction SilentlyContinue | Stop-Process -Force -ErrorAction SilentlyContinue"], check=True)
    await asyncio.sleep(2)
    
    print("[2/3] Launching Chrome directly with your Default profile (amudhes@gmail.com)...")
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=JUNCTION_DIR,
            channel="chrome",
            headless=False,
            args=[
                "--profile-directory=Default",
                "--no-first-run",
                "--disable-blink-features=AutomationControlled"
            ]
        )
        page = context.pages[0] if context.pages else await context.new_page()
        
        print("[3/3] Navigating to LinkedIn to verify active session...")
        await page.goto("https://www.linkedin.com/jobs/", wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(3000)
        
        url = page.url
        title = await page.title()
        print(f"URL: {url}")
        print(f"Title: {title}")
        
        # Check cookies
        cookies = await context.cookies(["https://www.linkedin.com"])
        has_li_at = any(c["name"] == "li_at" for c in cookies)
        print(f"li_at cookie present: {has_li_at}")
        
        # Take screenshot
        screenshot_path = os.path.abspath("user_linkedin_verified.png")
        await page.screenshot(path=screenshot_path)
        print(f"Screenshot saved to: {screenshot_path}")
        
        # Check elements
        has_nav = await page.locator(".global-nav, #global-nav, nav[aria-label='Primary']").first.is_visible()
        is_guest = await page.locator("a:has-text('Sign in'), button:has-text('Sign in')").first.is_visible()
        
        if has_li_at or (has_nav and not is_guest):
            print("\n[SUCCESS] LinkedIn session is ACTIVE and verified! No login required!")
            return True
        else:
            print("\n[NOTICE] LinkedIn still shows guest page or login.")
            return False

if __name__ == "__main__":
    asyncio.run(verify())
