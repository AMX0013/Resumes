import json

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

for j in jobs:
    raw = j.get('raw', {})
    if str(raw.get('jobid', '')) == '65032':
        print("Fields for 65032:")
        for k in ['clickUri', 'printableUri', 'uri', 'clickableuri', 'identifiableuri', 'sysprintableuri', 'jobid', 'externalcode']:
            print(f"  {k}: {raw.get(k, j.get(k))}")
