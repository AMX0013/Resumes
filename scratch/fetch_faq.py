import urllib.request
import re

url = 'https://www.promptingcompany.com'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
with urllib.request.urlopen(req) as resp:
    content = resp.read().decode('utf-8')

# Search for FAQ or how it works or technical details
text = re.sub('<[^<]+?>', ' ', content)
text = re.sub(r'\s+', ' ', text)

# Find FAQ section
faq_idx = text.find('Frequently asked questions')
if faq_idx != -1:
    print('--- FAQ SECTION ---')
    print(text[faq_idx:faq_idx+4000])

# Find platform or how it works
plat_idx = text.find('Platform')
if plat_idx != -1:
    print('--- PLATFORM SECTION ---')
    print(text[plat_idx:plat_idx+3000])
