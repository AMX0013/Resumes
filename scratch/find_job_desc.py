import html
import urllib.request
import re

url = 'https://www.workatastartup.com/jobs/84120'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    content = resp.read().decode('utf-8')

un = html.unescape(content)
pos = un.find('"descriptionHtml"')
if pos != -1:
    print(un[pos:pos+3000])
else:
    pos2 = un.find('About the role')
    print('pos2:', pos2)
    if pos2 != -1:
        print(un[pos2:pos2+2000])
