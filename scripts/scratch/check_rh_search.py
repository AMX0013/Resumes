import urllib.request
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

url = "https://usource.ripplehire.com/candidate/candidatejobsearch"
payload = json.dumps({
    "careerSiteUrlParams": json.dumps({"token": "On5gMJEiB1xO1ERjDbtd", "source": "CAREERSITE"}),
    "lang": "en"
}).encode('utf-8')

req = urllib.request.Request(url, data=payload, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
    'Content-Type': 'application/json; charset=utf-8',
    'Accept': 'application/json'
})

resp = urllib.request.urlopen(req)
data = json.loads(resp.read().decode('utf-8'))
for k, v in data.items():
    if k != 'jobVoList':
        print(f"{k}: {v}")
