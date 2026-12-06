import re

bullets = [
    # Terralogic Inc (Blazeup.ai)
    # [1] Pattern B - Built/Engineered
    ("B", "Built Blazey, an enterprise multi-agent harness on LangGraph and FastAPI with reflection loops, dynamic agentic branching, and MongoDB vector memory, enforcing RBAC permissions across multi-step execution loops."),
    
    # [2] Pattern A - Architected
    ("A", "Architected custom Model Context Protocol (MCP) servers and clients from scratch in Python and TypeScript, wrapping internal APIs and enterprise tools (ServiceNow, Jira, Salesforce) into secure, callable agent tools."),
    
    # [3] Pattern B - Automated (SCIM)
    ("B", "Automated enterprise account provisioning and access governance across SaaS connectors by engineering SCIM-based identity sync workflows, enforcing OAuth 2.0 token validation for zero-trust compliance."),
    
    # [4] Pattern C - Benchmarked (AWS vs GCP comparison)
    ("C", "Benchmarked agent workloads across cloud platforms, deploying FastAPI orchestrators on AWS EKS while routing inference to GCP GKE GPU pools, cutting compute costs by 22% compared to single-cloud baselines."),
    
    # [5] Pattern C - Cut TTFT / Inference
    ("C", "Cut Time-to-First-Token (TTFT) by 65% across multi-turn agent tool hops by deploying open models on SGLang and vLLM with RadixAttention prefix caching on GPU pools, eliminating redundant tool-schema ingestion."),
    
    # [6] Pattern B - Built (Evals)
    ("B", "Built an automated agent evaluation framework using LLM-as-a-judge benchmarks and golden scenario test suites, catching multi-step tool-misuse regressions to maintain 99.7% execution reliability."),
    
    # [7] Pattern A - Hardened (RBAC / MCP)
    ("A", "Hardened agent execution boundaries across 40+ microservices by architecting a dynamic spec reflector that exposes APIs as MCP tools, delegating user JWTs while confining autonomous tasks to sandboxed principals."),
    
    # [8] Pattern B - Decoupled (CDC / Flink / ClickHouse)
    ("B", "Decoupled heavy analytics from transactional stores by streaming CDC change events into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop part fragmentation."),
    
    # [9] Pattern C - Eliminated (Idempotency / Redis)
    ("C", "Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries."),
    
    # [10] Pattern B - Deployed (OpenTelemetry / AWS & GCP)
    ("B", "Deployed an OpenTelemetry Collector daemonset across Kubernetes node pools to unify structured pod logs, trace IDs, and container metrics into AWS CloudWatch and GCP Cloud Monitoring, slashing MTTD on worker contention."),
    
    # [11] Pattern B - Built (Analytics Agent)
    ("B", "Built a natural language analytics agent using SQLAlchemy and Pydantic converting user questions into optimized ClickHouse SQL, auto-provisioning Materialized Views to accelerate dashboard aggregations."),
    
    # [12] Pattern A - Partnered (Business engagement / POC)
    ("A", "Partnered directly with business leadership during live POC evaluations to identify operational friction, translating complex administrative workflows into agentic architectures that secured Blazeup's first enterprise contract."),

    # JerseySTEM
    # [13] Pattern C - Cut toil (LangGraph / Jira)
    ("C", "Cut administrative toil by 50% by building an automated backend workflow using Python and LangGraph, transforming unstructured email requests into validated schemas and automated tracking tasks."),
    
    # [14] Pattern A - Engineered (Webhooks / Pydantic)
    ("A", "Engineered asynchronous webhook ingestion pipelines with Pydantic validation contracts and LangGraph workflows, automating request routing and task dispatch across internal team modules."),
    
    # [15] Pattern B - Streamlined (Portal / RBAC)
    ("B", "Streamlined operations for 150+ organization members by building a responsive internal portal using TypeScript, Next.js, and Node.js, providing role-based data retrieval and task synchronization."),

    # Deloitte
    # [16] Pattern C - Cut calculation runtimes (ETL / SQL)
    ("C", "Cut calculation runtimes by 2.5x by optimizing Azure Data Factory ETL pipelines and refactoring complex SQL stored procedures and aggregations across high-volume sales datasets."),
    
    # [17] Pattern A - Automated (CI/CD)
    ("A", "Automated enterprise ETL deployments by migrating legacy on-premise workloads to Azure Data Factory, establishing automated CI/CD pipelines via Azure DevOps to reduce deployment lead times."),

    # Technical Projects (Siayn)
    # [18] Pattern B - Architected (Rust DAG)
    ("B", "Architected a multithreaded DAG workflow orchestrator in Rust using Tokio, Axum, and sqlx (PostgreSQL), implementing topological sort, DFS cycle rejection, and heartbeat state recovery across concurrent worker threads."),
    
    # [19] Pattern C - Eliminated (CDP / System-1)
    ("C", "Eliminated slow autoregressive round-trips by engineering a sandboxed CDP browser runtime in Rust paired with a local System-1 scoring engine, evaluating DOM action candidates in single-digit milliseconds."),

    # Raft KV Store
    # [20] Pattern B - Architected (Go / Raft)
    ("B", "Architected a distributed, fault-tolerant key-value store in Go implementing Raft consensus, leader election, log compaction, and gRPC routing pipelines to ensure linearizable consistency under network partitions.")
]

banned_words = ["responsible for", "worked on", "helped", "assisted", "various", "leveraged", "utilized", "participated in"]
poison_tropes = ["tech lead", "consultancy trap", "pip transfer", "offshore anti-pattern", "ship-break-fix chaos", "tactical ui degradation", "phantom solves"]

print(f"Total bullets: {len(bullets)}")
for i, (pat, text) in enumerate(bullets, 1):
    l = len(text)
    status = "OK" if 150 <= l <= 330 else "WARN LENGTH"
    
    # check banned
    found_banned = [w for w in banned_words if w in text.lower()]
    found_poison = [w for w in poison_tropes if w in text.lower()]
    
    issues = []
    if status != "OK": issues.append(f"Len={l}")
    if found_banned: issues.append(f"Banned: {found_banned}")
    if found_poison: issues.append(f"Poison: {found_poison}")
    
    res = "PASSED" if not issues else "FAILED: " + ", ".join(issues)
    print(f"[{i:02d}] [{pat}] ({l:3d} chars) -> {res}")
    print(f"     \"{text}\"")

# Pattern distribution
patterns = [p for p, _ in bullets]
print("\nPattern sequence:", "".join(patterns))
# Check for >= 3 same in a row
max_repeat = 1
cur_repeat = 1
for i in range(1, len(patterns)):
    if patterns[i] == patterns[i-1]:
        cur_repeat += 1
        max_repeat = max(max_repeat, cur_repeat)
    else:
        cur_repeat = 1
print(f"Max repeated pattern in a row: {max_repeat} (must be < 3)")
