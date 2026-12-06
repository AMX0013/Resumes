import urllib.request
import re

url = 'https://www.ust.com/en/jobsearch'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Status: {resp.status}")
        
        # Check iframes
        iframes = re.findall(r'<iframe[^>]+src=["\']([^"\']+)["\']', html, re.I)
        print("Iframes found:", iframes)
        
        # Check scripts or links
        links = re.findall(r'href=["\'](https?://[^"\']+)["\']', html, re.I)
        job_links = [l for l in set(links) if any(k in l.lower() for k in ['career', 'job', 'ripple', 'workday', 'icims', 'greenhouse', 'lever', 'smartrecruiters', 'phenom'])]
        print(f"Job links found ({len(job_links)}):")
        for jl in job_links:
            print("  ", jl)
            
        # Look for API endpoints or embedded links
        apis = re.findall(r'https?://[a-zA-Z0-9\.\-_/]+\b', html)
        apis_filtered = [a for a in set(apis) if any(k in a.lower() for k in ['ripple', 'job', 'career', 'ats', 'search'])]
        print("Filtered URLs in page:")
        for a in apis_filtered[:20]:
            print("  ", a)

except Exception as e:
    print("Error:", e)
