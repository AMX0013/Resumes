import asyncio
from playwright.async_api import async_playwright

async def inspect():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        await page.goto("https://job-boards.greenhouse.io/togetherai/jobs/4385540007", wait_until="domcontentloaded")
        await asyncio.sleep(2.5)
        
        # Check all elements that have role=combobox or aria-haspopup or select-like classes
        candidates = await page.query_selector_all('button, [role="combobox"], [aria-haspopup="listbox"], [data-testid*="select"]')
        print(f"Total potential custom select controls: {len(candidates)}")
        for i, c in enumerate(candidates):
            txt = (await c.inner_text()).strip().replace('\n', ' ')
            tag = await c.evaluate("e => e.tagName")
            role = await c.get_attribute("role") or ""
            id_ = await c.get_attribute("id") or ""
            cls = await c.get_attribute("class") or ""
            print(f"#{i} [{tag}|role={role}|id={id_}] Text: '{txt[:40]}' | Class: '{cls[:30]}'")

                
        await page.close()

if __name__ == "__main__":
    asyncio.run(inspect())
