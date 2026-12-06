import urllib.request
import sys

sys.stdout.reconfigure(encoding='utf-8')
url = "https://usource.ripplehire.com/candidate/candresource/candidate/entities/job.js"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
js = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')
print('entities/job.js length:', len(js))
print(js[:3000])
