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
        await page.wait_for_timeout(2000)
        
        # Look for "Continue with Google" button or iframe
        # In the screenshot, there is a button with text "Continue with Google"
        google_btn = page.locator("button:has-text('Continue with Google'), div:has-text('Continue with Google'), [aria-label*='Google']").first
        if await google_btn.is_visible():
            print("Found 'Continue with Google' button! Clicking...")
            # Click and listen for popup or navigation
            async with context.expect_page(timeout=10000) as popup_info:
                await google_btn.click()
            popup = await popup_info.value
            await popup.wait_for_load_state("domcontentloaded")
            print(f"Popup opened: {popup.url}")
            await popup.wait_for_timeout(3000)
            await popup.screenshot(path="google_auth_popup.png")
            print("Screenshot saved to google_auth_popup.png")
        else:
            print("Could not find Continue with Google button.")
            
    except Exception as e:
        print(f"Error during Google sign-in attempt: {e}")
        # Take screenshot of page
        await page.screenshot(path="google_auth_error.png")
    finally:
        await p.stop()
        proc.terminate()

if __name__ == "__main__":
    asyncio.run(main())
