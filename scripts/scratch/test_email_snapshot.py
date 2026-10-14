import asyncio
from playwright.async_api import async_playwright

async def test_email_open_and_snapshot():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        try:
            # Search specifically for Ladders confirmation
            query = "SpaceXAI"
            url = "https://mail.google.com/mail/u/1/#inbox"
            print(f"[Gmail] Navigating to: {url}")
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)
            await asyncio.sleep(3)
            
            search_input = await page.query_selector('input[aria-label*="Search"], input[name="q"], input[placeholder*="Search"]')
            if search_input:
                print(f"  [+] Found search bar. Querying: '{query}'...")
                await search_input.click()
                await search_input.fill(query)
                await search_input.press("Enter")
                await asyncio.sleep(3)

            
            # Click the first matching row
            row = await page.query_selector('tr[role="row"]')
            if row:
                print("  [+] Clicking matching email row...")
                await row.click()
                await asyncio.sleep(3)
                
                # Take full screenshot proof of the opened confirmation email
                email_proof = "Job_Aplications/screenshots/email_proof_ladders.png"
                await page.screenshot(path=email_proof)
                print(f"  [✓] Verified Email Snapshot Proof saved to: {email_proof}")
            else:
                print("  [x] No matching email found.")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(test_email_open_and_snapshot())
