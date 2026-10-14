import asyncio
from playwright.async_api import async_playwright

async def inspect_recent_emails():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        try:
            url = "https://mail.google.com/mail/u/1/#inbox"
            print(f"[Gmail] Navigating to: {url}")
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)
            await asyncio.sleep(4)

            
            # Find email row subjects and senders
            rows = await page.query_selector_all('tr[role="row"]')
            print(f"[Gmail] Found {len(rows)} recent email rows in /u/1/.")
            
            for i, r in enumerate(rows[:20]):
                text = (await r.inner_text()).replace('\n', ' | ')
                print(f"  #{i+1}: {text[:120]}")
                
            # Screenshot of the search results
            proof_path = "Job_Aplications/screenshots/gmail_recent_applications_proof.png"
            await page.screenshot(path=proof_path)
            print(f"[Gmail] Screenshot proof saved to {proof_path}")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(inspect_recent_emails())
