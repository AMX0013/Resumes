import json

with open("scripts/scratch/captured_jobsearch_apis.json", "r", encoding="utf-8") as f:
    apis = json.load(f)

for a in apis:
    print("URL:", a['url'])
    if 'token' in a['data']:
        print("Token found:", a['data']['token'][:50], "...")
