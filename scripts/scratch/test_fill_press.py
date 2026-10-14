import asyncio
from playwright.async_api import async_playwright

async def test_fill_vs_press():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/5233669007", wait_until="domcontentloaded")
        await asyncio.sleep(2)

        # 1. Fill first_name using click + fill
        fn = await page.query_selector('input#first_name')
        await fn.click()
        await fn.fill("Amudheswaran")

        # 2. Fill last_name using click + type
        ln = await page.query_selector('input#last_name')
        await ln.click()
        await ln.type("Sankaranarayanan", delay=20)

        # 3. Location (City) combobox
        loc = await page.query_selector('input#candidate-location')
        await loc.click()
        await loc.type("San Francisco, CA", delay=30)
        await asyncio.sleep(0.5)
        await page.keyboard.press("ArrowDown")
        await page.keyboard.press("Enter")

        await asyncio.sleep(1.5)
        # Take screenshot
        await page.screenshot(path="Job_Aplications/screenshots/test_fill_press.png")
        
        # Check errors
        errs = await page.evaluate('''() => {
            return Array.from(document.querySelectorAll('.field-error, [aria-invalid="true"], [id*="error"]'))
                .map(e => ({ tag: e.tagName, id: e.id, text: e.innerText.trim(), visible: e.offsetParent !== null }));
        }''')
        print("Errors found:", [e for e in errs if e['visible']])
        await browser.close()

asyncio.run(test_fill_vs_press())
