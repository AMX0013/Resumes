import urllib.request
import re

url = 'https://usource.ripplehire.com/candidate/candresource/candidate/candidates_app.js'
content = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8', errors='ignore')

print("Length of candidates_app.js:", len(content))
print("Content snippet:")
print(content[:2500])
