import json

with open("scripts/scratch/captured_jobsearch_apis.json", "r", encoding="utf-8") as f:
    apis = json.load(f)

for a in apis:
    if "coveo.com/rest/search/v2" in a['url']:
        data = a['data']
        print("Total count:", data.get('totalCount'))
        results = data.get('results', [])
        print(f"Results returned in first batch: {len(results)}")
        if results:
            first = results[0]
            print("First job title:", first.get('title'))
            print("First job URI:", first.get('uri'))
            print("First job clickUri:", first.get('clickUri'))
            print("Fields available in first job:")
            raw = first.get('raw', {})
            for k, v in raw.items():
                print(f"  {k}: {v}")
