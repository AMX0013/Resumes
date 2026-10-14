import asyncio
from playwright.async_api import async_playwright
import sys
sys.path.append("scripts/auto_apply")
from auto_applier import DeterministicJobApplier

async def test_full_trace():
    applier = DeterministicJobApplier(headless=True)
    await applier.initialize()
    page = applier.page
    await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/5233669007", wait_until="domcontentloaded")
    await asyncio.sleep(2)

    async def get_errs():
        return await page.evaluate('''() => {
            const el = Array.from(document.querySelectorAll('*')).filter(e => e.children.length === 0 && e.offsetParent !== null && /is required|required/i.test(e.innerText) && !e.innerText.includes('indicates a'));
            return el.map(e => e.innerText.trim());
        }''')

    print("Initial errs:", await get_errs())

    # Step 1: resume
    f = await page.query_selector('input[type="file"]')
    if f:
        await f.set_input_files("Resumes/6/base/AmudheswaranResume26.pdf")
    print("After resume:", await get_errs())

    # Step 2: call _fill_deterministic_fields
    await applier._fill_deterministic_fields("https://job-boards.greenhouse.io/togetherai/jobs/5233669007")
    print("After _fill_deterministic_fields:", await get_errs())

    await applier.close()

asyncio.run(test_full_trace())
