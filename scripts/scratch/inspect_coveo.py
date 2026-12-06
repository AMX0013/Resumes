import urllib.request
import re

url = 'https://www.ust.com/en/jobsearch'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode('utf-8', errors='ignore')
        
        # Look for script blocks containing coveo or ripplehire
        scripts = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL | re.I)
        for s in scripts:
            if 'coveo' in s.lower() or 'ripplehire' in s.lower() or 'endpoint' in s.lower() or 'token' in s.lower():
                print("--- SCRIPT BLOCK ---")
                print(s[:1000])
                print("\n")

        # Search for usource.ripplehire.com occurrences
        for m in re.finditer(r'usource\.ripplehire\.com[^\s"\'<>]+', html):
            print("Ripplehire match:", m.group(0))

except Exception as e:
    print("Error:", e)
