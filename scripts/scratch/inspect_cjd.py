import urllib.request
import re

url = 'https://usource.ripplehire.com/candidate/candresource/candidate/entities/job.js'
content = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8', errors='ignore')

idx = content.find("candidatejobdetail")
while idx != -1:
    print("--- Found candidatejobdetail at", idx, "---")
    print(content[max(0, idx-200):idx+500])
    idx = content.find("candidatejobdetail", idx+1)
