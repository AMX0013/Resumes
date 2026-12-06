import re

md_path = "career-ops/cv.md"
html_paths = [
    "Resumes/4/campfire/AmudheswaranResume26_Campfire.html",
    "Resumes/4/base/AmudheswaranResume26.html",
]

pairs = [
    (
        "Built Blazey, a multi-step agent harness on LangGraph and FastAPI with reflection loops, token budgeting, and multi-tenant MongoDB vector memory; an embedded System 1 model handles context compaction, tool identification, and data parsing, and agent actions run under the requesting user's RBAC permissions.",
        [
            "Built Blazey, a multi-step agent harness on LangGraph and FastAPI with reflection loops, token budgeting, and multi-tenant MongoDB vector memory, with agent actions run under the requesting user's RBAC permissions.",
            "Built an embedded System 1 classifier model in Blazey that handles context compaction, tool identification, and data parsing within the multi-step agent loop, alongside its LLM-based decisions.",
        ],
    ),
    (
        "Brought in the first enterprise customer by implementing in-house CRM lead management and outreach on a Salesforce/HubSpot model, alongside Zendesk and ServiceNow-inspired ticket management modules.",
        [
            "Built in-house CRM lead management and outreach modeled on Salesforce/HubSpot, plus Zendesk- and ServiceNow-style ticket modules, and demoed them in the sales demo that won the first enterprise customer.",
        ],
    ),
    (
        "Built the connectors modular monolith to house SDKs and APIs for ServiceNow, QuickBooks, Google Workspace, Salesforce, Zendesk, Outlook 365, Slack, Jira, and Stripe, with webhook-based async event processors, MCP tools, rate and seat limiting, and an administrative service for tenant plan offerings.",
        [
            "Built the connectors modular monolith with SDKs and APIs for ServiceNow, QuickBooks, Google Workspace, Salesforce, Zendesk, Outlook 365, Slack, Jira, and Stripe, exposed as MCP tools with webhook-based async event processing.",
            "Enforced per-connector rate limits with a Redis-backed leaky bucket, and per-tenant seat quotas checked against each tenant's plan through an administrative service.",
        ],
    ),
    (
        "Built a Python natural-language analytics agent with SQLAlchemy and Pydantic that converts queries into optimized ClickHouse SQL, with post-processing that auto-provisions visualization schemas and Materialized Views.",
        [
            "Built a Python natural-language analytics agent with SQLAlchemy and Pydantic that generates ClickHouse SQL from user queries, with post-processing that auto-provisions visualization schemas and Materialized Views.",
        ],
    ),
    (
        "Built the payment gateway on Stripe, with webhook listeners, idempotency keys, and transaction recording to prevent duplicate charges, and simulated a two-phase commit across distributed transactions.",
        [
            "Built the payment gateway on Stripe with webhook listeners, idempotency keys, and transaction recording to prevent duplicate charges, and designed a two-phase-commit simulation (prepare, commit, abort) to test payment and ledger consistency under failure.",
        ],
    ),
    (
        "Cut model inference latency by 65% across agentic developer tooling by deploying prefix caching on AWS EKS Kubernetes GPU node pools, eliminating redundant tool schema parsing to accelerate internal developer workflows.",
        [
            "Cut model inference latency by 65% across agentic developer tooling by deploying prefix caching on GKE GPU node pools, reusing computed state for shared tool-schema prompts.",
        ],
    ),
    (
        "Deployed a Change Data Capture pipeline with Debezium, Kafka, and Apache Flink for stream reshaping, achieving sub-second replication from MongoDB to ClickHouse with trace CausationIds.",
        [
            "Deployed a Change Data Capture pipeline with Debezium, Kafka, and Apache Flink that micro-batches MongoDB changes into large ClickHouse inserts to avoid small-part fragmentation, with trace CausationIds.",
        ],
    ),
    (
        "Stopped concurrent balance mutation race conditions by implementing distributed Redis locks and optimistic versioning on financial records, guaranteeing ACID consistency across high-volume asynchronous transaction requests.",
        [
            "Prevented concurrent balance updates on financial records with distributed Redis locks and optimistic version checks, rejecting stale writes so that high-volume asynchronous transaction requests cannot overwrite each other.",
        ],
    ),
    (
        "Guaranteed platform-wide auditability and SOC2 compliance across all business entities by engineering an in-app AuditTrail module in NestJS and MongoDB, capturing granular mutation diffs to power interactive audit screens for tickets, support teams, and invoices.",
        [
            "Built an in-app AuditTrail module in NestJS and MongoDB that captures granular mutation diffs across business entities to power audit screens for tickets, support teams, and invoices, supporting SOC2 evidence.",
        ],
    ),
    (
        "Designed a stateful AI Orchestration Layer utilizing a Python stack with LangGraph, FastAPI, and Pydantic to automate volunteer onboarding and ticket triage.",
        [
            "Designed a stateful AI Orchestration Layer utilizing a Python stack with LangGraph, FastAPI, and Pydantic to automate onboarding and ticket triage.",
        ],
    ),
    (
        "Built a lightweight volunteer HR management suite using TypeScript and Node.js to automate onboarding and shift records, eliminating manual spreadsheet coordination across 150+ organizational volunteers.",
        [
            "Built a lightweight HR management suite using TypeScript and Node.js to automate onboarding and shift records, eliminating manual spreadsheet coordination across 150+ people in the organization.",
        ],
    ),
]

skills_md = (
    "- **Languages:** Python, TypeScript (NestJS), Node.js, SQL, Rust\n"
    "- **AI & Agents:** Agentic Memory Design, LangGraph, FastAPI, Pydantic, Model Context Protocol (MCP), Reflection Loops, System 1 Classifier Models\n"
    "- **Distributed Systems:** Apache Kafka, Flink, Debezium, Idempotency, Transactional Outbox, OpenTelemetry, Two-Phase Commit (simulated)\n"
    "- **Infrastructure & Data:** Kubernetes (GKE), ClickHouse, MongoDB, Redis, Stripe API, OAuth2, Auth0, Azure Data Factory, Azure DevOps"
)

skills_html = (
    '<div class="skills-item">\n'
    '        <strong>Languages:</strong> Python, TypeScript (NestJS), Node.js, SQL, Rust\n'
    '      </div>\n'
    '      <div class="skills-item">\n'
    '        <strong>AI &amp; Agents:</strong> Agentic Memory Design, LangGraph, FastAPI, Pydantic, Model Context Protocol (MCP), Reflection Loops, System 1 Classifier Models\n'
    '      </div>\n'
    '      <div class="skills-item">\n'
    '        <strong>Distributed Systems:</strong> Apache Kafka, Flink, Debezium, Idempotency, Transactional Outbox, OpenTelemetry, Two-Phase Commit (simulated)\n'
    '      </div>\n'
    '      <div class="skills-item">\n'
    '        <strong>Infrastructure &amp; Data:</strong> Kubernetes (GKE), ClickHouse, MongoDB, Redis, Stripe API, OAuth2, Auth0, Azure Data Factory, Azure DevOps\n'
    '      </div>'
)


def apply_md(text):
    for old, news in pairs:
        assert text.count("- " + old) == 1, ("md", old[:60])
        text = text.replace("- " + old, "\n".join("- " + x for x in news))
    old_sum = "Software Developer with 4 years of experience"
    assert text.count(old_sum) == 1
    text = text.replace(old_sum, "Software Developer with 3+ years of experience")
    s = text.index("- **Languages:**")
    e = text.index("\n", text.index("- **Infrastructure & Data:**"))
    text = text[:s] + skills_md + text[e:]
    return text


def apply_html(text):
    for old, news in pairs:
        assert text.count("<li>" + old + "</li>") == 1, ("html", old[:60])
        text = text.replace(
            "<li>" + old + "</li>",
            "\n        ".join("<li>" + x + "</li>" for x in news),
        )
    old_sum = "Software Developer with 4 years of experience"
    assert text.count(old_sum) == 1
    text = text.replace(old_sum, "Software Developer with 3+ years of experience")
    pat = re.compile(r'(<div class="skills-block">)(.*?)(\n    </div>\n  </section>)', re.S)
    text, n = pat.subn(lambda m: m.group(1) + "\n      " + skills_html + m.group(3), text, count=1)
    assert n == 1, "skills block not found"
    return text


md = open(md_path, encoding="utf-8").read()
open(md_path, "w", encoding="utf-8").write(apply_md(md))
print("cv.md updated")
for p in html_paths:
    s = open(p, encoding="utf-8").read()
    open(p, "w", encoding="utf-8").write(apply_html(s))
    print("updated", p)
