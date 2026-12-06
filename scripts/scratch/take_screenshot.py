from playwright.sync_api import sync_playwright
import os

html_path = os.path.abspath('Resumes/4/ust-ai-engineer/test_1page_dense.html')
screenshot_path = os.path.abspath('Resumes/4/ust-ai-engineer/resume_1page_screenshot.png')

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    # Set viewport to standard US Letter proportions at 96 DPI: 8.5 x 11 inches = 816 x 1056 px
    page = browser.new_page(viewport={'width': 816, 'height': 1056})
    page.goto('file:///' + html_path.replace('\\', '/'), wait_until='networkidle')
    page.wait_for_timeout(1000)
    
    # Check total scrollHeight vs clientHeight
    metrics = page.evaluate('''() => {
        return {
            scrollHeight: document.documentElement.scrollHeight,
            clientHeight: document.documentElement.clientHeight,
            bodyHeight: document.body.scrollHeight,
            windowHeight: window.innerHeight
        };
    }''')
    print("Page metrics:", metrics)
    
    page.screenshot(path=screenshot_path, full_page=False)
    print(f"Saved screenshot to {screenshot_path}")
    browser.close()
