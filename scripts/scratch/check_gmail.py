import asyncio
from playwright.async_api import async_playwright

async def check_gmail_auth():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        try:
            print("[Gmail] Navigating to mail.google.com...")
            await page.goto("https://mail.google.com/mail/u/0/#inbox", wait_until="domcontentloaded", timeout=15000)
            await asyncio.sleep(4)
            title = await page.title()
            url = page.url
            print(f"[Gmail] Page Title: {title} | Current URL: {url}")
            
            # Check if inbox table is present or if sign-in is required
            inbox_rows = await page.query_selector_all('tr[role="row"]')
            print(f"[Gmail] Inbox rows visible: {len(inbox_rows)}")
            
            # Screenshot proof of inbox state
            await page.screenshot(path="Job_Aplications/screenshots/gmail_inbox_check.png")
            print("[Gmail] Snapshot saved to Job_Aplications/screenshots/gmail_inbox_check.png")
            
            if "signin" in url.lower() or "accounts.google.com" in url.lower():
                print("[Gmail] Status: Requires Sign-In")
            else:
                print("[Gmail] Status: Authenticated & Online")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(check_gmail_auth())
