import urllib.request
import re

url = 'https://www.ust.com/en/jobsearch'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')

# Search for any fetch / token endpoints
for m in re.finditer(r'(https?://[^"\'\s>]+)', html):
    u = m.group(1)
    if any(k in u.lower() for k in ['coveo', 'token', 'search', 'api', 'jobs']):
        print(u)
