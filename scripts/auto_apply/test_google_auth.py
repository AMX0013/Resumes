import asyncio
import os
import sys
import urllib.request
import subprocess
from playwright.async_api import async_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

CDP_URL = "http://127.0.0.1:9222"
BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
FONZI_URL = "https://talent.fonzi.ai/?utm_source=linkedin&utm_medium=job-post&utm_campaign=job_postings&utm_content=swe"

async def ensure_brave_cdp():
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
        if req.getcode() == 200:
            print("[CDP] Brave port 9222 is active.")
            return
    except Exception:
        pass

    print("[Brave] Starting Brave with remote debugging on port 9222...")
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

async def test_auth():
    await ensure_brave_cdp()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        page = await context.new_page()
        try:
            print(f"[+] Navigating to: {FONZI_URL}")
            await page.goto(FONZI_URL, wait_until="domcontentloaded", timeout=30000)
            await page.wait_for_timeout(3000)

            print("[+] Page Title:", await page.title())

            apply_entry = page.locator("a:has-text('Apply'), button:has-text('Apply'), a:has-text('Get Started'), button:has-text('Get Started')").first
            if await apply_entry.is_visible():
                print("[+] Clicking initial Apply/Get Started button...")
                await apply_entry.click()
                await page.wait_for_timeout(3000)
            
            google_btn = page.locator("button:has-text('Sign in with Google'), a:has-text('Sign in with Google'), button:has-text('Continue with Google'), [data-provider='google']").first
            if await google_btn.is_visible():
                print("[+] Found 'Sign in with Google' button! Clicking...")
                
                popup = None
                try:
                    async with page.expect_popup(timeout=6000) as popup_info:
                        await google_btn.click()
                    popup = await popup_info.value
                    print("[+] Google Auth Popup opened:", popup.url)
                    await popup.wait_for_timeout(3000)
                except Exception as e:
                    print("[!] No popup detected, checking page URL...")

                target = popup if popup else page
                if "accounts.google.com" in target.url:
                    print("[+] Google Auth active! Selecting account...")
                    acc = target.locator("div[data-identifier*='amudh'], div:has-text('amudhes'), div[role='link']").first
                    if await acc.is_visible():
                        await acc.click()
                        print("[+] Clicked Google account!")
                        await target.wait_for_timeout(4000)

                await page.wait_for_timeout(6000)
                os.makedirs("Job_Aplications/screenshots", exist_ok=True)
                await page.screenshot(path="Job_Aplications/screenshots/fonzi_post_auth.png")
                print("[+] Saved post-auth snapshot: Job_Aplications/screenshots/fonzi_post_auth.png")
                print("[+] Post-Auth URL:", page.url)
                print("[+] Post-Auth Title:", await page.title())
            else:
                print("[!] 'Sign in with Google' button not found.")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(test_auth())
