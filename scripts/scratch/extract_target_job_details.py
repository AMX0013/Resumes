import json

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

target_ids = ['65032', '64366', '65911', '66015', '63392', '63393', '63599', '58018', '67180', '64752', '63720', '64538']

print(f"Extracting details for {len(target_ids)} target roles...")

for j in jobs:
    raw = j.get('raw', {})
    job_id = str(raw.get('jobid', ''))
    if job_id in target_ids:
        title = j.get('title', '')
        city = raw.get('city', '')
        state = raw.get('state', '')
        yoe = raw.get('exprangeinyears', 'N/A')
        uri = j.get('clickUri', '')
        desc = raw.get('jobdescription', '') or j.get('excerpt', '')
        
        print("="*60)
        print(f"JOB ID: {job_id} | {title}")
        print(f"Location: {city}, {state} | YOE: {yoe}")
        print(f"URL: {uri}")
        print("Description snippet:")
        # clean html tags
        import re
        clean_desc = re.sub(r'<[^>]+>', ' ', desc)
        clean_desc = re.sub(r'\s+', ' ', clean_desc).strip()
        print(clean_desc[:800])
        print()
