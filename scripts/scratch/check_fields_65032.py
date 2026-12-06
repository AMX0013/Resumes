import json

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

for j in jobs:
    raw = j.get('raw', {})
    if str(raw.get('jobid', '')) == '65032':
        print("Keys in job 65032:")
        for k, v in raw.items():
            print(f"  {k}: {str(v)[:150]}")
