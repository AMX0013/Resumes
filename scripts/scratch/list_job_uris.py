import json

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

for j in jobs[:10]:
    raw = j.get('raw', {})
    print(f"[{raw.get('jobid')}] {raw.get('jobtitle')}")
    print("  clickUri:", j.get('clickUri'))
    print("  printableUri:", j.get('printableUri'))
    print("  uri:", j.get('uri'))
