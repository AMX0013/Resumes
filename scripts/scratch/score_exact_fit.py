import json
import re

with open("scripts/scratch/all_ust_us_jobs.json", "r", encoding="utf-8") as f:
    jobs = json.load(f)

# Candidate profile exact skills
# 1. AI Agents: LangGraph, LangChain, FastAPI, Python, MCP, Pydantic, Agentic AI, Multi-agent, RAG, LLM
# 2. Distributed & Backend: Java, Spring Boot, Kafka, Microservices, TypeScript, NestJS, Node.js, REST, OAuth2
# 3. Data: Azure Data Factory, ETL, SQL, ClickHouse, Spark
# Hard Disqualifiers: SAP ABAP coding (proprietary), Workday configuration, FACETS healthcare claims, BizTalk, Mainframe z/OS, Post-silicon/BIOS/Hardware, Salesforce Apex developer

scored_roles = []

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
    
    full_text = f"{title} {skills} {data_text}".lower()
    title_lower = title.lower()
    
    # Check hard disqualifiers
    disqualifiers = [
        'facets', 'biztalk', 'mainframe', 'z/os', 'cobol', 'workday', 'sap abap', 
        'kinaxis', 'bios', 'bmc', 'post-silicon', 'pre-silicon', 'rtl', 'fpga', 
        'board design', 'hardware', 'asics', 'deskside', 'technician', 'sales director',
        'account executive', 'nurse', 'claims examiner', 'scrum master', 'project manager',
        'program manager', 'delivery manager'
    ]
    
    # If the title explicitly contains a disqualifier
    if any(d in title_lower for d in disqualifiers):
        continue
    
    # Let's evaluate fit score
    # Must-have engineering focus
    if not any(k in title_lower for k in ['engineer', 'developer', 'architect', 'fde', 'specialist']):
        continue
        
    score = 0
    matched_features = []
    
    # AI / Agentic matches (Highest Weight)
    if 'model context protocol' in full_text or 'mcp' in full_text:
        score += 35
        matched_features.append("MCP (Model Context Protocol)")
    if 'langgraph' in full_text:
        score += 30
        matched_features.append("LangGraph")
    if 'langchain' in full_text:
        score += 25
        matched_features.append("LangChain")
    if 'agentic ai' in full_text or 'agentic' in full_text or 'multi-agent' in full_text:
        score += 25
        matched_features.append("Agentic AI / Multi-Agent")
    if 'fastapi' in full_text:
        score += 20
        matched_features.append("FastAPI")
    if 'claude' in full_text:
        score += 15
        matched_features.append("Claude / Anthropic")
    if 'llms' in full_text or 'llm' in full_text or 'generative ai' in full_text or 'genai' in full_text:
        score += 15
        matched_features.append("LLMs / GenAI")
    if 'rag' in full_text:
        score += 10
        matched_features.append("RAG")
    if 'ai coding agents' in full_text:
        score += 20
        matched_features.append("AI Coding Agents")
        
    # Backend & Distributed matches
    if 'python' in full_text:
        score += 15
        matched_features.append("Python")
    if 'typescript' in full_text or 'node.js' in full_text or 'nodejs' in full_text or 'nestjs' in full_text:
        score += 15
        matched_features.append("Node.js / TypeScript / NestJS")
    if 'java' in full_text or 'spring boot' in full_text:
        score += 10
        matched_features.append("Java / Spring Boot")
    if 'kafka' in full_text:
        score += 15
        matched_features.append("Apache Kafka")
    if 'microservices' in full_text:
        score += 10
        matched_features.append("Microservices")
    if 'oauth 2.0' in full_text or 'oauth' in full_text:
        score += 10
        matched_features.append("OAuth 2.0")
    if 'rest' in full_text or 'api development' in full_text:
        score += 5
        matched_features.append("REST APIs")
    if 'azure data factory' in full_text:
        score += 15
        matched_features.append("Azure Data Factory")
        
    # Disqualify if too many non-matching keywords dominate
    if 'salesforce apex' in full_text or 'salesforce developer' in title_lower:
        score -= 20
        
    if score >= 40:
        loc_display = actual_loc or (', '.join(city) if isinstance(city, list) else str(city))
        scored_roles.append({
            'score': score,
            'job_id': job_id,
            'title': title,
            'location': loc_display,
            'skills': skills,
            'uri': uri,
            'matched_features': matched_features,
            'snippet': data_text[:400]
        })

scored_roles.sort(key=lambda x: x['score'], reverse=True)

print(f"Found {len(scored_roles)} roles meeting high-fit threshold (Score >= 40):\n")
for r in scored_roles:
    print(f"Score {r['score']} | [{r['job_id']}] {r['title']}")
    print(f"  Location: {r['location']}")
    print(f"  Skills: {r['skills']}")
    print(f"  Matched: {', '.join(r['matched_features'])}")
    print(f"  URL: {r['uri']}")
    print()

with open("scripts/scratch/exact_fit_roles.json", "w", encoding="utf-8") as f:
    json.dump(scored_roles, f, indent=2)
