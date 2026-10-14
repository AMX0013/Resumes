import asyncio
import os
import sys
import json
from playwright.async_api import async_playwright

sys.path.append(os.path.dirname(__file__))
from brave_laya_orchestrator import ensure_brave_cdp

async def inspect():
    await ensure_brave_cdp()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = await context.new_page()

        test_url = "https://www.linkedin.com/jobs/view/4470045215/"
        print(f"Navigating to {test_url}...")
        await page.goto(test_url, wait_until="domcontentloaded", timeout=45000)
        await page.wait_for_timeout(3000)

        apply_btn = page.locator("button:has-text('Easy Apply'), button[aria-label*='Easy Apply']").first
        if await apply_btn.is_visible():
            print("Clicking Easy Apply button...")
            await apply_btn.click()
            await page.wait_for_timeout(2500)

            # Evaluate radios in dialog
            res = await page.evaluate(r'''() => {
                const dialog = document.querySelector('dialog[open], dialog');
                if (!dialog) return 'NO_DIALOG';
                
                const radios = Array.from(dialog.querySelectorAll('input[type="radio"]')).map(r => ({
                    id: r.id,
                    value: r.value,
                    checked: r.checked,
                    parentTag: r.parentElement.tagName,
                    parentText: r.parentElement.innerText.trim(),
                    closestFieldset: r.closest('fieldset') ? r.closest('fieldset').innerText.trim() : null,
                    closestRadiogroup: r.closest('[role="radiogroup"]') ? r.closest('[role="radiogroup"]').innerText.trim() : null,
                    closestDiv: r.closest('div[data-test-form-builder-radio-button-form-component]') ? 'FOUND' : 'NOT'
                }));
                return radios;
            }''')
            print("RADIOS EVALUATION:")
            print(json.dumps(res, indent=2))
        else:
            print("Apply button not visible!")

        # Keep open for a bit
        await page.wait_for_timeout(2000)

if __name__ == "__main__":
    asyncio.run(inspect())
