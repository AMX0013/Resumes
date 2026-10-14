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

    # Run Section 1: Combos
    combos = await page.query_selector_all('input[role="combobox"], [role="combobox"] input, div.select__input input')
    for idx, c in enumerate(combos):
        if not await c.is_visible(): continue
        combo_context = await c.evaluate('''el => {
            let txt = (el.name || '') + ' ' + (el.id || '') + ' ' + (el.getAttribute('aria-label') || '') + ' ' + (el.placeholder || '');
            const wrapper = el.closest('.field-wrapper, .field, .select__container, .form-group, [data-ui="form-field"]') || el.parentElement;
            if (wrapper) {
                const label = wrapper.querySelector('label, legend, .select__placeholder, [id*="label"]');
                if (label) txt += ' ' + label.innerText;
                else txt += ' ' + wrapper.innerText;
            }
            return txt.replace(/\\s+/g, ' ').toLowerCase();
        }''')
        target_choice = "Yes" if "sponsorship" in combo_context else ("San Francisco, CA" if "location" in combo_context else None)
        if target_choice:
            await c.click()
            await c.fill("")
            await c.type(target_choice, delay=15)
            await asyncio.sleep(0.5)
            await page.keyboard.press("ArrowDown")
            await page.keyboard.press("Enter")
        errs = await get_errs()
        if errs:
            print(f"Triggered at combo {idx} ({combo_context[:30]}): {errs}")
            break

    print("After combos:", await get_errs())
    await applier.close()

asyncio.run(test_section_by_section())
