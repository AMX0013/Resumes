import urllib.request
import json

url = "https://usource.ripplehire.com/candidate/candidatejobsearch?token=On5gMJEiB1xO1ERjDbtd&source=CAREERSITE&lang=en"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        print("Status:", resp.status)
        raw_text = resp.read().decode('utf-8')
        print("Raw text (first 500 chars):", raw_text[:500])
except Exception as e:
    print("Error:", e)
