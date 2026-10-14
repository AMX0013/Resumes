import asyncio
from playwright.async_api import async_playwright

async def inspect_cards():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = None
        for pge in ctx.pages:
            if "linkedin.com/jobs" in pge.url:
                page = pge
                break
        if not page:
            page = ctx.pages[0]
            await page.goto("https://www.linkedin.com/jobs/", wait_until="domcontentloaded")
            await page.wait_for_timeout(3000)

        data = await page.evaluate("""() => {
            const allLinks = Array.from(document.querySelectorAll('a[href*="/jobs/view/"]'));
            return allLinks.map(a => {
                const card = a.closest('li') || a.closest('div');
                const cardText = card ? card.innerText : '';
                return {
                    text: a.innerText.trim(),
                    href: a.href,
                    easyApply: cardText.includes('Easy Apply')
                };
            });
        }""")
        print(f"Total jobs/view/ links: {len(data)}")
        for item in data[:15]:
            print(f"  [{item['text'][:35]}] (EasyApply: {item['easyApply']}) -> {item['href']}")

if __name__ == "__main__":
    asyncio.run(inspect_cards())
