import asyncio
from playwright.async_api import async_playwright

async def fill_all_comboboxes(page):
    combos = await page.query_selector_all('input[role="combobox"].select__input, input[role="combobox"]')
    print(f"Total comboboxes found: {len(combos)}")
    for cb in combos:
        if not await cb.is_visible():
            continue
        ctx = await cb.evaluate('''e => {
            let p = e.closest('.field-wrapper') || e.closest('.select') || e.closest('.select__container') || e.parentElement.parentElement;
            return p ? p.innerText.toLowerCase().replace(/\\s+/g, ' ') : '';
        }''')
        cb_id = await cb.get_attribute("id") or ""
        print(f"Combobox: id='{cb_id}' | ctx='{ctx[:65]}'")
        
        target_val = None
        if "legally authorized" in ctx or "authorized to work" in ctx:
            target_val = "Yes"
        elif "sponsorship" in ctx or "sponsor" in ctx:
            target_val = "Yes"
        elif "willing to work" in ctx or "in-office" in ctx or "hybrid" in ctx or "office" in ctx or "san francisco" in ctx or "days per week" in ctx:
            target_val = "Yes"
        elif "previously worked" in ctx or "worked for" in ctx or "ever worked" in ctx:
            target_val = "No"
        elif "gender" in ctx:
            target_val = "Male"
        elif "hispanic" in ctx or "latino" in ctx:
            target_val = "Decline"
        elif "veteran" in ctx:
            target_val = "I am not a protected veteran"
        elif "disability" in ctx:
            target_val = "No"
        elif "race" in ctx or "ethnic" in ctx:
            target_val = "Asian"
        elif "sexual orientation" in ctx:
            target_val = "Decline"
        elif "transgender" in ctx:
            target_val = "No"
            
        if target_val:
            try:
                await cb.click()
                await cb.fill(target_val)
                await asyncio.sleep(0.3)
                await cb.press("Enter")
                await asyncio.sleep(0.3)
                val = await cb.evaluate('e => (e.closest(".select__control") || e).innerText.replace(/\\n/g, " ")')
                print(f"  [✓] Set combobox '{cb_id}': {val.strip()[:40]}")
            except Exception as e:
                print(f"  [x] Error filling combobox '{cb_id}': {e}")

async def run():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/4385540007", wait_until="domcontentloaded")
        await asyncio.sleep(2)
        await fill_all_comboboxes(page)
        await page.screenshot(path="Job_Aplications/screenshots/test_togetherai_combobox.png", full_page=True)
        print("Screenshot saved to test_togetherai_combobox.png")
        await page.close()

if __name__ == "__main__":
    asyncio.run(run())
