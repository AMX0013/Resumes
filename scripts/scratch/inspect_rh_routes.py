import urllib.request
import re

url = "https://usource.ripplehire.com/candidate/candresource/candidate/require_main.js"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        content = resp.read().decode('utf-8', errors='ignore')
        print(f"require_main.js length: {len(content)}")
        
        # Look for router or routes
        routes = re.findall(r'routes\s*:\s*\{([^}]+)\}', content)
        print("Routes found:")
        for r in routes:
            print("  ", r)

        # Look for words like 'job', 'detail', 'view', 'apply', 'description'
        matches = re.findall(r'["\']([a-zA-Z0-9_\-/:]*job[a-zA-Z0-9_\-/:]*)["\']', content)
        print("Job-related strings in require_main.js:")
        for m in list(set(matches))[:30]:
            print("  ", m)
        print("First 2000 chars of require_main.js:")
        print(content[:2000])

except Exception as e:
    print("Error:", e)
