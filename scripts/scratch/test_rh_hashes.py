import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        base = "https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE"
        
        # Test hashes:
        hashes = [
            "#job/65032",
            "#career/job/65032",
            "#view/job/65032",
            "#jobdetail/job/65032",
            "#detail/65032",
            "#apply/job/65032"
        ]

        for h in hashes:
            url = base + h
            print(f"\n--- Testing {h} ---")
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_timeout(2500)
            title = await page.title()
            text = await page.inner_text("body")
            lines = [l.strip() for l in text.split("\n") if l.strip()][:6]
            print(f"Title: {title} | Current URL: {page.url}")
            print(f"Lines: {' | '.join(lines)}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
