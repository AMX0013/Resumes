import asyncio
from playwright.async_api import async_playwright

async def inspect_gh_form():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/5233669007", wait_until="domcontentloaded")
        await asyncio.sleep(2)
        
        # Let's inspect all inputs
        inputs = await page.evaluate('''() => {
            const els = Array.from(document.querySelectorAll('input, textarea, select'));
            return els.map(e => ({
                id: e.id,
                name: e.name,
                type: e.type,
                role: e.getAttribute('role'),
                value: e.value,
                placeholder: e.placeholder,
                ariaLabel: e.getAttribute('aria-label'),
                className: e.className,
                wrapperText: e.closest('.field-wrapper, .field, [class*="field"]') ? e.closest('.field-wrapper, .field, [class*="field"]').innerText.trim() : ''
            }));
        }''')
        print(f"Total inputs on Together AI form: {len(inputs)}")
        for idx, inp in enumerate(inputs):
            print(f"[{idx}] id={inp['id']} name={inp['name']} type={inp['type']} role={inp['role']}")
            print(f"     wrapperText: {inp['wrapperText'][:70]}")
        await browser.close()

asyncio.run(inspect_gh_form())
