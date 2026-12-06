import asyncio
import json
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        
        coveo_req = None

        async def handle_request(req):
            nonlocal coveo_req
            if "coveo.com/rest/search/v2" in req.url:
                coveo_req = {
                    'url': req.url,
                    'method': req.method,
                    'headers': req.headers,
                    'post_data': req.post_data
                }
                print("Captured Coveo Search Request!")

        page.on('request', handle_request)
        await page.goto("https://www.ust.com/en/jobsearch", wait_until="networkidle")
        await page.wait_for_timeout(3000)

        with open("scripts/scratch/coveo_request_spec.json", "w", encoding="utf-8") as f:
            json.dump(coveo_req, f, indent=2)

        print("Saved coveo_request_spec.json")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
