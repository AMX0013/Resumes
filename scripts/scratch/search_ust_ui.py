import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        
        print("Navigating to https://www.ust.com/en/jobsearch ...")
        await page.goto("https://www.ust.com/en/jobsearch", wait_until="networkidle")
        await page.wait_for_timeout(3000)

        # Look for search input
        search_input = page.locator("input[type='text'], input[placeholder*='search' i], .magic-box-input input")
        count = await search_input.count()
        print(f"Found {count} search inputs")
        if count > 0:
            await search_input.first.fill("AI Agent")
            await page.keyboard.press("Enter")
            await page.wait_for_timeout(4000)
            
            # Check results
            links = await page.eval_on_selector_all("a", "els => els.map(e => ({ text: e.innerText.trim(), href: e.href })).filter(e => e.text.length > 5)")
            print(f"Found {len(links)} links after search:")
            for l in links[:15]:
                print("  ", l)

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
