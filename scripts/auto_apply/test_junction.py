import asyncio
import subprocess
import time
from playwright.async_api import async_playwright

async def main():
    junction = r"C:\Users\Amudh\ChromeUserDataJunction"
    cmd = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--remote-debugging-port=9222",
        f"--user-data-dir={junction}",
        "--profile-directory=Profile 2",
        "--restore-last-session=false"
    ]
    proc = subprocess.Popen(cmd)
    print("Launched Chrome via junction...")
    await asyncio.sleep(3)

    p = await async_playwright().start()
    try:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        print("Connected via CDP!")
        context = browser.contexts[0]
        
        # Use existing page or open a new one
        page = context.pages[0] if context.pages else await context.new_page()
        
        print("Navigating to https://www.linkedin.com/feed/ ...")
        await page.goto("https://www.linkedin.com/feed/", timeout=45000, wait_until="domcontentloaded")
        await page.wait_for_timeout(5000)
        
        url = page.url
        title = await page.title()
        print(f"Current URL: {url}")
        print(f"Page Title: {title}")
        
        # Check if user is logged in
        if "login" in url or "authwall" in url:
            print("[STATUS] LinkedIn requires login or shows authwall.")
        else:
            print("[SUCCESS] Logged in to LinkedIn successfully!")
            
    finally:
        await p.stop()
        proc.terminate()

if __name__ == "__main__":
    asyncio.run(main())
