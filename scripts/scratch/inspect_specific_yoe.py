import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

check_ids = ['65032', '64366', '63405', '65911', '66406', '63599', '66812', '66811', '65496', '62701', '66667', '61907', '61906', '60619', '60618', '63392', '63393', '66015', '65128', '64752']

for j in jobs:
    raw = j.get('raw', {})
    job_id = str(raw.get('jobid', raw.get('externalcode', '')))
    if job_id in check_ids:
        title = raw.get('jobtitle', j.get('title', ''))
        data_html = raw.get('data', '')
        data_text = re.sub(r'<[^>]+>', ' ', data_html)
        data_text = re.sub(r'\s+', ' ', data_text).strip()
        
        print("="*70)
        print(f"JOB ID: {job_id} | {title}")
        
        # Look for "Experience", "Qualifications", "What you need"
        exp_matches = re.findall(r'([^.?!;]*?(?:years|experience|qualification|degree|bachelor|master)[^.?!;]*?[.?!;])', data_text, re.I)
        print("Experience & Qualification Sentences:")
        for s in exp_matches[:8]:
            print("  *", s.strip())
        print()
