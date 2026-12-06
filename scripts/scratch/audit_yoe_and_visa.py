import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

with open("scripts/scratch/exact_fit_roles.json", "r", encoding="utf-8") as f:
    exact_roles = json.load(f)

exact_map = {r['job_id']: r for r in exact_roles}

results = []

for j in jobs:
    raw = j.get('raw', {})
    jid = str(raw.get('jobid', raw.get('externalcode', '')))
    if jid not in exact_map:
        continue
        
    title = raw.get('jobtitle', j.get('title', ''))
    skills = re.sub(r'<[^>]+>', '', raw.get('skills_clean', raw.get('skills', ''))).strip()
    data_html = raw.get('data', '')
    data_text = re.sub(r'<[^>]+>', ' ', data_html)
    data_text = re.sub(r'\s+', ' ', data_text).strip()
    
    # Check YOE
    yoe_matches = re.findall(
        r'(\b\d+\s*(?:to|-)\s*\d+\s*\+?\s*years?(?:\s+of)?(?:\s+relevant|\s+hands-on|\s+professional|\s+work)?\s*experience|\b\d+\+\s*years?(?:\s+of)?(?:\s+relevant|\s+hands-on|\s+professional|\s+work)?\s*experience|\bexperience\s*range\s*:\s*\d+\s*(?:-|to)\s*\d+\s*years?|\bat\s+least\s+\d+\s*years?)',
        data_text, re.IGNORECASE
    )
    
    # Check visa mentions
    no_visa = bool(re.search(r'visa\s+sponsorship\s+is\s+not\s+available|not\s+eligible\s+for\s+visa|no\s+sponsorship', data_text, re.I))
    
    # Check what you need section
    wyn_match = re.search(r'(?:what you need|qualifications|requirements|responsibilities)[\s:]+(.*?)(?:location & compensation|compensation can differ|about ust|ust is an equal|$)', data_text, re.I)
    wyn_snippet = wyn_match.group(1)[:600] if wyn_match else data_text[:600]
    
    results.append({
        'job_id': jid,
        'title': title,
        'location': exact_map[jid]['location'],
        'score': exact_map[jid]['score'],
        'yoe_found': yoe_matches,
        'no_visa_sponsorship': no_visa,
        'skills': skills,
        'matched_features': exact_map[jid]['matched_features'],
        'uri': exact_map[jid]['uri'],
        'snippet': wyn_snippet
    })

# Sort by score descending
results.sort(key=lambda x: x['score'], reverse=True)

with open("scripts/scratch/detailed_yoe_audit.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print(f"Audited {len(results)} roles. Summary:")
for r in results:
    yoe_str = ", ".join(r['yoe_found']) if r['yoe_found'] else "No explicit YOE cutoff stated"
    visa_str = "❌ NO VISA SPONSORSHIP" if r['no_visa_sponsorship'] else "✅ Sponsorship Eligible / Unrestricted"
    print(f"[{r['job_id']}] {r['title']} | Loc: {r['location']}")
    print(f"  YOE: {yoe_str}")
    print(f"  Visa: {visa_str}")
    print(f"  Tech: {', '.join(r['matched_features'][:5])}")
    print()
