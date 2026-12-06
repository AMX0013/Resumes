import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

all_jobs = json.load(open('scripts/scratch/all_ust_us_jobs.json', encoding='utf-8'))

print('Total US jobs:', len(all_jobs))

# Let's inspect the top tech matches
keywords = ['ai', 'agent', 'mcp', 'llm', 'genai', 'python', 'java', 'kafka', 'data', 'cloud', 'fastapi', 'backend', 'ml', 'machine learning']

matched = []
for j in all_jobs:
    title = j.get('title', '')
    raw = j.get('raw', {})
    job_id = raw.get('jobid')
    loc = raw.get('actualworklocation') or raw.get('city') or 'US'
    skills = raw.get('skills', '')
    
    text = (title + ' ' + skills).lower()
    
    score = 0
    if 'agent' in text or 'mcp' in text:
        score += 10
    if 'genai' in text or 'llm' in text or 'generative' in text:
        score += 8
    if 'python' in text:
        score += 5
    if 'kafka' in text:
        score += 5
    if 'java' in text and ('backend' in text or 'spring' in text or 'microservices' in text):
        score += 5
    if 'machine learning' in text or 'ml engineer' in text:
        score += 5
        
    if score >= 5:
        matched.append({
            'jobid': job_id,
            'title': title,
            'location': loc,
            'score': score,
            'url': f"https://www.ust.com/en/jobsearch#jobid={job_id}"
        })

matched.sort(key=lambda x: x['score'], reverse=True)
print(f"High-scoring tech matches count: {len(matched)}")
for m in matched[:15]:
    print(f"Req #{m['jobid']} | {m['title']} | {m['location']} | {m['url']}")
