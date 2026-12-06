import json

with open("scripts/scratch/captured_jobsearch_apis.json", "r", encoding="utf-8") as f:
    apis = json.load(f)

coveo_data = apis[2]['data']
print("Keys in coveo_data:", coveo_data.keys())
print("totalCount:", coveo_data.get('totalCount'))
print("facets:", len(coveo_data.get('facets', [])))
for facet in coveo_data.get('facets', []):
    field = facet.get('field')
    values = [f"{v['value']} ({v['numberOfResults']})" for v in facet.get('values', [])[:10]]
    print(f"  Facet {field}: {', '.join(values)}")

print("\nFirst result raw fields:")
if coveo_data.get('results'):
    r0 = coveo_data['results'][0]['raw']
    for k, v in r0.items():
        print(f"  {k}: {str(v)[:100]}")
