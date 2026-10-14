import asyncio
from playwright.async_api import async_playwright

import subprocess
import urllib.request
import time

def ensure_brave_cdp():
    try:
        req = urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)
        if req.getcode() == 200:
            print("[CDP] Brave port 9222 is active.")
            return
    except Exception:
        pass

    print("[Brave] Starting Brave with remote debugging on port 9222...")
    subprocess.run(["powershell", "-Command", "Stop-Process -Name brave -Force -ErrorAction SilentlyContinue"], check=False)
    time.sleep(2)
    ps_cmd = 'Start-Process "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe" -ArgumentList @("--remote-debugging-port=9222", "--restore-last-session")'
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    for _ in range(25):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen("http://127.0.0.1:9222/json/version", timeout=1)
            if req.getcode() == 200:
                print("[CDP] Connection established successfully!")
                return
        except Exception:
            pass
    raise RuntimeError("Failed to attach to Brave on port 9222.")

async def inspect():
    ensure_brave_cdp()
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp("http://127.0.0.1:9222")
        context = browser.contexts[0]
        page = await context.new_page()

        # 1. Test Easy Apply search query
        search_url = "https://www.linkedin.com/jobs/search/?keywords=Backend%20Engineer&f_TPR=r86400&f_AL=true&geoId=103644278"
        print(f"Navigating to {search_url}...")
        await page.goto(search_url, wait_until="domcontentloaded", timeout=40000)
        await page.wait_for_timeout(4000)

        # Inspect cards
        card_data = await page.evaluate(r'''() => {
            const cards = Array.from(document.querySelectorAll('.job-card-container, .jobs-search-results__list-item, li[data-occludable-job-id], [data-view-name="job-card"]'));
            return cards.map(c => {
                const link = c.querySelector('a[href*="/jobs/view/"], a.job-card-container__link, a.job-card-list__title');
                const title = link ? link.innerText.trim() : '';
                const href = link ? link.getAttribute('href') : '';
                return { title, href, text: c.innerText.slice(0, 100) };
            }).filter(x => x.title);
        }''')
        print(f"Found {len(card_data)} Easy Apply jobs:")
        for c in card_data[:5]:
            print(f" - {c['title']} -> {c['href'][:80]}")

        # 2. Test opening the first job
        # Test an external apply job
        search_ext_url = "https://www.linkedin.com/jobs/search/?keywords=Backend%20Engineer&f_TPR=r86400&geoId=103644278"
        print(f"\nNavigating to external search: {search_ext_url}...")
        await page.goto(search_ext_url, wait_until="domcontentloaded", timeout=40000)
        await page.wait_for_timeout(4000)

        ext_cards = await page.evaluate(r'''() => {
            const cards = Array.from(document.querySelectorAll('.job-card-container, .jobs-search-results__list-item, li[data-occludable-job-id], [data-view-name="job-card"]'));
            return cards.map(c => {
                const link = c.querySelector('a[href*="/jobs/view/"], a.job-card-container__link, a.job-card-list__title');
                const title = link ? link.innerText.trim() : '';
                const href = link ? link.getAttribute('href') : '';
                const isEasy = c.innerText.includes('Easy Apply');
                return { title, href, isEasy };
            }).filter(x => x.title && !x.isEasy);
        }''')
        print(f"Found {len(ext_cards)} External Apply jobs")
        if ext_cards:
            ext_url = ext_cards[0]["href"]
            if not ext_url.startswith("http"):
                ext_url = "https://www.linkedin.com" + ext_url
            print(f"Opening external job: {ext_url}")
            await page.goto(ext_url, wait_until="domcontentloaded", timeout=40000)
            await page.wait_for_timeout(4000)

            ext_buttons = await page.evaluate(r'''() => {
                const btns = Array.from(document.querySelectorAll('button, a'));
                return btns.map(b => ({
                    tag: b.tagName,
                    class: b.className,
                    text: b.innerText.trim(),
                    aria: b.getAttribute('aria-label'),
                    href: b.getAttribute('href')
                })).filter(b => b.text.toLowerCase().includes('apply') || (b.aria && b.aria.toLowerCase().includes('apply')));
            }''')
            print("\nApply buttons on External Job view page:")
            for b in ext_buttons:
                print(f" - {b}")

        await page.close()

if __name__ == "__main__":
    asyncio.run(inspect())

