import urllib.request
import json
import html
import re

target_ids = [8279145, 8264542, 8263726]

url = "https://boards-api.greenhouse.io/v1/boards/doordashusa/jobs?content=true"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))

for j in data.get('jobs', []):
    if j.get('id') in target_ids:
        raw_html = html.unescape(j.get('content', ''))
        text = re.sub(r'<[^>]+>', '\n', raw_html)
        text = re.sub(r'\n\s*\n', '\n\n', text)
        print("*"*80)
        print(f"TITLE: {j.get('title')} | ID: {j.get('id')}")
        print("*"*80)
        print(text)
        print("\n\n")
