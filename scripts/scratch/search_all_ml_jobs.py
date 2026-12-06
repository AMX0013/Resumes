import urllib.request, json, html, re

url = 'https://boards-api.greenhouse.io/v1/boards/doordashusa/jobs?content=true'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))

print("Searching all jobs for ML / MLE / AI...")
for j in data.get('jobs', []):
    title = j.get('title', '')
    content = j.get('content', '')
    raw_html = html.unescape(content)
    text = re.sub(r'<[^>]+>', ' ', raw_html)
    
    # Check if title has Machine Learning or ML or AI or Agent
    t_lower = title.lower()
    if any(k in t_lower for k in ['machine learning', 'mle', 'genai', 'gen ai', 'ai platform', 'agentic']):
        # Find years of experience
        yoe = re.findall(r'(\d+[\+]?\s*(?:-\s*\d+[\+]?)?\s*years?(?:\s+of)?(?:\s+experience)?)', text, re.IGNORECASE)
        print(f"ID: {j.get('id')} | Title: {title} | Loc: {j.get('location', {}).get('name')} | YOE: {yoe[:3]}")
