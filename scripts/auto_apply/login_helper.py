"""
One-Time Login Helper for Autonomous Job Applier
Opens a visible browser with the persistent automation profile.
Log in to your accounts (Y Combinator / Work at a Startup, LinkedIn, Google, etc.).
Once you close the window, all cookies and sessions remain permanently saved.
"""

import os
import sys
import asyncio
from playwright.async_api import async_playwright

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROFILE_DIR = os.path.join(os.path.dirname(__file__), "chrome_profile")

async def open_login_window():
    os.makedirs(PROFILE_DIR, exist_ok=True)
    print("==================================================================")
    print(" 🌐 Persistent Automation Profile Login Helper")
    print(f" Profile Directory: {PROFILE_DIR}")
    print(" Opening browser window. Please log in to your accounts:")
    print("  - Y Combinator (https://account.ycombinator.com/)")
    print("  - Work at a Startup (https://www.workatastartup.com/)")
    print("  - LinkedIn (https://www.linkedin.com/)")
    print(" When done, simply close the browser window.")
    print("==================================================================")

    p = await async_playwright().start()
    context = await p.chromium.launch_persistent_context(
        user_data_dir=PROFILE_DIR,
        channel="chrome",
        headless=False,
        args=["--start-maximized", "--no-first-run", "--disable-blink-features=AutomationControlled"]
    )
    page = context.pages[0] if context.pages else await context.new_page()
    await page.goto("https://www.workatastartup.com/")

    # Keep alive until user closes all pages/context
    try:
        while context.pages:
            await asyncio.sleep(1)
    except Exception:
        pass
    finally:
        await context.close()
        await p.stop()
        print("\n[✓] Session cookies saved successfully! The auto-applier can now use these sessions.")

if __name__ == "__main__":
    asyncio.run(open_login_window())
