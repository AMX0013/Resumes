import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

print(f"Loaded {len(jobs)} US jobs.")

tech_matches = []

# Keywords to match against
ai_agent_keywords = [
    'ai', 'agent', 'mcp', 'llm', 'langchain', 'langgraph', 'generative', 'genai', 
    'machine learning', 'nlp', 'model context protocol'
]

backend_sys_keywords = [
    'python', 'typescript', 'node', 'java', 'spring', 'rust', 'golang', 'go',
    'kafka', 'flink', 'distributed', 'microservice', 'fastapi', 'nestjs', 'redis'
]

data_cloud_keywords = [
    'data engineer', 'etl', 'clickhouse', 'data architect', 'azure data factory',
    'aws', 'gcp', 'cloud architect', 'sql', 'big data'
]

integration_erp_keywords = [
    'integration', 'scim', 'mcp', 'sap', 'servicenow', 'salesforce', 'erp', 'api'
]

for j in jobs:
    title = j.get('title', '')
    uri = j.get('clickUri', j.get('uri', ''))
    excerpt = j.get('excerpt', '')
    raw = j.get('raw', {})
    
    city = raw.get('city', raw.get('joblocation', ''))
    state = raw.get('state', '')
    country = raw.get('country', '')
    is_remote = raw.get('isremote', False)
    exprange = raw.get('exprangeinyears', '')
    job_id = raw.get('jobid', raw.get('urihash', ''))
    description = raw.get('jobdescription', '') or raw.get('description', '') or excerpt
    
    # Combined search text
    full_text = f"{title} {excerpt} {description}".lower()
    
    # Categorize match
    matched_ai = [k for k in ai_agent_keywords if re.search(r'\b' + re.escape(k) + r'\b', full_text)]
    matched_backend = [k for k in backend_sys_keywords if re.search(r'\b' + re.escape(k) + r'\b', full_text)]
    matched_data = [k for k in data_cloud_keywords if re.search(r'\b' + re.escape(k) + r'\b', full_text)]
    matched_integration = [k for k in integration_erp_keywords if re.search(r'\b' + re.escape(k) + r'\b', full_text)]

    # Scoring / matching condition:
    # Must match engineering/developer/architect/AI profile
    title_lower = title.lower()
    
    # Exclude obvious non-tech roles (e.g. nurse, healthcare claims adjuster, recruiter, business analyst non-tech, sales exec, warehouse)
    excluded_titles = ['nurse', 'claims examiner', 'account executive', 'recruiter', 'medical', 'billing specialist', 'benefits analyst']
    if any(e in title_lower for e in excluded_titles):
        continue

    is_ai_role = any(k in title_lower for k in ['ai', 'agent', 'mcp', 'machine learning', 'genai', 'llm']) or len(matched_ai) >= 2
    is_eng_role = any(k in title_lower for k in ['developer', 'engineer', 'architect', 'programmer', 'lead', 'specialist', 'consultant'])
    
    tech_hits = set(matched_ai + matched_backend + matched_data + matched_integration)
    
    if (is_ai_role or is_eng_role) and len(tech_hits) > 0:
        # Determine primary tier
        if any(k in title_lower for k in ['ai', 'agent', 'mcp', 'genai', 'llm']) or 'mcp' in tech_hits:
            tier = "Tier 1: AI Agents, GenAI & MCP"
        elif any(k in title_lower for k in ['python', 'java', 'backend', 'full stack', 'software', 'microservice', 'rust', 'c++']):
            tier = "Tier 2: Backend, Software & Distributed Systems"
        elif any(k in title_lower for k in ['data', 'analytics', 'etl', 'database', 'pipeline']):
            tier = "Tier 3: Data Engineering, Streaming & Analytics"
        elif any(k in title_lower for k in ['cloud', 'devops', 'aws', 'azure', 'infrastructure', 'platform']):
            tier = "Tier 4: Cloud, Platform & DevOps Architecture"
        elif any(k in title_lower for k in ['integration', 'salesforce', 'servicenow', 'sap', 'api']):
            tier = "Tier 5: Enterprise Integration & Solution Architecture"
        else:
            tier = "Tier 6: Adjacent Technical & Consulting Roles"

        tech_matches.append({
            'tier': tier,
            'title': title,
            'job_id': job_id,
            'city': city,
            'state': state,
            'is_remote': is_remote,
            'exprange': exprange,
            'uri': uri,
            'matched_keywords': list(tech_hits)[:8],
            'excerpt': excerpt[:200]
        })

print(f"Total technical matches found: {len(tech_matches)}")

# Group by tier
tiers = {}
for m in tech_matches:
    t = m['tier']
    tiers.setdefault(t, []).append(m)

for t, jobs_in_tier in sorted(tiers.items()):
    print(f"\n==========================================")
    print(f"{t} ({len(jobs_in_tier)} roles)")
    print(f"==========================================")
    for j in jobs_in_tier:
        remote_str = "Remote / Flexible" if j['is_remote'] else "Onsite / Hybrid"
        loc = f"{j['city']}, {j['state']}".strip(', ')
        print(f"• [{j['job_id']}] {j['title']}")
        print(f"  Location: {loc} ({remote_str}) | YOE: {j['exprange']} years")
        print(f"  Matched Tech: {', '.join(j['matched_keywords'])}")
        print(f"  URL: {j['uri']}")
        print()

with open("scripts/scratch/ust_tech_matched_roles.json", "w", encoding="utf-8") as f:
    json.dump(tech_matches, f, indent=2)
