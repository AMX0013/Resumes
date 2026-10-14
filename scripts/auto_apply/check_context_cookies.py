import asyncio
import subprocess
from playwright.async_api import async_playwright

async def main():
    junction = r"C:\Users\Amudh\ChromeUserDataJunction"
    cmd = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "--remote-debugging-port=9222",
        f"--user-data-dir={junction}",
        "--profile-directory=Default",
        "--restore-last-session=false"
    ]
    proc = subprocess.Popen(cmd)
    await asyncio.sleep(3)

    p = await async_playwright().start()
    try:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        cookies = await context.cookies(["https://www.linkedin.com"])
        print(f"Total LinkedIn cookies loaded into context: {len(cookies)}")
        for c in cookies:
            print(" ", c["name"], c["domain"])
    finally:
        await p.stop()
        proc.terminate()

if __name__ == "__main__":
    asyncio.run(main())
