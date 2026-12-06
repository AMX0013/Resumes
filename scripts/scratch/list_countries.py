import json

with open("scripts/scratch/captured_jobsearch_apis.json", "r", encoding="utf-8") as f:
    apis = json.load(f)

coveo_data = apis[2]['data']
for facet in coveo_data.get('facets', []):
    if facet.get('field') == 'country':
        for v in facet.get('values', []):
            print(f"{v['value']}: {v['numberOfResults']} jobs")
