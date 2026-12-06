import sys
sys.path.append("scripts")
from lint_bullets import guess_pattern, audit_bullet

bullets = [
    # Blazeup.ai
    "Engineered multi-agent harnesses by prototyping across Google Agent Development Kit, Claude SDK, and AutoGen before standardizing on LangGraph and Pydantic Python, implementing specialist agents with semantic memory and personal agents with episodic memory.", # A
    "Designed the Model Context Protocol foundation using FastMCP in Python to expose internal microservice REST APIs as procedural memory tools, enforcing authorized access control boundaries.", # B
    "Architected the Connectors platform in TypeScript for third-party SaaS apps, managing SCIM user provisioning, credential rotation, and API access securely via Redis rate and seat limits.", # B
    "Built the 0-to-1 visual workflow builder and execution runtime in Python and TypeScript, leveraging Temporal durable state machines and worker heartbeats to guarantee crash-resilient multi-step execution.", # B
    "Engineered the US payroll module in NestJS with CheckHQ API batching, building Kafka event adapters to consume asynchronous state mutations from onboarding, offboarding, expense, and attendance modules.", # B
    "Decoupled heavy analytical workloads by streaming MongoDB CDC mutations into ClickHouse via Debezium and Kafka, utilizing Apache Flink to buffer micro-writes into wide columnar batches and stop part fragmentation.", # A
    "Automated IT service ticket triage by engineering an autonomous Python agent that resolves incoming requests against organizational compliance policies stored in a hybrid Vector-Graph RAG store.", # A
    "Architected a high-concurrency messaging microservice in TypeScript with WebSocket and REST pub-sub to port historical Google Chat archives into Blazeup with schema mapping and message indexing.", # B
    "Cut dashboard query latency by building a natural language analytics agent using SQLAlchemy and Pydantic to convert user questions into ClickHouse SQL, auto-provisioning Materialized Views.", # C
    
    # JerseySTEM
    "Cut administrative triage toil by 50% by building a LangGraph automation pipeline in Python, parsing inbound emails and meeting transcripts into structured action items and auto-generating tickets in Jira.", # C
    "Built an internal volunteer management portal using TypeScript, Node.js, and REST APIs for 150+ members, delivering role-based member profiles, shift scheduling, and automated Jira task tracking.", # B
    
    # Deloitte
    "Accelerated sales incentive calculation speeds by 2.5x by refactoring complex SQL stored procedures and multi-stage aggregations on Azure Data Factory, establishing automated CI/CD release pipelines via Azure DevOps.", # A
    "Automated enterprise ETL deployments by migrating legacy on-premise workloads to Azure Data Factory, implementing automated CI/CD pipelines and JSON payload schemas to reduce enterprise deployment lead times." # A
]

patterns = []
for i, b in enumerate(bullets):
    pat, issues, l = audit_bullet(b, i)
    patterns.append(pat)
    print(f"[{i+1:02d}] [{pat}] ({l} chars) issues={issues}")

# Check rotations
rotation_errors = 0
for i in range(len(patterns) - 2):
    if patterns[i] == patterns[i+1] == patterns[i+2]:
        print(f"ROTATION ERROR at {i+1}: {patterns[i]} 3 times in a row")
        rotation_errors += 1
if rotation_errors == 0:
    print("ALL ROTATIONS PASSED!")
print(f"Pattern counts: {dict((p, patterns.count(p)) for p in set(patterns))}")
