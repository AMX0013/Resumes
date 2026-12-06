import urllib.request

url = 'https://usource.ripplehire.com/candidate/candresource/candidate/apps/candidates/controller/candidatejobdesc_controller.js'
content = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8', errors='ignore')

print("Length:", len(content))
print(content[:2000])
