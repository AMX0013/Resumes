import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        url = "https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE#apply/job/65032"
        await page.goto(url, wait_until="networkidle")
        await page.wait_for_timeout(2000)

        # Look for "I Agree" button
        agree_btn = page.locator("text='I Agree'")
        if await agree_btn.count() > 0:
            print("Found 'I Agree' button, clicking...")
            await agree_btn.first.click()
            await page.wait_for_timeout(3000)

        title = await page.title()
        text = await page.inner_text("body")
        print("Page Title:", title)
        print("Page URL:", page.url)
        print("Text after agree:")
        for line in [l.strip() for l in text.split("\n") if l.strip()][:25]:
            print(" ", line)

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
