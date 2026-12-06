import asyncio
import json
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()
        
        captured_apis = []
        
        async def handle_response(response):
            url = response.url
            if any(k in url.lower() for k in ['coveo', 'search', 'candidate', 'job', 'ripplehire']):
                try:
                    content_type = response.headers.get('content-type', '')
                    if 'json' in content_type:
                        data = await response.json()
                        captured_apis.append({'url': url, 'data': data})
                        print(f"[API Captured] {url} -> JSON with {len(str(data))} chars")
                except Exception as e:
                    pass

        page.on('response', handle_response)
        
        print("Navigating to https://www.ust.com/en/jobsearch ...")
        try:
            await page.goto("https://www.ust.com/en/jobsearch", wait_until="networkidle", timeout=30000)
            print("Page title:", await page.title())
            await page.wait_for_timeout(5000)
        except Exception as e:
            print("Jobsearch navigation error:", e)

        print(f"\nTotal JSON APIs captured: {len(captured_apis)}")
        for i, item in enumerate(captured_apis):
            print(f"--- API {i+1}: {item['url']} ---")
            dump = json.dumps(item['data'])[:500]
            print(dump)

        # Save captured data
        with open("scripts/scratch/captured_jobsearch_apis.json", "w", encoding="utf-8") as f:
            json.dump(captured_apis, f, indent=2)

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
