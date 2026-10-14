import asyncio
import os
import sys
from playwright.async_api import async_playwright

sys.path.append(os.path.dirname(__file__))
from linkedin_easy_apply import LinkedInEasyApplySolver
from brave_laya_orchestrator import ensure_brave_cdp

async def main():
    await ensure_brave_cdp()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = await context.new_page()

        # Target job: Member of Technical Staff, Agents
        test_url = "https://www.linkedin.com/jobs/view/4470045215/"
        print(f"Testing Easy Apply on {test_url}")

        solver = LinkedInEasyApplySolver(page)
        res = await solver.execute_easy_apply(test_url)
        print("RESULT:", res)

        await page.close()

if __name__ == "__main__":
    asyncio.run(main())
