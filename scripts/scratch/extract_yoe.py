import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

with open("scripts/scratch/exact_fit_roles.json", "r", encoding="utf-8") as f:
    exact_roles = json.load(f)

exact_job_ids = {r['job_id']: r for r in exact_roles}

jobs_with_yoe = []

for j in jobs:
    raw = j.get('raw', {})
    job_id = str(raw.get('jobid', raw.get('externalcode', '')))
    if job_id not in exact_job_ids:
        continue
        
    title = raw.get('jobtitle', j.get('title', ''))
    skills = re.sub(r'<[^>]+>', '', raw.get('skills_clean', raw.get('skills', ''))).strip()
    data_html = raw.get('data', '')
    data_text = re.sub(r'<[^>]+>', ' ', data_html)
    data_text = re.sub(r'\s+', ' ', data_text).strip()
    
    exprange = raw.get('exprangeinyears', '')
    min_months = raw.get('minexpinmonths', '')
    max_months = raw.get('maxexpinmonths', '')
    
    # Search for YOE mentions in description
    yoe_patterns = re.findall(
        r'(\b\d+\s*(?:to|-)\s*\d+\s*\+?\s*years?(?:\s+of)?(?:\s+relevant|\s+hands-on|\s+professional|\s+work)?\s*experience|\b\d+\+\s*years?(?:\s+of)?(?:\s+relevant|\s+hands-on|\s+professional|\s+work)?\s*experience|\bat\s+least\s+\d+\s*years?(?:\s+of)?(?:\s+experience)?)',
        data_text, re.IGNORECASE
    )
    
    r_info = exact_job_ids[job_id]
    
    jobs_with_yoe.append({
        'score': r_info['score'],
        'job_id': job_id,
        'title': title,
        'location': r_info['location'],
        'exprangeinyears': exprange,
        'min_months': min_months,
        'max_months': max_months,
        'yoe_in_text': yoe_patterns[:3],
        'skills': skills,
        'uri': r_info['uri'],
        'matched_features': r_info['matched_features'],
        'full_text': data_text
    })

print(f"Total analyzed roles: {len(jobs_with_yoe)}")
for r in jobs_with_yoe:
    print(f"Score {r['score']} | [{r['job_id']}] {r['title']} ({r['location']})")
    print(f"  Field exprangeinyears: {r['exprangeinyears']} (min_months: {r['min_months']}, max_months: {r['max_months']})")
    print(f"  Text YOE mentions: {r['yoe_in_text']}")
    print(f"  Skills: {r['skills'][:100]}")
    print()

with open("scripts/scratch/jobs_with_yoe.json", "w", encoding="utf-8") as f:
    json.dump([{k: v for k, v in r.items() if k != 'full_text'} for r in jobs_with_yoe], f, indent=2)
