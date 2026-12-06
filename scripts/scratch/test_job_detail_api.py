import urllib.request
import json

url = "https://usource.ripplehire.com/candidate/candidatejobdetail?token=On5gMJEiB1xO1ERjDbtd&jobSeq=65032&source=CAREERSITE&lang=en"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        print("Status:", resp.status)
        data = json.loads(resp.read().decode('utf-8'))
        print("Keys returned:", data.keys())
        print(json.dumps(data, indent=2)[:1500])
except Exception as e:
    print("Error:", e)
