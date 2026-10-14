import asyncio
import urllib.request
import subprocess
import os
import sys
from playwright.async_api import async_playwright

BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
CDP_URL = "http://127.0.0.1:9222"

def ensure_brave():
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
        if req.getcode() == 200:
            print("[+] Brave already listening on 9222")
            return
    except Exception:
        pass

    print("[+] Launching Brave with CDP port 9222...")
    ps_cmd = f'Start-Process "{BRAVE_EXE}" -ArgumentList @("--remote-debugging-port=9222", "--restore-last-session")'
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    import time
    for _ in range(20):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
            if req.getcode() == 200:
                print("[+] Brave CDP is ready!")
                return
        except Exception:
            pass
    raise RuntimeError("Failed to connect to Brave CDP")

async def test_gmail():
    ensure_brave()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        ctx = browser.contexts[0]
        # Use existing page or create new without closing last
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        
        target_url = "https://mail.google.com/mail/u/1/#label/Applications"
        print(f"[+] Navigating to: {target_url}")
        await page.goto(target_url, wait_until="domcontentloaded", timeout=20000)
        await asyncio.sleep(5)
        
        title = await page.title()
        print(f"[+] Current Title: {title}")
        print(f"[+] Current URL: {page.url}")
        
        # Check text
        body = await page.evaluate("() => document.body.innerText")
        print(f"[+] Body length: {len(body)}")
        print(f"[+] Contains 'HeyGen': {'heygen' in body.lower()}")
        print(f"[+] Contains 'Together': {'together' in body.lower()}")
        
        shot_path = os.path.abspath("Job_Aplications/screenshots/debug_gmail_view.png")
        await page.screenshot(path=shot_path)
        print(f"[✓] Screenshot saved to: {shot_path}")

if __name__ == "__main__":
    asyncio.run(test_gmail())
