import asyncio
from playwright.async_api import async_playwright
import json

async def check_single_field():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/5233669007", wait_until="domcontentloaded")
        await asyncio.sleep(2)

        async def get_errs():
            return await page.evaluate('''() => {
                const el = Array.from(document.querySelectorAll('*')).filter(e => e.children.length === 0 && e.offsetParent !== null && /is required|required/i.test(e.innerText) && !e.innerText.includes('indicates a'));
                return el.map(e => e.innerText.trim());
            }''')

        print("1. Initial:", await get_errs())

        inp = await page.query_selector('input#first_name')
        await inp.scroll_into_view_if_needed()
        await inp.click()
        print("2. After click first_name:", await get_errs())

        await inp.fill("")
        print("3. After fill(''):", await get_errs())

        await inp.type("Amudheswaran", delay=8)
        print("4. After type('Amudheswaran'):", await get_errs())

        # Test evaluating dispatch
        await inp.evaluate('''el => {
            el.dispatchEvent(new Event('input', { bubbles: true }));
            el.dispatchEvent(new Event('change', { bubbles: true }));
            el.dispatchEvent(new Event('blur', { bubbles: true }));
        }''')
        print("5. After events dispatch:", await get_errs())

        await browser.close()

asyncio.run(check_single_field())
