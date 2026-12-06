# Verification script for candidate bullets

bullets = [
    # Terralogic / Blazeup
    ("Terralogic B1", "B", "Architected complete enterprise AI solutions using LangGraph, FastAPI, and Azure OpenAI Service, incorporating dynamic reflection loops and multi-tenant vector memory to cut runtime LLM inference costs by 25%."),
    ("Terralogic B2", "A", "Engineered intuitive React and Next.js analytics dashboards connected to ClickHouse OLAP and MongoDB, giving enterprise client stakeholders self-service data visualization with sub-100ms query response times."),
    ("Terralogic B3", "C", "Secured Blazeup's first enterprise customer contract by designing bespoke CRM and ticketing solutions, delivering live technical demos and executive client walkthroughs to align complex integration requirements."),
    ("Terralogic B4", "A", "Mentored and paired with 4 junior developers and data analysts on schema versioning, API design, and React state management, establishing PR review standards that eliminated staging regressions across sprint cycles."),
    ("Terralogic B5", "B", "Built responsible AI evaluation and monitoring pipelines using golden query benchmarks and telemetry hooks, tracking tool-call accuracy and token latency to prevent production model hallucinations."),
    ("Terralogic B6", "A", "Developed secure cloud-native REST APIs and MCP connectors in NestJS and TypeScript for ServiceNow, Salesforce, and Jira, enforcing role-based access control and rate-limiting to protect partner webhooks."),
    ("Terralogic B7", "C", "Accelerated team engineering delivery by integrating Claude coding agents into daily development workflows across Git worktrees, cutting boilerplate implementation time for microservice connectors by 40%."),
    ("Terralogic B8", "B", "Deployed a real-time CDC pipeline using Debezium, Kafka, and Apache Flink to stream transactional MongoDB events into ClickHouse, tuning dual-batch sink windows to eliminate table part fragmentation."),
    ("Terralogic B9", "A", "Standardized distributed system reliability by engineering an idempotent Kafka wrapper with a Transactional Outbox and OpenTelemetry tracing, preventing duplicate event execution across microservices."),

    # JerseySTEM
    ("JerseySTEM B1", "B", "Built an automated AI ticket triage pipeline using Python, LangGraph, and FastAPI to parse inbound emails into structured Jira tasks, reducing administrative backlog by 50% for organizational leaders."),
    ("JerseySTEM B2", "A", "Engineered a responsive volunteer management portal using TypeScript, React, and Node.js, connecting front-end shift schedules to backend databases to streamline operations for 150+ active members."),

    # Deloitte
    ("Deloitte B1", "A", "Served as day-to-day technical contact for enterprise client stakeholders (AT&T), translating sales incentive compensation rules into optimized Azure Data Factory pipelines and accelerating SQL calculations by 2.5x."),
    ("Deloitte B2", "B", "Modernized legacy enterprise ETL workloads onto Azure Data Factory, establishing automated CI/CD release pipelines via Azure DevOps to eliminate scheduled maintenance downtime across distributed deployments."),
    ("Deloitte B3", "A", "Partnered with distributed delivery teams across US and offshore time zones to develop a Java microservice with Kafka and AWS SQS message queues, processing 50k+ sales events/min without data loss.")
]

banned_words = [
    "spearheaded", "orchestrated", "pioneered", "eradicated", "championed",
    "masterminded", "responsible for", "worked on", "helped", "assisted",
    "various", "leveraged", "utilized", "participated in", "tech lead",
    "world-class", "game-changing", "best-in-class", "rockstar", "visionary",
    "consultancy trap", "pip transfer", "offshore anti-pattern", "ship-break-fix"
]

print(f"{'ID':<15} | {'Pat':<3} | {'Len':<4} | {'Status':<10} | Bullet Preview")
print("-" * 80)
for bid, pat, text in bullets:
    length = len(text)
    if 180 <= length <= 270:
        status = "SWEET SPOT"
    elif 150 <= length <= 330:
        status = "ACCEPTABLE"
    else:
        status = f"LENGTH FAIL ({length})"

    found_banned = [w for w in banned_words if w in text.lower()]
    if found_banned:
        status = f"BANNED: {found_banned}"
    print(f"{bid:<15} | {pat:<3} | {length:<4} | {status:<10} | {text[:60]}...")

# Check pattern rotation (no 3 in a row identical)
print("\nChecking Pattern Rotations:")
for role_name, sub_bullets in [
    ("Terralogic", bullets[:9]),
    ("JerseySTEM", bullets[9:11]),
    ("Deloitte", bullets[11:])
]:
    pats = [b[1] for b in sub_bullets]
    print(f"{role_name} patterns: {' -> '.join(pats)}")
    has_three = any(pats[i] == pats[i+1] == pats[i+2] for i in range(len(pats)-2))
    print(f"  No 3 consecutive identical patterns: {not has_three}")
