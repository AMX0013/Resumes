import asyncio
from playwright.async_api import async_playwright

async def find_account():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        try:
            for u_idx in range(4):
                url = f"https://mail.google.com/mail/u/{u_idx}/#inbox"
                await page.goto(url, wait_until="domcontentloaded", timeout=10000)
                await asyncio.sleep(2.5)
                title = await page.title()
                print(f"Index /u/{u_idx}/: Title = '{title}' | URL = '{page.url}'")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(find_account())
