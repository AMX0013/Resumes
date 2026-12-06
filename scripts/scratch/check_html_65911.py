import sys
from playwright.sync_api import sync_playwright
import re

sys.stdout.reconfigure(encoding='utf-8')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    url = "https://www.ust.com/en/jobsearch#jobid=65911"
    print("Navigating to:", url)
    page.goto(url, wait_until="networkidle", timeout=25000)
    page.wait_for_timeout(3000)
    
    # Check elements on page
    html = page.content()
    print("HTML length:", len(html))
    
    # Where does 65911 appear in the HTML?
    matches = [m.start() for m in re.finditer('65911', html)]
    print(f"Occurrences of '65911': {len(matches)}")
    for idx in matches:
        print("--- Context around 65911 ---")
        print(html[max(0, idx-200):min(len(html), idx+300)])
        
    browser.close()
