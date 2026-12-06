import html
import urllib.request

url = 'https://www.workatastartup.com/jobs/91400'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    content = resp.read().decode('utf-8')

un = html.unescape(content)
pos = un.find('"descriptionHtml"')
if pos != -1:
    print(un[pos:pos+3000])
