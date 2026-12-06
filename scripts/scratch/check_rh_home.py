import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        url = "https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE"
        print("Navigating to candidate portal...")
        await page.goto(url, wait_until="networkidle")
        await page.wait_for_timeout(3000)

        title = await page.title()
        print("Title:", title)
        
        # Check text on the home page
        text = await page.inner_text("body")
        print("Home text snippet:")
        print(text[:1000])

        # Take screenshot of candidate portal home
        await page.screenshot(path="scripts/scratch/rh_home.png")
        print("Saved rh_home.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
