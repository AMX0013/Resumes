import urllib.request
import re

for path in ['/enterprise', '/documentation', '/resources', '/platform']:
    url = f'https://www.promptingcompany.com{path}'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            content = resp.read().decode('utf-8')
            text = re.sub('<[^<]+?>', ' ', content)
            text = re.sub(r'\s+', ' ', text)
            print(f'=== {path} ===')
            print(text[:1500])
    except Exception as e:
        print(f'Error fetching {path}:', e)
