import asyncio
from playwright.async_api import async_playwright
import sys
sys.path.append("scripts/auto_apply")
from auto_applier import DeterministicJobApplier

async def test_no_enter():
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

    # Test school combobox without ever pressing Enter
    school_input = await page.query_selector('input#school--0')
    if school_input:
        await school_input.click()
        await school_input.fill("")
        await school_input.type("Buffalo", delay=10)
        await asyncio.sleep(0.5)

        # Look for option in select__menu
        menu_opt = await page.query_selector('.select__option, [role="option"]')
        if menu_opt:
            print("Found option:", await menu_opt.inner_text())
            await menu_opt.click()
        else:
            print("No menu_opt found, pressing Tab instead of Enter")
            await page.keyboard.press("Tab")

    print("Errors after selecting school without Enter:", await get_errs())
    await applier.close()

asyncio.run(test_no_enter())
