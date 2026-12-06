import asyncio
import json
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        coveo_info = {}

        async def handle_response(res):
            if "coveo.com/rest/search/v2" in res.url:
                coveo_info['url'] = res.url
                coveo_info['headers'] = await res.request.all_headers()
                coveo_info['post_data'] = res.request.post_data
                print("Captured via response handler!")

        page.on('response', handle_response)
        await page.goto("https://www.ust.com/en/jobsearch", wait_until="networkidle")
        await page.wait_for_timeout(4000)

        with open("scripts/scratch/coveo_request_spec.json", "w", encoding="utf-8") as f:
            json.dump(coveo_info, f, indent=2)

        print("Wrote coveo_request_spec.json successfully.")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
