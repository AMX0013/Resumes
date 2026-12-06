import urllib.request

url = 'https://usource.ripplehire.com/candidate/candresource/candidate/entities/job.js'
content = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8', errors='ignore')

idx = content.find("getJobEntityById")
if idx != -1:
    print(content[idx:idx+1000])
