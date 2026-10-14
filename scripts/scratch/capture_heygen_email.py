import asyncio
from playwright.async_api import async_playwright

async def capture_heygen_email():
    async with async_playwright() as p:
        b = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        ctx = b.contexts[0]
        page = await ctx.new_page()
        try:
            url = "https://mail.google.com/mail/u/1/#label/Applications"
            print(f"[Gmail] Navigating to: {url}")
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)
            await asyncio.sleep(4)
            
            # Find the row with 'HeyGen'
            heygen_row = await page.query_selector('tr:has-text("HeyGen"), tr:has-text("heygen")')
            if heygen_row:
                print("  [+] Found HeyGen confirmation email row! Opening...")
                await heygen_row.click()
                await asyncio.sleep(3)
                
                proof_path = "Job_Aplications/screenshots/email_proof_heygen_thank_you.png"
                await page.screenshot(path=proof_path, full_page=True)
                print(f"  [✓] Successfully captured full confirmation email proof: {proof_path}")
            else:
                print("  [x] HeyGen row not found directly.")
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(capture_heygen_email())
