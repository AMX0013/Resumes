import asyncio
import subprocess
import os
from playwright.async_api import async_playwright

async def main():
    junction = r"C:\Users\Amudh\ChromeUserDataJunction"
    cmd = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--remote-debugging-port=9222",
        f"--user-data-dir={junction}",
        "--profile-directory=Default",
        "--restore-last-session=false"
    ]
    proc = subprocess.Popen(cmd)
    await asyncio.sleep(3)

    p = await async_playwright().start()
    try:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = context.pages[0] if context.pages else await context.new_page()
        
        await page.goto("https://www.linkedin.com/login", timeout=45000, wait_until="networkidle")
        await page.wait_for_timeout(3000)
        
        # Check username field value
        user_val = await page.evaluate("() => document.querySelector('#username')?.value || ''")
        pass_val = await page.evaluate("() => document.querySelector('#password')?.value ? '***' : ''")
        print(f"Username filled: '{user_val}'")
        print(f"Password filled: '{pass_val}'")
        
        # Take a screenshot to inspect the state
        screenshot_path = os.path.abspath("login_page_state.png")
        await page.screenshot(path=screenshot_path)
        print(f"Screenshot saved to: {screenshot_path}")
        
    finally:
        await p.stop()
        proc.terminate()

if __name__ == "__main__":
    asyncio.run(main())
