import urllib.request, json, html, re

url = 'https://boards-api.greenhouse.io/v1/boards/doordashusa/jobs/8138486'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))

raw_html = html.unescape(data.get('content', ''))
text = re.sub(r'<[^>]+>', '\n', raw_html)
text = re.sub(r'\n\s*\n', '\n\n', text)

output_md = f"""# DoorDash Job Posting: {data.get('title')}
- **Job ID:** {data.get('id')}
- **Department:** Engineering / Backend (All Teams)
- **Location:** {data.get('location', {}).get('name')}
- **Application URL:** {data.get('absolute_url')}
- **Years of Experience Required:** 2+ years (Calibrated for Regular SWE / SWE II / E4)
- **Target Profile:** Regular Software Engineer / Backend Systems & Distributed Infrastructure

---

## Job Description & Requirements
{text}
"""

with open(r'c:\Users\Amudh\OneDrive\Documents\Github\Resumes\Resumes\4\doordash\DoorDash_SWE_Backend_All_Teams.md', 'w', encoding='utf-8') as f:
    f.write(output_md)

print("Saved regular SWE job file successfully.")
