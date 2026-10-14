import asyncio
from playwright.async_api import async_playwright
import sys
sys.path.append("scripts/auto_apply")
from auto_applier import DeterministicJobApplier

async def test_order():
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

    personal = applier.profile.get("personal", {})
    prefs = applier.profile.get("preferences", {})

    print("Initial errs:", await get_errs())

    # 1. Fill Text Inputs FIRST
    inputs = await page.query_selector_all('input[type="text"]:not([role="combobox"]), input[type="email"], input[type="tel"], textarea')
    for inp in inputs:
        if not await inp.is_visible(): continue
        ctx = await inp.evaluate('el => (el.name || "") + " " + (el.id || "") + " " + (el.closest("label, .field-wrapper")?.innerText || "")')
        val = None
        if "first_name" in ctx.lower() or "first name" in ctx.lower(): val = personal.get("first_name")
        elif "last_name" in ctx.lower() or "last name" in ctx.lower(): val = personal.get("last_name")
        elif "email" in ctx.lower(): val = personal.get("email")
        elif "phone" in ctx.lower(): val = personal.get("phone")
        elif "linkedin" in ctx.lower(): val = personal.get("linkedin")
        elif "days per week" in ctx.lower() or "office" in ctx.lower(): val = "Yes, open to on-site."

        if val:
            await inp.click()
            await inp.fill("")
            await inp.type(str(val), delay=5)
            await inp.evaluate('el => el.dispatchEvent(new Event("change", { bubbles: true }))')

    print("After text inputs errs:", await get_errs())

    # 2. Combos SECOND
    combos = await page.query_selector_all('input[role="combobox"], [role="combobox"] input, div.select__input input')
    for c in combos:
        if not await c.is_visible(): continue
        c_id = await c.get_attribute("id") or ""
        ctx = await c.evaluate('el => el.closest(".field-wrapper, .select__container, .form-group")?.innerText || ""')
        choice = None
        if "sponsorship" in ctx.lower(): choice = "Yes"
        elif "location" in ctx.lower() or "city" in ctx.lower(): choice = "San Francisco, CA"
        elif "bay area" in ctx.lower(): choice = "No"
        elif "degree" in ctx.lower(): choice = "Master"
        elif "discipline" in ctx.lower(): choice = "Computer Science"

        if choice:
            await c.click()
            await c.fill("")
            await c.type(choice, delay=10)
            await asyncio.sleep(0.5)
            opt = await page.query_selector(f'.select__menu .select__option:has-text("{choice}"), div.select__option:has-text("{choice}")')
            if opt and await opt.is_visible():
                await opt.click()
            else:
                await c.press("Tab")

    print("After combos errs:", await get_errs())
    await page.screenshot(path="Job_Aplications/screenshots/test_order_result.png", full_page=True)
    await applier.close()

asyncio.run(test_order())
