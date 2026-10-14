import asyncio
from playwright.async_api import async_playwright

import urllib.request

def ensure_brave_running():
    try:
        req = urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)
        if req.getcode() == 200:
            return True
    except Exception:
        pass
    import subprocess
    import time
    subprocess.run(["powershell", "-Command", 'Start-Process "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe" -ArgumentList @("--remote-debugging-port=9222", "--restore-last-session")'], check=True)
    for _ in range(20):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)
            if req.getcode() == 200:
                return True
        except Exception:
            pass

async def main():
    ensure_brave_running()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = await context.new_page()
        
        await page.goto("https://job-boards.greenhouse.io/scaleai/jobs/4665557005")
        
        html = await page.evaluate('''() => {
            const els = Array.from(document.querySelectorAll('[role="checkbox"], [role="radio"], input[type="radio"], input[type="checkbox"]'));
            return els.map(e => e.outerHTML).join('\\n');
        }''')
        print(html)
        await page.close()

if __name__ == "__main__":
    asyncio.run(main())
