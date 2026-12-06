import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

target_ids = ['65032', '66667', '64366', '65911', '66015', '61907', '62364']

curated_jds = {}

for j in jobs:
    raw = j.get('raw', {})
    jid = str(raw.get('jobid', raw.get('externalcode', '')))
    if jid in target_ids:
        title = raw.get('jobtitle', j.get('title', ''))
        loc = raw.get('actualworklocation', '') or ', '.join(raw.get('city', []))
        skills = re.sub(r'<[^>]+>', '', raw.get('skills_clean', raw.get('skills', ''))).strip()
        data_html = raw.get('data', '')
        
        # clean html but preserve paragraphs/bullets
        text = data_html.replace('</p>', '\n\n').replace('</li>', '\n').replace('<br>', '\n').replace('<br/>', '\n')
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'&nbsp;', ' ', text)
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'\n\s*\n+', '\n\n', text).strip()
        
        curated_jds[jid] = {
            'title': title,
            'job_id': jid,
            'location': loc,
            'skills': skills,
            'apply_url': f"https://usource.ripplehire.com/candidate/?token=On5gMJEiB1xO1ERjDbtd&lang=en&source=CAREERSITE#apply/job/{jid}",
            'jd_text': text
        }

with open("scripts/scratch/curated_full_jds.json", "w", encoding="utf-8") as f:
    json.dump(curated_jds, f, indent=2)

print(f"Extracted {len(curated_jds)} full JDs successfully.")
for jid, d in curated_jds.items():
    print(f"--- [{jid}] {d['title']} ({d['location']}) ---")
    print(d['jd_text'][:500])
    print("\n" + "="*60 + "\n")
