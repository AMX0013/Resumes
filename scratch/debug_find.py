import html
import json

with open('scratch/fetch_prompting.py', 'r') as f:
    pass

import urllib.request
url = 'https://www.workatastartup.com/companies/the-prompting-company'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
with urllib.request.urlopen(req) as resp:
    raw = resp.read().decode('utf-8')

un = html.unescape(raw)
pos = un.find('"the-prompting-company"')
print('Pos:', pos)
if pos != -1:
    print(un[pos-100:pos+2500])
