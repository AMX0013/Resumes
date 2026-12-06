import urllib.request
import re

url = 'https://usource.ripplehire.com/candidate/candresource/candidate/entities/job.js'
content = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8', errors='ignore')

print("Length:", len(content))
for m in re.finditer(r'url\s*:\s*["\']([^"\']+)["\']', content):
    print("API URL:", m.group(1))

idx = content.find("entityByTokenJobSeq")
if idx != -1:
    print(content[idx:idx+1000])
