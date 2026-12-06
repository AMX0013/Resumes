import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://www.ust.com/en/jobsearch", wait_until="networkidle")
        await page.wait_for_timeout(4000)

        # Inspect the rendered cards or search results
        cards = await page.eval_on_selector_all(".coveo-result-frame, .coveo-list-layout, .coveo-result-cell", """
            els => els.map(e => {
                const a = e.querySelector('a');
                return {
                    title: e.innerText.slice(0, 100),
                    href: a ? a.href : null,
                    onclick: a ? a.getAttribute('onclick') : null
                };
            })
        """)
        print(f"Rendered cards count: {len(cards)}")
        for c in cards[:5]:
            print(c)

        # Also let's inspect window.location or template scripts
        template_html = await page.evaluate("() => document.getElementById('search') ? document.getElementById('search').innerHTML.slice(0, 2000) : 'none'")
        print("Search div snippet:", template_html[:500])

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
