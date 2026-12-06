import sys
from playwright.sync_api import sync_playwright
import re

sys.stdout.reconfigure(encoding='utf-8')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    url = "https://www.ust.com/en/jobsearch#jobid=65032"
    print("Navigating to:", url)
    page.goto(url, wait_until="networkidle", timeout=25000)
    page.wait_for_timeout(4000)
    
    html = page.content()
    print("HTML length:", len(html))
    
    # Where does 65032 appear?
    matches = [m.start() for m in re.finditer('65032', html)]
    print(f"Occurrences of '65032': {len(matches)}")
    for idx in matches:
        print("--- Context around 65032 ---")
        print(html[max(0, idx-100):min(len(html), idx+200)])
        
    # Also check what title or h1/h2 is rendered
    headings = page.evaluate('''() => {
        return Array.from(document.querySelectorAll('h1, h2, h3, h4, .detailedpage_title, [class*="job-title"], [class*="detailedpage"]')).map(e => e.innerText.trim()).filter(t => t.length > 0).slice(0, 15);
    }''')
    print("Rendered headings / titles:")
    for h in headings:
        print("  *", h.replace('\n', ' -- '))
        
    browser.close()
