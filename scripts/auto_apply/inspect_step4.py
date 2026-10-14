import os
import sys
import json
import asyncio
from playwright.async_api import async_playwright
sys.path.append(os.path.dirname(__file__))
from brave_laya_orchestrator import ensure_brave_cdp

async def inspect():
    await ensure_brave_cdp()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = await context.new_page()

        test_url = "https://www.linkedin.com/jobs/view/4470045215/"
        print(f"Navigating to {test_url}...")
        await page.goto(test_url, wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(3000)

        apply_btn = page.locator("button:has-text('Easy Apply'), button[aria-label*='Easy Apply']").first
        await apply_btn.click()
        await page.wait_for_timeout(2000)

        # Step 1: Fill phone and click Next
        tel_input = page.locator("dialog input[type='tel']").first
        if await tel_input.is_visible():
            await tel_input.fill("7169364552")
        await page.locator("dialog button:has-text('Next')").first.click()
        await page.wait_for_timeout(2000)

        # Step 2: Next
        await page.locator("dialog button:has-text('Next')").first.click()
        await page.wait_for_timeout(2000)

        # Step 3: Next
        await page.locator("dialog button:has-text('Next')").first.click()
        await page.wait_for_timeout(2000)

        # Now on Step 4 (Additional Questions)
        print("Now on Step 4! Clicking Yes radio...")
        yes_radio = page.locator("div[role='radio']:has-text('Yes'), label:has-text('Yes')").first
        await yes_radio.click()
        await page.wait_for_timeout(1000)

        # Click Review
        review_btn = page.locator("dialog button:has-text('Review')").first
        print("Clicking Review button...")
        await review_btn.click()
        await page.wait_for_timeout(3000)

        # Screenshot the result after Review
        screenshot_path = os.path.join(os.path.dirname(__file__), "step4_to_review.png")
        await page.screenshot(path=screenshot_path)
        print(f"Captured screenshot after review click: {screenshot_path}")

        # Check for Submit application button
        submit_btn = page.locator("dialog button:has-text('Submit application'), dialog button:has-text('Submit')").first
        is_submittable = await submit_btn.is_visible()
        print(f"Is Submit Application button visible now? {is_submittable}")

if __name__ == "__main__":
    asyncio.run(inspect())
