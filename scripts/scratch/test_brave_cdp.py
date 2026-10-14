import asyncio
import urllib.request
import subprocess
import os
import sys
from playwright.async_api import async_playwright

BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
CDP_URL = "http://127.0.0.1:9222"

async def check_or_start_brave():
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
        if req.getcode() == 200:
            print("[+] Brave already listening on 9222")
            return
    except Exception:
        pass

    print("[+] Starting Brave with --remote-debugging-port=9222...")
    subprocess.run(["powershell", "-Command", f'Start-Process "{BRAVE_EXE}" -ArgumentList @("--remote-debugging-port=9222")'], check=True)
    for i in range(20):
        await asyncio.sleep(0.5)
        try:
            req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
            if req.getcode() == 200:
                print(f"[+] Connected to Brave CDP in {i*0.5}s!")
                return
        except Exception:
            pass
    print("[-] Could not reach CDP endpoint.")

async def test_email():
    await check_or_start_brave()
    async with async_playwright() as p:
        try:
            b = await p.chromium.connect_over_cdp(CDP_URL)
            ctx = b.contexts[0]
            page = await ctx.new_page()
            url = "https://mail.google.com/mail/u/1/#label/Applications"
            print(f"[+] Navigating to: {url}")
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)
            await asyncio.sleep(3)
            print("[+] Title:", await page.title())
            print("[+] URL:", page.url)
            rows = await page.query_selector_all('tr')
            print(f"[+] Found {len(rows)} rows in Applications label")
            await page.close()
        except Exception as e:
            print("[!] Playwright CDP error:", e)

if __name__ == "__main__":
    asyncio.run(test_email())
