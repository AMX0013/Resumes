import sys
import os
import asyncio
from playwright.async_api import async_playwright
sys.path.append(os.path.dirname(__file__))
from linkedin_session_manager import launch_chrome_cdp, get_authenticated_linkedin_page

async def inspect_jobs_page():
    launch_chrome_cdp()
    async with async_playwright() as p:
        browser, context, page = await get_authenticated_linkedin_page(p)
        
        await page.goto("https://www.linkedin.com/jobs/", wait_until="networkidle")
        await page.wait_for_timeout(3000)
        
        print("Page URL:", page.url)
        print("Page Title:", await page.title())
        
        # Take screenshot
        await page.screenshot(path="linkedin_jobs_authenticated.png")
        print("Screenshot saved to linkedin_jobs_authenticated.png")
        
        # Look for "Job alerts" or "My jobs" or job collections
        links = await page.evaluate("""() => {
            return Array.from(document.querySelectorAll('a')).map(a => ({
                text: a.innerText.trim(),
                href: a.href
            })).filter(x => x.text.length > 0 && (
                x.text.toLowerCase().includes('alert') || 
                x.text.toLowerCase().includes('job') || 
                x.href.includes('/jobs/')
            ));
        }""")
        print(f"Found {len(links)} relevant job navigation links:")
        for l in links[:15]:
            print(f"  [{l['text']}] -> {l['href']}")

if __name__ == "__main__":
    asyncio.run(inspect_jobs_page())
