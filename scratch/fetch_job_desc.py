import urllib.request
import re
import json

# Let's fetch job 84120
url = 'https://www.workatastartup.com/jobs/84120'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as resp:
        content = resp.read().decode('utf-8')
        print('Fetched job 84120! Size:', len(content))
        # look for job description
        text = re.sub('<[^<]+?>', ' ', content)
        text = re.sub(r'\s+', ' ', text)
        idx = text.find('About the role')
        if idx != -1:
            print(text[idx:idx+3000])
        else:
            print(text[:2000])
except Exception as e:
    print('Error:', e)
