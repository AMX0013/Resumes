import urllib.request
import urllib.parse
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

tokens = [
    ('AMERICAS_from_ust_search', 'On5gMJEiB1xO1ERjDbtd'),
    ('from_google_search', '8iQ71pajFt5QM3GgbhIq'),
]

for name, tok in tokens:
    url = f"https://usource.ripplehire.com/candidate/getcompanylang?token={tok}&source=CAREERSITE"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        resp = urllib.request.urlopen(req)
        d = json.loads(resp.read().decode('utf-8'))
        print(f"Token {name}:", d.get('companyName'), d.get('companyDisplayName'), d.get('config', {}).get('candidateJobDetailNew'))
    except Exception as e:
        print(f"Error {name}:", e)
