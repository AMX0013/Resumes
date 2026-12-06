import urllib.request
import re
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')
url = "https://jobright.ai/jobs/info/6aa9ff693387a3d9b67d86da"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
h = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h)
if m:
    d = json.loads(m.group(1))
    pp = d.get('props', {}).get('pageProps', {})
    print('pageProps keys:', pp.keys())
    job = pp.get('jobInfo') or pp.get('job') or pp
    print('job summary:', str(job)[:500])
else:
    print('No NEXT_DATA')
