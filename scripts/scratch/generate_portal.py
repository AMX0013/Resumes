import json
import html
import re

with open('scripts/scratch/curated_full_jds.json', 'r', encoding='utf-8') as f:
    jobs_data = json.load(f)

# External public JD links mapping
public_links = {
    '65032': [
        ('Official UST JD Page', 'https://www.ust.com/en/jobsearch#jobid=65032'),
        ('Jobright.ai JD Page', 'https://jobright.ai/jobs/info/6aa9ff693387a3d9b67d86da'),
        ('Lensa JD Page', 'https://lensa.com/job-v1/ust-inc/plano-tx/integration-engineer/59d7a0369808b2b4ccd687ef61ee3042')
    ],
    '66667': [
        ('Official UST JD Page', 'https://www.ust.com/en/jobsearch#jobid=66667'),
        ('Indeed JD Page', 'https://www.indeed.com/viewjob?jk=2aa26b93decf3f19'),
        ('Trabajo JD Page', 'https://us.trabajo.org/job-2283-4dce4d22386ab2dd37f58f93c85d02ae')
    ],
    '64366': [
        ('Official UST JD Page', 'https://www.ust.com/en/jobsearch#jobid=64366'),
        ('Jobleads JD Page', 'https://www.jobleads.com/us/job/ml-engineer-ii-multi-agent-ai-inference-optimizer--oregon--e090283dd2bb1ef1639548246f00a9994'),
        ('Trabajo JD Page', 'https://us.trabajo.org/job-2283-4dce4d22386ab2dd37f58f93c85d02ae')
    ],
    '65911': [
        ('Official UST JD Page', 'https://www.ust.com/en/jobsearch#jobid=65911'),
        ('FlexJobs JD Page', 'https://www.flexjobs.com/gjw/ust_global/ai-developer/publicjobs?id=76a1ee2f-df61-43f3-ba90-6c10f68074b8'),
        ('Univision Jobs JD Page', 'https://trabajos.univision.com/job/23-6369_58953912')
    ],
    '66015': [
        ('Official UST JD Page', 'https://www.ust.com/en/jobsearch#jobid=66015'),
        ('Trabajo JD Page', 'https://us.trabajo.org/job-2283-052ec52d9aad4208d698b6b94341f994')
    ],
    '61907': [
        ('Official UST JD Page', 'https://www.ust.com/en/jobsearch#jobid=61907'),
        ('Indeed JD Page', 'https://www.indeed.com/viewjob?jk=406e916f5c0ae277'),
        ('Jobright.ai JD Page', 'https://jobright.ai/jobs/info/6a5962544da96a42cfd9107c')
    ],
    '62364': [
        ('Official UST JD Page', 'https://www.ust.com/en/jobsearch#jobid=62364'),
        ('Jobright.ai JD Page', 'https://jobright.ai/jobs/info/6ad6f400950ef68d5183d960?visit=data-engineer'),
        ('Trabajo JD Page', 'https://us.trabajo.org/job-2283-052ec52d9aad4208d698b6b94341f994')
    ]
}

def format_jd_text(text):
    escaped = html.escape(text)
    escaped = re.sub(r'^(#+)\s+(.+)$', r'<h3>\2</h3>', escaped, flags=re.MULTILINE)
    lines = escaped.split('\n')
    in_list = False
    new_lines = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('·') or stripped.startswith('*') or stripped.startswith('-'):
            item = stripped.lstrip('·*- ').strip()
            if not in_list:
                new_lines.append('<ul>')
                in_list = True
            new_lines.append(f'<li>{item}</li>')
        else:
            if in_list:
                new_lines.append('</ul>')
                in_list = False
            if stripped:
                if stripped.endswith(':') and len(stripped) < 60:
                    new_lines.append(f'<h4 class="section-title">{stripped}</h4>')
                else:
                    new_lines.append(f'<p>{stripped}</p>')
    if in_list:
        new_lines.append('</ul>')
    return '\n'.join(new_lines)

job_cards_nav = []
job_contents = []

order = ['65032', '66667', '64366', '65911', '66015', '61907', '62364']

for i, jid in enumerate(order):
    if jid not in jobs_data:
        continue
    j = jobs_data[jid]
    active_class = "active" if i == 0 else ""
    active_display = "block" if i == 0 else "none"
    
    title = j.get('title', 'Unknown Title')
    loc = j.get('location', 'United States')
    jd_html = format_jd_text(j.get('jd_text', ''))
    
    links = public_links.get(jid, [])
    links_html = "".join([f'<a href="{url}" target="_blank" class="ext-btn">🌐 {name}</a>' for name, url in links])
    
    job_cards_nav.append(f'''
    <button class="nav-tab {active_class}" onclick="selectJob('{jid}')">
        <span class="tab-title">{html.escape(title)}</span>
        <span class="tab-meta"><span class="badge">Req #{jid}</span> <span class="loc">📍 {html.escape(loc)}</span></span>
    </button>
    ''')
    
    job_contents.append(f'''
    <div id="job-{jid}" class="job-pane" style="display: {active_display};">
        <div class="job-header">
            <h2>{html.escape(title)}</h2>
            <div class="job-tags">
                <span class="tag tag-req">Req ID: {jid}</span>
                <span class="tag tag-loc">📍 {html.escape(loc)}</span>
                <span class="tag tag-yoe">⏱ 4–6 YOE Match</span>
                <span class="tag tag-company">🏢 UST (Americas)</span>
            </div>
            <div class="job-links-bar">
                <span class="links-label">Direct JD Links:</span>
                {links_html}
            </div>
        </div>
        <div class="job-body">
            {jd_html}
        </div>
    </div>
    ''')

portal_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>UST Exact-Fit Job Descriptions (Public JD Browser)</title>
<style>
:root {{
    --bg: #0f172a;
    --card: #1e293b;
    --border: #334155;
    --text: #f8fafc;
    --text-muted: #94a3b8;
    --accent: #38bdf8;
    --accent-hover: #0284c7;
    --badge-bg: rgba(56, 189, 248, 0.15);
    --badge-border: rgba(56, 189, 248, 0.3);
    --gold: #fbbf24;
    --font: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
    background: var(--bg);
    color: var(--text);
    font-family: var(--font);
    display: flex;
    flex-direction: column;
    height: 100vh;
    overflow: hidden;
}}
header {{
    background: #090d16;
    border-bottom: 1px solid var(--border);
    padding: 14px 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}}
header h1 {{
    font-size: 1.15rem;
    font-weight: 700;
    color: var(--text);
    display: flex;
    align-items: center;
    gap: 10px;
}}
header .notice {{
    font-size: 0.82rem;
    color: var(--gold);
    background: rgba(251, 191, 36, 0.1);
    border: 1px solid rgba(251, 191, 36, 0.3);
    padding: 4px 12px;
    border-radius: 20px;
}}
.main-container {{
    display: flex;
    flex: 1;
    overflow: hidden;
}}
.sidebar {{
    width: 360px;
    background: #131d2e;
    border-right: 1px solid var(--border);
    overflow-y: auto;
    padding: 12px;
    display: flex;
    flex-direction: column;
    gap: 8px;
}}
.nav-tab {{
    background: transparent;
    border: 1px solid transparent;
    border-radius: 8px;
    padding: 12px 14px;
    text-align: left;
    cursor: pointer;
    color: var(--text);
    transition: all 0.15s ease;
    display: flex;
    flex-direction: column;
    gap: 6px;
}}
.nav-tab:hover {{
    background: var(--card);
    border-color: var(--border);
}}
.nav-tab.active {{
    background: var(--card);
    border-color: var(--accent);
    box-shadow: 0 0 12px rgba(56, 189, 248, 0.15);
}}
.nav-tab .tab-title {{
    font-size: 0.92rem;
    font-weight: 600;
    line-height: 1.3;
}}
.nav-tab .tab-meta {{
    display: flex;
    gap: 8px;
    align-items: center;
    font-size: 0.75rem;
    color: var(--text-muted);
}}
.nav-tab .badge {{
    background: var(--badge-bg);
    border: 1px solid var(--badge-border);
    color: var(--accent);
    padding: 2px 6px;
    border-radius: 4px;
    font-family: monospace;
}}
.content-area {{
    flex: 1;
    overflow-y: auto;
    padding: 32px 40px;
    background: var(--bg);
}}
.job-pane {{
    max-width: 900px;
    margin: 0 auto;
}}
.job-header {{
    border-bottom: 1px solid var(--border);
    padding-bottom: 20px;
    margin-bottom: 24px;
}}
.job-header h2 {{
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--text);
    margin-bottom: 12px;
}}
.job-tags {{
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 16px;
}}
.tag {{
    font-size: 0.8rem;
    padding: 4px 10px;
    border-radius: 6px;
    font-weight: 500;
}}
.tag-req {{ background: #1e293b; border: 1px solid #475569; color: #cbd5e1; font-family: monospace; }}
.tag-loc {{ background: #14532d; border: 1px solid #16a34a; color: #86efac; }}
.tag-yoe {{ background: #3b0764; border: 1px solid #9333ea; color: #d8b4fe; }}
.tag-company {{ background: #172554; border: 1px solid #2563eb; color: #93c5fd; }}
.job-links-bar {{
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    background: #111a2e;
    border: 1px solid var(--border);
    padding: 10px 16px;
    border-radius: 8px;
}}
.links-label {{
    font-size: 0.82rem;
    color: var(--text-muted);
    font-weight: 600;
}}
.ext-btn {{
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--accent);
    background: rgba(56, 189, 248, 0.1);
    border: 1px solid rgba(56, 189, 248, 0.3);
    padding: 6px 12px;
    border-radius: 6px;
    text-decoration: none;
    transition: all 0.15s ease;
}}
.ext-btn:hover {{
    background: var(--accent);
    color: #0f172a;
}}
.job-body {{
    line-height: 1.7;
    font-size: 0.96rem;
    color: #cbd5e1;
}}
.job-body h3 {{
    color: var(--text);
    font-size: 1.25rem;
    margin: 24px 0 12px 0;
    border-bottom: 1px solid var(--border);
    padding-bottom: 6px;
}}
.job-body h4.section-title {{
    color: var(--accent);
    font-size: 1.05rem;
    margin: 20px 0 10px 0;
}}
.job-body p {{
    margin-bottom: 12px;
}}
.job-body ul {{
    margin: 10px 0 18px 24px;
}}
.job-body li {{
    margin-bottom: 6px;
}}
</style>
</head>
<body>
<header>
    <h1>📋 UST US Tech Matches — Full Job Description Portal</h1>
    <div class="notice">✨ Direct Links to ust.com/en/jobsearch#jobid=...</div>
</header>
<div class="main-container">
    <div class="sidebar">
        {"".join(job_cards_nav)}
    </div>
    <div class="content-area">
        {"".join(job_contents)}
    </div>
</div>
<script>
function selectJob(jid) {{
    document.querySelectorAll('.job-pane').forEach(el => el.style.display = 'none');
    document.querySelectorAll('.nav-tab').forEach(el => el.classList.remove('active'));
    
    const targetPane = document.getElementById('job-' + jid);
    if (targetPane) targetPane.style.display = 'block';
    
    event.currentTarget.classList.add('active');
}}
</script>
</body>
</html>
'''

with open('Resumes/UST_Job_Descriptions_Portal.html', 'w', encoding='utf-8') as f:
    f.write(portal_html)

print("Updated Resumes/UST_Job_Descriptions_Portal.html successfully!")
