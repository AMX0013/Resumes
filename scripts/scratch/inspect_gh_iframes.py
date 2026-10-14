import asyncio
from playwright.async_api import async_playwright

async def inspect():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto("https://job-boards.greenhouse.io/heygen/jobs/4659790007", wait_until="domcontentloaded")
        await asyncio.sleep(2)
        
        info = await page.evaluate('''() => {
            const iframes = Array.from(document.querySelectorAll('iframe'));
            return iframes.map(f => ({
                src: f.src,
                w: f.offsetWidth,
                h: f.offsetHeight,
                visible: f.offsetParent !== null
            }));
        }''')
        print("Iframes found:", len(info))
        for f in info:
            print(" ", f)
        await browser.close()

asyncio.run(inspect())
