import urllib.request
import re
import json
import html

url = 'https://www.workatastartup.com/companies/the-prompting-company'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
with urllib.request.urlopen(req) as resp:
    raw_html = resp.read().decode('utf-8')

# The data is inside a JSON string or attribute
# Notice: &quot;slug&quot;:&quot;the-prompting-company&quot;
# Let's unescape html entities first
unescaped = html.unescape(raw_html)

# find the JSON containing company
pattern = r'\{[^{}]*"slug":"the-prompting-company"[^{}]*\}'
# Or look for window or data-props
m = re.search(r'data-react-props="({.*?})"', raw_html)
if not m:
    m = re.search(r'data-props="({.*?})"', raw_html)

if m:
    data = json.loads(html.unescape(m.group(1)))
    print('Found react props!')
    print(json.dumps(data, indent=2)[:4000])
else:
    # search for JSON structure around the-prompting-company
    start = unescaped.find('"slug":"the-prompting-company"')
    if start != -1:
        # find matching braces backwards
        b_start = unescaped.rfind('{"id":', 0, start)
        print('start:', b_start)
        # print snippet
        print(unescaped[b_start:b_start+6000])
