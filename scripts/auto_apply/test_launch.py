import asyncio
from playwright.async_api import async_playwright
import os

async def try_login():
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir=r"C:\Users\Amudh\ChromeUserDataJunction",
            headless=False,
            channel="chrome",
            args=[
                "--profile-directory=Default",
                "--no-first-run"
            ]
        )
        page = context.pages[0] if context.pages else await context.new_page()
        
        await page.goto("https://www.linkedin.com/login", wait_until="domcontentloaded")
        await page.wait_for_timeout(3000)
        
        url = page.url
        print("Page URL:", url)
        await page.screenshot(path="login_visible_test.png")
        
        # Check if already authenticated or if form exists
        user_input = page.locator("#username")
        pass_input = page.locator("#password")
        submit_btn = page.locator("button[type='submit']")
        
        if await user_input.is_visible() and await pass_input.is_visible():
            print("Login form is visible and ready.")
        else:
            print("Login form not visible, current state:", await page.title())

if __name__ == "__main__":
    asyncio.run(try_login())
