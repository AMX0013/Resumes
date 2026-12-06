import urllib.request
import json
import re

boards = ['doordash', 'doordashusa']
all_matches = []

for board in boards:
    url = f"https://boards-api.greenhouse.io/v1/boards/{board}/jobs?content=true"
    print(f"Fetching {url}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            jobs = data.get('jobs', [])
            print(f"Board {board}: found {len(jobs)} total postings.")
            for j in jobs:
                title = j.get('title', '')
                loc = j.get('location', {}).get('name', '')
                jid = j.get('id', '')
                content = j.get('content', '')
                
                # Check for relevant engineering roles
                title_lower = title.lower()
                is_eng = any(k in title_lower for k in ['software engineer', 'machine learning', 'mle', 'ai engineer', 'data engineer', 'applied scientist'])
                
                if is_eng:
                    # Check for YOE or level keywords
                    all_matches.append({
                        'id': jid,
                        'board': board,
                        'title': title,
                        'location': loc,
                        'absolute_url': j.get('absolute_url', ''),
                        'content': content
                    })
    except Exception as e:
        print(f"Error fetching {board}: {e}")

print(f"\nFound {len(all_matches)} relevant engineering positions.")
for m in all_matches:
    content_text = m['content']
    # look for years of experience mentions
    yoe_matches = re.findall(r'(\d+[\+]?\s*(?:-\s*\d+[\+]?)?\s*years?(?:\s+of)?(?:\s+experience)?)', content_text, re.IGNORECASE)
    print(f"[{m['id']}] {m['title']} | {m['location']} | YOE mentions: {yoe_matches[:3]}")
