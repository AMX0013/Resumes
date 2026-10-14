import asyncio
from playwright.async_api import async_playwright

async def test_applications_folder():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        try:
            url = "https://mail.google.com/mail/u/1/#inbox"
            print(f"[Gmail] Navigating to: {url}")
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)
            await asyncio.sleep(4)
            
            # Find and click the 'Applications' sidebar link
            app_link = await page.query_selector('a[aria-label*="Applications"], a:has-text("Applications")')
            if app_link:
                print(f"  [+] Found Applications sidebar element: {await app_link.get_attribute('href')}")
                await app_link.click()
                await asyncio.sleep(3)
                print(f"  [+] Current URL after click: {page.url}")
                
                rows = await page.query_selector_all('tr[role="row"]')
                print(f"[Gmail] Total email rows found under Applications: {len(rows)}")
                for i, r in enumerate(rows[:10]):
                    txt = (await r.inner_text()).replace('\n', ' | ')
                    print(f"  #{i+1}: {txt[:130]}")
                await page.screenshot(path="Job_Aplications/screenshots/gmail_applications_label_proof.png")

            print("[Gmail] Saved proof to Job_Aplications/screenshots/gmail_applications_label_proof.png")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(test_applications_folder())
