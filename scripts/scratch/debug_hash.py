import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    for jid in ["65911", "65032"]:
        url = f"https://www.ust.com/en/jobsearch#jobid={jid}"
        print(f"\n================ Navigating to {url} ================")
        page.goto(url, wait_until="networkidle", timeout=25000)
        page.wait_for_timeout(4000)
        
        # Check URL after load (did it redirect?)
        print("Final URL:", page.url)
        
        # Check visible text
        body_text = page.inner_text("body")
        lines = [l.strip() for l in body_text.splitlines() if l.strip()]
        print(f"Total visible lines: {len(lines)}")
        
        # Print lines that mention job, AI, or developer or engineer
        matches = [l for l in lines if any(k in l.lower() for k in ["developer", "engineer", "agent", "mcp", "65911", "65032", "req", "apply", "description"])]
        print("Matching visible lines (first 10):")
        for m in matches[:10]:
            print("  *", m)
            
        page.screenshot(path=f"scripts/scratch/screenshot_{jid}.png")
        print(f"Saved screenshot_{jid}.png")

    browser.close()
