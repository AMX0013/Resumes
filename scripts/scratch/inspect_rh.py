import urllib.request
import re

url = 'https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        print(f"Status: {resp.status}")
        print("HTML snippet (first 1000 chars):")
        print(html[:1000])
        
        # Look for script tags
        scripts = re.findall(r'<script[^>]*src=["\']([^"\']+)["\']', html)
        print("Scripts:", scripts)
        
        # Look for api endpoints or config
        inlines = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
        for s in inlines:
            if 'token' in s.lower() or 'api' in s.lower() or 'url' in s.lower():
                print("Inline script:", s[:500])

except Exception as e:
    print("Error:", e)
