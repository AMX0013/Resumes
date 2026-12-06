import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        test_ids = ['66667', '64366', '65911', '66015', '61907']
        for jid in test_ids:
            url = f"https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE#apply/job/{jid}"
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_timeout(1500)
            agree_btn = page.locator("text='I Agree'")
            if await agree_btn.count() > 0:
                await agree_btn.first.click()
                await page.wait_for_timeout(1500)
            
            title = await page.title()
            text = await page.inner_text("body")
            first_lines = [l.strip() for l in text.split("\n") if l.strip()][:5]
            print(f"[{jid}] Title: {title} | Header: {' | '.join(first_lines)}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
