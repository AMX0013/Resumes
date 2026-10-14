import asyncio
from playwright.async_api import async_playwright
import json

async def trace_steps():
    with open("scripts/auto_apply/profile.json", "r") as f:
        profile = json.load(f)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/5233669007", wait_until="domcontentloaded")
        await asyncio.sleep(2)

        async def check(step_name):
            errs = await page.evaluate('''() => {
                const el = Array.from(document.querySelectorAll('*')).filter(e => e.children.length === 0 && e.offsetParent !== null && /is required|required/i.test(e.innerText));
                return el.map(e => e.innerText.trim());
            }''')
            print(f"[{step_name}] Visible error texts count: {len(errs)}")
            if errs:
                print("   Sample:", errs[:3])

        await check("At Load")

        # Step 1: Upload resume
        file_input = await page.query_selector('input[type="file"]')
        if file_input:
            await file_input.set_input_files("Resumes/6/base/AmudheswaranResume26.pdf")
            await asyncio.sleep(1)
            await check("After Resume Upload")

        # Step 2: Comboboxes
        combos = await page.query_selector_all('input[role="combobox"]')
        print(f"Total comboboxes: {len(combos)}")
        for idx, c in enumerate(combos):
            c_id = await c.get_attribute("id") or ""
            await c.click()
            await check(f"After Click Combobox {idx} ({c_id})")
            break

        await browser.close()

asyncio.run(trace_steps())
