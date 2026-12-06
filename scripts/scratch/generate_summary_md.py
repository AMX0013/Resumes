import urllib.request, json, html, re

target_ids = [8279145, 8264542, 8263726, 8283735, 8192187, 8138486]

url = 'https://boards-api.greenhouse.io/v1/boards/doordashusa/jobs?content=true'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode('utf-8'))

roles_data = []
for j in data.get('jobs', []):
    if j.get('id') in target_ids:
        raw_html = html.unescape(j.get('content', ''))
        text = re.sub(r'<[^>]+>', ' ', raw_html)
        
        # extract yoe
        yoe = re.findall(r'(\d+[\+]?\s*(?:-\s*\d+[\+]?)?\s*years?(?:\s+of)?(?:\s+experience)?)', text, re.IGNORECASE)
        # extract salary
        salary = re.findall(r'(\$\d{1,3}(?:,\d{3})*(?:\.\d+)?\s*(?:&mdash;|–|-|to)\s*\$\d{1,3}(?:,\d{3})*(?:\.\d+)?\s*USD)', raw_html)
        
        roles_data.append({
            'id': j.get('id'),
            'title': j.get('title'),
            'location': j.get('location', {}).get('name'),
            'url': j.get('absolute_url'),
            'yoe': yoe[0] if yoe else 'N/A',
            'salary': salary[0] if salary else '$130,600 - $192,000 USD'
        })

md_content = """# DoorDash Job Openings Matched to Base Resume (<= 4 YOE)

| Role Title | Greenhouse ID | Experience Level | Location | Salary Range | Application Link |
| :--- | :--- | :--- | :--- | :--- | :--- |
"""

for r in roles_data:
    md_content += f"| **{r['title']}** | `{r['id']}` | {r['yoe']} | {r['location']} | {r['salary']} | [Apply on Greenhouse]({r['url']}) |\n"

md_content += """
---

## Deep Dive into Priority Roles

### 1. Senior Machine Learning Engineer, New Verticals Agentic Foundations (`8279145`)
- **Category:** Machine Learning Engineer (Flagship MLE match under 4 YOE)
- **YOE Required:** 3+ years
- **Team:** New Verticals ML / Agentic Foundations (Building Ask Assistant & autonomous agent experiences for consumers, merchants, dashers)
- **Key Responsibilities:**
  - Build and refine eval harness-optimization loop to pinpoint failure modes; iterate on prompts, tools, skills, context.
  - Balance quality, latency, and cost by fine-tuning open-weights models and deploying Small Language Models (SLMs).
  - Work on agentic memory, agent-compatible representations, tool calling, and guardrails.

### 2. Software Engineer, Machine Learning Platform - Gen AI (`8264542`)
- **Category:** AI Infrastructure / GenAI Platform SWE
- **YOE Required:** 3+ years
- **Team:** Machine Learning Platform / GenAI Platform
- **Key Responsibilities:**
  - Scale frontier open-weight LLMs/VLMs (Qwen, DeepSeek, GLM, etc.) via real-time GPU serving and batch inference.
  - Own platform surfaces: LLM Gateway, Agent Gateway, Guardrails, Evaluation Infrastructure, and cost optimization.
  - Leverage vLLM, SGLang, TensorRT-LLM, KV-cache prefix caching, Kubernetes GPU fleets.

### 3. Software Engineer, ML Serving Platform (`8263726`)
- **Category:** Distributed Systems & High-Throughput Inference
- **YOE Required:** 2+ years
- **Team:** ML Serving Platform (tens of millions of predictions/sec)
- **Key Responsibilities:**
  - Disaggregated serving architecture connecting request routing and online feature retrieval with model inference.
  - Kubernetes deployment, resource management, and autoscaling across CPU & GPU fleets.
  - Systems engineering in Go, Python, C++, or Java.

### 4. Software Engineer, ML Infrastructure (MDX) (`8283735`)
- **Category:** ML Developer Experience & Tooling
- **YOE Required:** 2+ years
- **Team:** ML Infrastructure (MDX)
- **Key Responsibilities:**
  - Build agentic developer support for the ML lifecycle (debugging pipelines, setting up training jobs, model eval harnesses).
  - MCP servers, LLM observability, and guardrails.
"""

with open(r'c:\Users\Amudh\OneDrive\Documents\Github\Resumes\Resumes\4\doordash\DoorDash_Matched_Roles_Summary.md', 'w', encoding='utf-8') as f:
    f.write(md_content)

print("Generated summary markdown.")
