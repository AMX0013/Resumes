import urllib.request
import urllib.parse
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://usource.ripplehire.com/candidate/candidatejobdetail?" + urllib.parse.urlencode({
    'token': 'On5gMJEiB1xO1ERjDbtd',
    'jobSeq': '65032',
    'source': 'CAREERSITE',
    'lang': 'en'
})

req = urllib.request.Request(url, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'X-Requested-With': 'XMLHttpRequest',
    'Referer': 'https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE'
})

try:
    resp = urllib.request.urlopen(req)
    print('Status:', resp.status)
    data = json.loads(resp.read().decode('utf-8'))
    print('Keys:', list(data.keys()))
    print('Job Title:', data.get('jobTitle'))
    print('Job Description snippet:', str(data.get('jobDescription'))[:300])
except Exception as e:
    print('Error:', e)
