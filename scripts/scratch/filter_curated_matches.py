import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

curated_matches = []

for j in jobs:
    raw = j.get('raw', {})
    title = raw.get('jobtitle', j.get('title', ''))
    job_id = str(raw.get('jobid', raw.get('externalcode', '')))
    uri = raw.get('uri', j.get('clickUri', ''))
    city = raw.get('city', [])
    actual_loc = raw.get('actualworklocation', '')
    skills_raw = raw.get('skills_clean', raw.get('skills', ''))
    data_html = raw.get('data', '')
    
    skills = re.sub(r'<[^>]+>', '', skills_raw).strip()
    data_text = re.sub(r'<[^>]+>', ' ', data_html)
    data_text = re.sub(r'\s+', ' ', data_text).strip()
    
    loc_display = actual_loc or (', '.join(city) if isinstance(city, list) else str(city))
    
    # Check title & skills for real software / AI engineering roles
    title_lower = title.lower()
    skills_lower = skills.lower()
    
    # Exclude non-software roles (hardware test, deskside, sales, recruiter, manufacturing, fpga/asics)
    if any(k in title_lower for k in [
        'data center', 'deskside', 'technician', 'sales', 'recruiter', 'accountant', 
        'manufacturing', 'asics', 'fpga', 'layout', 'electrical design', 'samplemanager',
        'lims', 'program manager'
    ]):
        continue
    
    # 1. AI / Agent / GenAI / LLM roles
    is_ai = any(k in title_lower for k in ['ai', 'agent', 'mcp', 'genai', 'generative', 'llm', 'machine learning']) or \
            any(k in skills_lower for k in ['agentic ai', 'model context protocol', 'langchain', 'langgraph', 'llms', 'prompt engineering', 'ai coding agents'])
            
    # 2. Backend / Java / Python / Distributed Systems roles
    is_backend = any(k in title_lower for k in ['java', 'python', 'backend', 'full stack', 'software', 'microservice', 'golang', 'application engineer']) or \
                 any(k in skills_lower for k in ['spring boot', 'kafka', 'microservices', 'python', 'java', 'node.js', 'typescript'])
                 
    # 3. Data Engineering / Cloud Data
    is_data = any(k in title_lower for k in ['data engineer', 'etl', 'data architect', 'dataops']) or \
              ('data engineer' in skills_lower or 'etl' in skills_lower or 'azure data factory' in skills_lower)

    # 4. Cloud / Architecture / Integration
    is_cloud_arch = any(k in title_lower for k in ['cloud engineer', 'platform engineer', 'solution architect', 'gcp architect', 'aws infrastructure']) or \
                    any(k in skills_lower for k in ['aws', 'gcp', 'terraform', 'oauth 2.0', 'sap btp', 'odata'])

    # Determine primary bucket and match score
    if is_ai:
        bucket = "1. AI Agents, GenAI & LLM Orchestration"
    elif is_backend:
        bucket = "2. Backend, Distributed Systems & Microservices (Python/Java/Node/Go)"
    elif is_data:
        bucket = "3. Data Engineering, ETL & Cloud Analytics"
    elif is_cloud_arch:
        bucket = "4. Cloud Architecture, Platform & Integrations"
    else:
        continue

    curated_matches.append({
        'bucket': bucket,
        'title': title,
        'job_id': job_id,
        'location': loc_display,
        'skills': skills,
        'url': uri,
        'description': data_text[:500]
    })

print(f"Curated high-signal technical matches: {len(curated_matches)}")

# Group and display
grouped = {}
for r in curated_matches:
    grouped.setdefault(r['bucket'], []).append(r)

for b in sorted(grouped.keys()):
    roles = grouped[b]
    print(f"\n=======================================================")
    print(f"{b} ({len(roles)} Roles)")
    print(f"=======================================================")
    for r in roles:
        print(f"• [{r['job_id']}] {r['title']}")
        print(f"  Location: {r['location']}")
        print(f"  Skills: {r['skills']}")
        print(f"  Link: {r['url']}")
        print()

with open("scripts/scratch/curated_ust_matches.json", "w", encoding="utf-8") as f:
    json.dump(curated_matches, f, indent=2)
