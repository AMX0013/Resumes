import urllib.request, json, html, re

target_ids = [8138486, 8024644, 8191886, 8304878]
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
        print(f"TITLE: {j.get('title')} (ID: {j.get('id')})")
        print(f"URL: {j.get('absolute_url')}")
        print(f"LOC: {j.get('location', {}).get('name')}")
        print('-'*70)
        print(text[:2500])
        print('\n\n')
