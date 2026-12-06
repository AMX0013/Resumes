import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

print(f"Total jobs in dataset: {len(jobs)}")

matched_roles = []

for j in jobs:
    raw = j.get('raw', {})
    title = raw.get('jobtitle', j.get('title', ''))
    job_id = raw.get('jobid', raw.get('externalcode', ''))
    uri = raw.get('uri', j.get('clickUri', ''))
    city = raw.get('city', [])
    actual_loc = raw.get('actualworklocation', '')
    skills_raw = raw.get('skills_clean', raw.get('skills', ''))
    data_html = raw.get('data', '')
    
    # Clean HTML from skills and description
    skills = re.sub(r'<[^>]+>', '', skills_raw).strip()
    data_text = re.sub(r'<[^>]+>', ' ', data_html)
    data_text = re.sub(r'\s+', ' ', data_text).strip()
    
    # Combined search string
    searchable = f"{title} {skills} {data_text}".lower()
    
    # Check for tech match
    ai_keywords = ['agent', 'mcp', 'model context protocol', 'langchain', 'langgraph', 'generative ai', 'genai', 'llm', 'llms', 'prompt engineering', 'vector', 'rag']
    backend_keywords = ['python', 'java', 'typescript', 'node.js', 'nodejs', 'golang', 'rust', 'c++', 'fastapi', 'nestjs', 'spring boot', 'kafka', 'flink', 'microservices', 'redis', 'clickhouse']
    data_cloud_keywords = ['data engineer', 'etl', 'data architect', 'aws', 'gcp', 'azure data factory', 'sql', 'big data', 'snowflake', 'databricks']
    enterprise_keywords = ['scim', 'odata', 'sap btp', 'servicenow', 'salesforce', 'oauth 2.0', 'oauth2']

    has_ai = any(k in searchable for k in ai_keywords)
    has_backend = any(k in searchable for k in backend_keywords)
    has_data = any(k in searchable for k in data_cloud_keywords)
    has_ent = any(k in searchable for k in enterprise_keywords)
    
    title_lower = title.lower()
    # Exclude non-tech
    if any(e in title_lower for e in ['nurse', 'claims examiner', 'sales executive', 'recruiter', 'medical', 'billing specialist', 'benefits analyst', 'accountant', 'account manager']):
        continue

    # Identify specific matched keywords
    found_ai = [k for k in ai_keywords if k in searchable]
    found_be = [k for k in backend_keywords if k in searchable]
    found_data = [k for k in data_cloud_keywords if k in searchable]
    found_ent = [k for k in enterprise_keywords if k in searchable]

    all_found = found_ai + found_be + found_data + found_ent

    if has_ai or (has_backend and any(k in title_lower for k in ['developer', 'engineer', 'architect', 'lead', 'specialist', 'consultant'])) or (has_data and any(k in title_lower for k in ['engineer', 'architect', 'lead', 'developer'])):
        # Determine category
        if has_ai or 'mcp' in all_found or 'agent' in all_found:
            category = "1. AI Agents, GenAI & LLM Systems"
        elif any(k in title_lower for k in ['java', 'python', 'backend', 'full stack', 'software', 'microservice', 'golang']):
            category = "2. Backend, Software & Distributed Systems"
        elif any(k in title_lower for k in ['data', 'etl', 'analytics', 'database']):
            category = "3. Data Engineering & Cloud Data Platforms"
        elif any(k in title_lower for k in ['cloud', 'platform', 'aws', 'infrastructure', 'devops']):
            category = "4. Cloud, Platform & Infrastructure"
        else:
            category = "5. Enterprise Integration & Specialized Tech"

        matched_roles.append({
            'category': category,
            'title': title,
            'job_id': job_id,
            'location': actual_loc or (city[0] if isinstance(city, list) and city else str(city)),
            'skills': skills,
            'url': uri,
            'matched_tech': all_found[:10],
            'description_snippet': data_text[:400]
        })

print(f"Total matched tech roles: {len(matched_roles)}")

# Group by category
grouped = {}
for r in matched_roles:
    grouped.setdefault(r['category'], []).append(r)

for cat in sorted(grouped.keys()):
    roles = grouped[cat]
    print(f"\n=======================================================")
    print(f"{cat} ({len(roles)} Open Roles)")
    print(f"=======================================================")
    for r in roles:
        print(f"• [{r['job_id']}] {r['title']}")
        print(f"  Location: {r['location']}")
        if r['skills']:
            print(f"  Tagged Skills: {r['skills']}")
        print(f"  Matched Keywords: {', '.join(r['matched_tech'])}")
        print(f"  Job Link: {r['url']}")
        print()

with open("scripts/scratch/ust_tech_matched_final.json", "w", encoding="utf-8") as f:
    json.dump(matched_roles, f, indent=2)
