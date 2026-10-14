import urllib.request
import json
import re

boards = [
    'togetherai', 'scaleai', 'launchdarkly', 'cresta', 'chime', 
    'gusto', 'checkr', 'sentry', 'mongodb', 'temporalio', 'retool', 'vanta'
]

matching_roles = []
for b in boards:
    try:
        url = f'https://boards-api.greenhouse.io/v1/boards/{b}/jobs'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as r:
            data = json.loads(r.read().decode('utf-8'))
            jobs = data.get('jobs', [])
            print(f'{b}: {len(jobs)} total jobs')
            for j in jobs:
                title = j.get('title', '')
                loc = j.get('location', {}).get('name', 'US')
                t_low = title.lower()
                if any(neg in t_low for neg in ['intern', 'director', 'vp', 'sales', 'marketing', 'recruiter', 'manager', 'lead']):
                    continue
                if any(pos in t_low for pos in ['backend', 'infra', 'systems', 'platform', 'distributed', 'software engineer']):
                    matching_roles.append({
                        'company': b,
                        'id': j.get('id'),
                        'title': title,
                        'location': loc,
                        'url': j.get('absolute_url')
                    })
    except Exception as e:
        print(f'{b} err: {e}')

print("\n=== TOP US BACKEND / INFRA ROLES ===")
us_roles = []
for m in matching_roles:
    loc = m['location'].lower()
    if ('san francisco' in loc or 'remote' in loc or 'us' in loc or 'ca' in loc or 'united states' in loc) and not any(intl in loc for intl in ['india', 'bangalore', 'amsterdam', 'london', 'uk', 'germany']):
        t_low = m['title'].lower()
        if any(b in t_low for b in ['backend', 'infra', 'systems', 'platform']):
            us_roles.append(m)

for r in us_roles[:15]:
    print(f"[{r['company'].upper()}] {r['title']} | {r['location']} | {r['url']}")

