import asyncio
from playwright.async_api import async_playwright
import sys
sys.path.append("scripts/auto_apply")
from auto_applier import DeterministicJobApplier

async def test_section_by_section():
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

    # Upload resume
    f = await page.query_selector('input[type="file"]')
    if f: await f.set_input_files("Resumes/6/base/AmudheswaranResume26.pdf")

    # Let's inspect each loop in _fill_deterministic_fields
    personal = applier.profile.get("personal", {})
    work_auth = applier.profile.get("work_authorization", {})
    eeo = applier.profile.get("eeo_demographics", {})
    prefs = applier.profile.get("preferences", {})
    docs = applier.profile.get("documents", {})
    skills = applier.profile.get("skill_ratings", {})

    print("Errors before Combos:", await get_errs())

    # Section 1: Combos
    combos = await page.query_selector_all('input[role="combobox"], [role="combobox"] input, div.select__input input')
    for c in combos:
        if not await c.is_visible(): continue
        # do combo logic...
    print("Errors after Combos loop without clicking:", await get_errs())

    # Let's test Section 2: Text inputs
    inputs = await page.query_selector_all('input[type="text"]:not([role="combobox"]), input[type="email"], input[type="tel"], input:not([type]):not([role="combobox"]), textarea')
    print(f"Text inputs count: {len(inputs)}")
    for idx, inp in enumerate(inputs):
        if not await inp.is_visible(): continue
        context_text = await inp.evaluate('''el => {
            let txt = (el.name || '') + ' ' + (el.id || '') + ' ' + (el.placeholder || '') + ' ' + (el.getAttribute('aria-label') || '');
            const label = el.closest('label') || document.querySelector(`label[for="${el.id}"]`);
            if (label) txt += ' ' + label.innerText;
            const fieldset = el.closest('fieldset, [data-ui="form-field"]');
            if (fieldset) txt += ' ' + fieldset.innerText;
            return txt.replace(/\\s+/g, ' ').toLowerCase();
        }''')
        errs = await get_errs()
        if errs:
            print(f"Triggered at input {idx} ({context_text[:30]}): {errs}")
            break
        # Fill it
        # ...
    
    await applier.close()

asyncio.run(test_section_by_section())
