import urllib.request
import re

url = 'https://usource.ripplehire.com/candidate/candresource/candidate/candidates_app.js'
content = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8', errors='ignore')

idx = content.find("getJobDescription:")
if idx != -1:
    print(content[idx:idx+2000])
else:
    print("getJobDescription not found directly, searching...")
    matches = [m.start() for m in re.finditer(r'getJobDescription', content)]
    for m in matches:
        print("--- Match ---")
        print(content[m:m+500])
