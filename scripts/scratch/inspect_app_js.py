import urllib.request
import re

url = 'https://usource.ripplehire.com/candidate/candresource/candidate/app.js'
content = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})).read().decode('utf-8', errors='ignore')

print("Length of app.js:", len(content))
# Search for sub-apps or routers
apps = re.findall(r'["\'](apps/[^"\']+)["\']', content)
print("Sub-apps defined in app.js:")
for a in set(apps):
    print(" ", a)

print("\nSnippet of app.js:")
print(content[:1500])
