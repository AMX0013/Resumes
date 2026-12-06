import urllib.request
import re
import html

url = 'https://www.promptingcompany.com'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req) as resp:
        content = resp.read().decode('utf-8')
        print('Fetched promptingcompany.com! Length:', len(content))
        text = re.sub('<[^<]+?>', ' ', content)
        text = re.sub(r'\s+', ' ', text)
        print(text[:3000])
except Exception as e:
    print('Error:', e)
