import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    # Navigate to clean jobsearch
    page.goto("https://www.ust.com/en/jobsearch", wait_until="networkidle", timeout=25000)
    page.wait_for_timeout(3000)
    
    # Check if Coveo is initialized on window
    coveo_info = page.evaluate('''() => {
        return {
            hasCoveo: typeof Coveo !== 'undefined',
            coveoRoot: !!document.querySelector('.CoveoSearchInterface'),
            hash: window.location.hash,
            inputs: Array.from(document.querySelectorAll('input')).map(i => ({id: i.id, class: i.className, placeholder: i.placeholder, value: i.value})),
            links: Array.from(document.querySelectorAll('a')).filter(a => a.href && a.href.includes('job')).slice(0, 10).map(a => ({text: a.innerText.trim(), href: a.href}))
        };
    }''')
    print("Coveo Info:", coveo_info)

    # Let's see what happens if we type "65032" into the search box!
    search_input = page.query_selector("input[type='text']") or page.query_selector(".magic-box-input input") or page.query_selector("input")
    if search_input:
        print("Found search input!")
        search_input.fill("65032")
        page.keyboard.press("Enter")
        page.wait_for_timeout(4000)
        print("Hash after search 65032:", page.evaluate("() => window.location.hash"))
        print("URL after search 65032:", page.url)
        
        # Check results
        results = page.evaluate('''() => {
            return Array.from(document.querySelectorAll('.CoveoResult, .coveo-result-cell, [class*="job-card"], [class*="result"]')).map(e => e.innerText.trim()).filter(t => t.length > 0).slice(0, 5);
        }''')
        print("Search results for 65032:")
        for r in results:
            print("---")
            print(r[:300].replace('\n', ' '))
            
    browser.close()
