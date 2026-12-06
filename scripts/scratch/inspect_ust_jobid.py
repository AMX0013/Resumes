import urllib.request
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
req = urllib.request.Request('https://www.ust.com/en/jobsearch', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req).read().decode('utf-8', errors='ignore')

scripts = re.findall(r'<script[^>]+src=["\']([^"\']+)["\']', html)
for s in scripts:
    if 'etc.clientlibs' in s:
        print('Clientlib:', s)
