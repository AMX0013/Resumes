import asyncio
from playwright.async_api import async_playwright
import sys
sys.path.append("scripts/auto_apply")
from auto_applier import DeterministicJobApplier

async def debug_inside():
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

    # Step-by-step through _fill_deterministic_fields
    personal = applier.profile.get("personal", {})
    prefs = applier.profile.get("preferences", {})
    docs = applier.profile.get("documents", {})
    skills = applier.profile.get("skill_ratings", {})

    # 1. Combos
    combos = await page.query_selector_all('input[role="combobox"], [role="combobox"] input, div.select__input input')
    for c in combos:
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
        target_choice = None
        if any(k in combo_context for k in ["sponsorship", "visa"]):
            target_choice = "Yes"
        elif any(k in combo_context for k in ["authorized", "legally authorized", "authorization"]):
            target_choice = "Yes"
        elif any(k in combo_context for k in ["location", "city", "candidate-location"]):
            target_choice = "San Francisco, CA"
        elif any(k in combo_context for k in ["discipline", "major", "field of study"]):
            target_choice = "Computer Science"
        elif any(k in combo_context for k in ["school", "university", "college"]):
            target_choice = "State University of New York at Buffalo"
        elif any(k in combo_context for k in ["bay area", "based in", "located in"]):
            target_choice = "No"
        elif any(k in combo_context for k in ["education", "degree"]):
            target_choice = "Master"

        if target_choice:
            await c.click()
            await asyncio.sleep(0.1)
            await c.fill("")
            await c.type(target_choice, delay=10)
            await asyncio.sleep(0.4)
            opt = await page.query_selector(f'[role="option"]:has-text("{target_choice}"), li:has-text("{target_choice}"), div.select__option:has-text("{target_choice}")')
            if opt:
                await opt.click()
            else:
                await page.keyboard.press("ArrowDown")
                await page.keyboard.press("Enter")
            await asyncio.sleep(0.1)
            errs = await get_errs()
            if errs:
                print("Triggered during combo:", target_choice, errs)
                return

    print("After all combos errs:", await get_errs())

    # 2. Text inputs
    inputs = await page.query_selector_all('input[type="text"]:not([role="combobox"]), input[type="email"], input[type="tel"], input:not([type]):not([role="combobox"]), textarea')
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
        val_to_type = None
        if any(k in context_text for k in ["first name", "firstname", "first_name", "fname"]):
            val_to_type = personal.get("first_name")
        elif any(k in context_text for k in ["last name", "lastname", "last_name", "lname"]):
            val_to_type = personal.get("last_name")
        elif any(k in context_text for k in ["email", "e-mail"]):
            val_to_type = personal.get("email")
        elif any(k in context_text for k in ["phone", "mobile"]):
            val_to_type = personal.get("phone")
        elif "linkedin" in context_text:
            val_to_type = personal.get("linkedin")
        elif any(k in context_text for k in ["days per week", "office"]):
            val_to_type = "Yes, I am fully open and willing to work on-site / hybrid (2+ days/week) or relocate as required."

        if val_to_type:
            await inp.click()
            await inp.fill("")
            await inp.type(str(val_to_type), delay=8)
            await inp.evaluate('''el => {
                el.dispatchEvent(new Event('input', { bubbles: true }));
                el.dispatchEvent(new Event('change', { bubbles: true }));
                el.dispatchEvent(new Event('blur', { bubbles: true }));
            }''')
            errs = await get_errs()
            if errs:
                print(f"Triggered during text input {idx} ({context_text[:25]} -> {val_to_type}):", errs)
                return

    print("After all text inputs errs:", await get_errs())
    await applier.close()

asyncio.run(debug_inside())
