import asyncio
from playwright.async_api import async_playwright

async def find_validation_trigger():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/5233669007", wait_until="domcontentloaded")
        await asyncio.sleep(2)

        # Check initial error count
        c1 = await page.evaluate("() => document.querySelectorAll('[aria-invalid=\"true\"], .field-error').length")
        print("Initial errors before touching anything:", c1)

        # Check error count after focusing first name and blurring
        fn = await page.query_selector('input#first_name')
        await fn.click()
        await page.keyboard.press("Tab")
        await asyncio.sleep(0.5)
        c2 = await page.evaluate("() => document.querySelectorAll('[aria-invalid=\"true\"], .field-error').length")
        print("Errors after tab away without typing:", c2)

        # Check error count after typing first name
        await fn.click()
        await fn.type("Amudheswaran")
        await page.keyboard.press("Tab")
        await asyncio.sleep(0.5)
        c3 = await page.evaluate("() => document.querySelectorAll('[aria-invalid=\"true\"], .field-error').length")
        print("Errors after typing valid first name and tab:", c3)
        await browser.close()

asyncio.run(find_validation_trigger())
