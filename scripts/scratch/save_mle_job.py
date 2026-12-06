import urllib.request, json, html, re

url = 'https://boards-api.greenhouse.io/v1/boards/doordashusa/jobs/8279145'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))

raw_html = html.unescape(data.get('content', ''))
text = re.sub(r'<[^>]+>', '\n', raw_html)
text = re.sub(r'\n\s*\n', '\n\n', text)

output_md = f"""# DoorDash Job Posting: {data.get('title')}
- **Job ID:** {data.get('id')}
- **Department:** Engineering / New Verticals AI/ML
- **Location:** {data.get('location', {}).get('name')}
- **Application URL:** {data.get('absolute_url')}
- **Years of Experience Required:** 3+ years (Under 4 YOE)
- **Target Profile:** Machine Learning Engineer / Agentic AI Foundations

---

## Job Description & Requirements
{text}
"""

with open(r'c:\Users\Amudh\OneDrive\Documents\Github\Resumes\Resumes\4\doordash\DoorDash_MLE_New_Verticals_Agentic_Foundations.md', 'w', encoding='utf-8') as f:
    f.write(output_md)

print("Saved job file successfully.")
