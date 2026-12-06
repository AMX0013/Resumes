import json
data = json.load(open('scripts/scratch/all_ust_us_jobs.json', encoding='utf-8'))
for j in data:
    raw = j.get('raw', {})
    jid = str(raw.get('jobid', ''))
    if jid in ['65911', '65032', '66667', '64366', '66015', '61907', '62364', '63599']:
        print(f"Req: {jid} | Title: {j.get('title')} | ExternalCode: {raw.get('externalcode')} | Uri: {raw.get('uri')}")
