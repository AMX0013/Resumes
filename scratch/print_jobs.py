import html
import json
import urllib.request

url = 'https://www.workatastartup.com/companies/the-prompting-company'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
with urllib.request.urlopen(req) as resp:
    raw = resp.read().decode('utf-8')

un = html.unescape(raw)
pos = un.find('"the-prompting-company"')
# find jobs list
jobs_pos = un.find('"jobs":[', pos)
print('Jobs pos:', jobs_pos)
if jobs_pos != -1:
    print(un[jobs_pos:jobs_pos+6000])
