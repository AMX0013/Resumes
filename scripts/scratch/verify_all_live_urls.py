import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')

test_jobs = [
    ("65032", "AI Agent & MCP Integration Engineer"),
    ("66667", "Forward Deployed Engineer"),
    ("64366", "Agentic AI / Multi-Agent Systems Engineer"),
    ("65911", "AI Developer"),
    ("66015", "Generative AI Engineer"),
    ("61907", "Java Backend Engineer"),
    ("62364", "Data Engineer"),
    ("63599", "AI/ML Engineer")
]

results = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    
    for job_id, expected_title in test_jobs:
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        page = context.new_page()
        url = f"https://www.ust.com/en/jobsearch#jobid={job_id}"
        
        try:
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(4000)
            
            # Extract the actual rendered job title
            rendered_info = page.evaluate('''() => {
                // Find title elements
                const titleEl = document.querySelector('.detailedpage_title__2aY6q, h1, [class*="job-title"], [class*="detailedpage_title"]');
                const titleText = titleEl ? titleEl.innerText.trim() : '';
                const bodyText = document.body ? document.body.innerText : '';
                return {
                    titleText: titleText,
                    hasApply: bodyText.includes('Apply now'),
                    hasOverview: bodyText.includes('OVERVIEW'),
                    bodyPreview: bodyText.slice(0, 500)
                };
            }''')
            
            # Check if expected title or jobid is in the rendered page
            content = page.content()
            success = job_id in content and ('OVERVIEW' in content or 'Apply now' in content)
            
            # Find the actual title line
            lines = [l.strip() for l in page.inner_text("body").splitlines() if l.strip()]
            found_title = "Unknown"
            for idx, line in enumerate(lines):
                if line == 'SHARE:' and idx + 1 < len(lines):
                    found_title = lines[idx + 1]
                    break
                if any(w.lower() in line.lower() for w in expected_title.split()[:2]) and len(line) < 80:
                    found_title = line
                    break
                    
            print(f"[{'PASS' if success else 'FAIL'}] Req #{job_id}: {found_title} -> {url}")
            results.append({
                "job_id": job_id,
                "expected": expected_title,
                "rendered": found_title,
                "url": url,
                "pass": success
            })
            
        except Exception as e:
            print(f"[ERROR] Req #{job_id}: {e}")
            results.append({
                "job_id": job_id,
                "expected": expected_title,
                "rendered": "ERROR",
                "url": url,
                "pass": False
            })
        finally:
            context.close()
            
    browser.close()

print("\n\n" + "="*50)
print("FINAL LIVE VERIFICATION TABLE")
print("="*50)
for r in results:
    icon = "✅" if r["pass"] else "❌"
    print(f"{icon} {r['job_id']}: {r['rendered']} | URL: {r['url']}")
