import asyncio
from playwright.async_api import async_playwright

async def test_react_inputs():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/5233669007", wait_until="domcontentloaded")
        await asyncio.sleep(2)
        
        # Test 1: fill and dispatchEvent
        first_name = await page.query_selector('input#first_name, input[name*="first_name"]')
        if first_name:
            await first_name.click()
            await first_name.fill("Amudheswaran")
            await first_name.evaluate('''el => {
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
                el.dispatchEvent(new Event('blur', { bubbles: true }));
            }''')

        # Test location city
        loc = await page.query_selector('input#job_application_location, input[id*="location"]')
        if loc:
            print("Found location input!")
            await loc.click()
            await loc.fill("San Francisco, CA")
            await loc.evaluate('''el => {
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
                el.dispatchEvent(new Event('blur', { bubbles: true }));
            }''')

        await asyncio.sleep(1)
        # Check if error message still exists
        errors = await page.evaluate('''() => {
            const errs = Array.from(document.querySelectorAll('.field-error, [aria-invalid="true"], [id*="error"]'));
            return errs.map(e => e.innerText.trim()).filter(Boolean);
        }''')
        print("Errors after event dispatch:", errors)
        await browser.close()

asyncio.run(test_react_inputs())
