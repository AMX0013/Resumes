import asyncio
import os
import re
import urllib.request
import subprocess
import time
from playwright.async_api import async_playwright

CDP_URL = "http://127.0.0.1:9222"
BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"

def ensure_brave():
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
        if req.getcode() == 200:
            return True
    except Exception:
        pass
    print("[+] Launching Brave on 9222...")
    ps_cmd = f'Start-Process "{BRAVE_EXE}" -ArgumentList @("--remote-debugging-port=9222", "--restore-last-session")'
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    for _ in range(15):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
            if req.getcode() == 200:
                print("[+] Brave CDP ready!")
                return True
        except Exception:
            pass
    return False

async def check_email():
    ensure_brave()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        page = await context.new_page()
        try:
            print("Navigating to Gmail Applications folder...")
            await page.goto("https://mail.google.com/mail/u/1/#label/Applications", timeout=30000)
            await page.wait_for_selector("tr", timeout=15000)
            await asyncio.sleep(2)
            
            # Look for row with Together
            rows = await page.query_selector_all("tr")
            print(f"Total rows found: {len(rows)}")
            # Look for row 0 or Together
            row = await page.query_selector('tr:has-text("Together AI"), tr:has-text("Together")')
            if row:
                print("\n[+] Found Together AI confirmation email! Clicking to open...")
                await row.click()
                await asyncio.sleep(4)
                os.makedirs("Job_Aplications/screenshots", exist_ok=True)
                proof_path = "Job_Aplications/screenshots/email_proof_togetherai_verified.png"
                await page.screenshot(path=proof_path, full_page=True)
                print(f"[✓] Saved proof screenshot to {proof_path}")
            else:
                print("[-] No Together email row found.")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(check_email())
