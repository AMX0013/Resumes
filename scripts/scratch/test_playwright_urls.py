import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

test_jobs = [
    ("65911", "AI Developer"),
    ("65032", "AI Agent & MCP Integration Engineer"),
    ("66667", "Forward Deployed Engineer"),
    ("64366", "Agentic AI / Multi-Agent Systems Engineer"),
    ("66015", "Generative AI Engineer"),
    ("61907", "Java Backend Engineer"),
    ("62364", "Data Engineer"),
    ("63599", "AI/ML Engineer")
]

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    page = context.new_page()

    results = []

    for job_id, title in test_jobs:
        url = f"https://www.ust.com/en/jobsearch#jobid={job_id}"
        print(f"\n--- Testing {job_id} ({title}) ---")
        try:
            page.goto(url, wait_until="networkidle", timeout=25000)
            page.wait_for_timeout(3000) # give JS time to process hash
            
            # Check what's on the page
            page_title = page.title()
            
            # Look for job title or modal or description elements
            content = page.content()
            
            # Let's check for title or req id in the DOM
            found_title = title.lower() in content.lower()
            found_jobid = job_id in content
            
            # Try to find specific selectors if any modal or container appeared
            modal_text = ""
            for sel in [".coveo-result-cell", ".job-detail", ".modal", ".job-description", "h1", "h2"]:
                elements = page.query_selector_all(sel)
                for el in elements:
                    t = el.inner_text().strip()
                    if len(t) > 20 and (job_id in t or any(w in t.lower() for w in title.lower().split()[:2])):
                        modal_text = t[:200]
                        break
                if modal_text:
                    break
                    
            print(f"URL: {url}")
            print(f"Page Title: {page_title}")
            print(f"Found title in DOM: {found_title}")
            print(f"Found jobid in DOM: {found_jobid}")
            if modal_text:
                print(f"Rendered Text Snippet: {modal_text.replace('\n', ' ')}")
            
            results.append({
                "job_id": job_id,
                "title": title,
                "url": url,
                "success": found_title or found_jobid
            })
        except Exception as e:
            print(f"Error testing {job_id}: {e}")
            results.append({
                "job_id": job_id,
                "title": title,
                "url": url,
                "success": False,
                "error": str(e)
            })

    browser.close()

print("\n\n================ SUMMARY ================")
for r in results:
    status = "✅ WORKS" if r.get('success') else "❌ FAILED"
    print(f"{status}: {r['title']} (#{r['job_id']}) -> {r['url']}")
