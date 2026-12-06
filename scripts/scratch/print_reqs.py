import urllib.request, json, html, re

target_ids = [8264542, 8263726, 8283735]
url = 'https://boards-api.greenhouse.io/v1/boards/doordashusa/jobs?content=true'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))

for j in data.get('jobs', []):
    if j.get('id') in target_ids:
        raw_html = html.unescape(j.get('content', ''))
        text = re.sub(r'<[^>]+>', '\n', raw_html)
        text = re.sub(r'\n\s*\n', '\n\n', text)
        print('='*70)
        print(f"{j.get('title')} (ID: {j.get('id')})")
        match = re.search(r'(We[\'\’]re excited about you because.*?)(?:Compensation|About DoorDash)', text, re.DOTALL | re.IGNORECASE)
        if match:
            print(match.group(1).strip())
        else:
            print("NO MATCH, DUMPING LAST 1500 CHARS:")
            print(text[-1500:])
