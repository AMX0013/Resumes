import urllib.request
import re

url = 'https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')

for m in re.finditer(r'<script[^>]*>', html):
    tag = m.group(0)
    if 'data-main' in tag or 'require' in tag:
        print("Script tag:", tag)

# Also let's search for any candidateApi endpoints
matches = re.findall(r'/candidate/[a-zA-Z0-9_\-/]+', html)
print("Endpoints found in HTML:")
for endpoint in set(matches):
    print(" ", endpoint)
