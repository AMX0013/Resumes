# LCM Base: Amudheswaran Sankaranarayanan

Verified story points only, grouped by existing product line. Source key: **cv.md** = `career-ops/cv.md`; **you** = your statements on 2026-10-20; **Q4** = the Q4 snapshot; **base** = `Resumes/4/base` `.md` (verified bullets only). The one-page HTML is built from this record. Nothing here is new: each line traces to one of those sources.

## Summary
Software Developer with 4 years of experience engineering agent platforms, voice and chat agents, event-driven distributed systems, and payments and payroll SaaS. Led engineering across 10 product areas of Blazeup.ai's employee platform, used by about 2,000 daily active users, with 17 engineers, owning US Payroll and the CDC analytics pipeline. Works in Python, TypeScript, NestJS, Kafka, PostgreSQL, and GKE, with parallel multi-agent Claude Code sessions across Git worktrees. *(you; cv.md; base)*

## Technical Skills
- **Languages:** Python, TypeScript (NestJS), Node.js, SQL, Go, Rust, C++ *(cv.md)*
- **AI & Agents:** LangGraph, LangChain, FastAPI, Pydantic, Model Context Protocol (MCP), tool calling, LLM-as-judge evaluation, vector memory, OpenRouter, Vapi voice agents, self-hosted vLLM and SGLang, PyTorch *(cv.md; you; base)*
- **Data & Messaging:** Apache Kafka, Apache Flink, Debezium, ClickHouse, MongoDB, PostgreSQL, Redis, Pub/Sub, Azure Data Factory *(cv.md; you)*
- **Cloud, Delivery & Observability:** GKE, IAM service accounts, VPC, load balancing, Vault (PII), CI/CD (GitHub to GKE, Azure DevOps), OpenTelemetry, GCP Cloud Monitoring, Auth0 (email OTP), OAuth2, JWT, RBAC, Stripe API *(cv.md; you)*

## Professional Experience

### Terralogic Inc (Blazeup.ai) | Software Developer | Sep 2024 – Present

**Agent platform (Blazey)**
- Architected Blazey, a multi-step agent harness on LangGraph, FastAPI, and OpenRouter models with actor-critic reflection loops, token-budgeted context, and multi-tenant MongoDB vector memory; RBAC guardrails check every agent action. *(cv.md; base)*
- Embedded a System 1 classifier for context compaction and data parsing alongside LLM decisions; routed parallel short tasks to vLLM and long agentic runs to SGLang with RadixAttention prefix caching, cutting TTFT by 65%. *(cv.md)*
- Evaluated agent runs with an LLM judge scored against expected outcomes, comparing each run's result with the expectation set for that workflow in the agent harness. *(you)*

**Voice agents (Vapi)**
- Built streaming chat responses, then Vapi voice agents: a webhook receives inbound calls and an endpoint places outbound calls from workflows; stateless with session-scoped context, and MCP-backed API knowledge so agents act within operating policy. *(you; cv.md)*

**Connector platform (third-party connectors)**
- Built a modular connector platform of SDKs and APIs for third-party connectors (ServiceNow, Salesforce, QuickBooks, Jira, Slack, Zendesk, Outlook 365, Google Workspace, Stripe), exposed as MCP tools, with webhook-based async processing; rate limits were part of the monetisation scheme. *(cv.md)*

**Payroll and HR SaaS core**
- Architected the core SaaS backend on NestJS, TypeScript, MongoDB, and OAuth2; built US payroll flows with request queuing, API batching, and CheckHQ processing, fed by Kafka consumers for attendance, appraisals, and onboarding. *(cv.md)*
- Built expense reimbursement where every item carries attachment proof and approved items flow into payroll, and modelled assets as a recursive type classifier with identifier, quantity, holder, location, and cost. *(you)*

**Event backbone and observability**
- Built a standardized idempotent Kafka wrapper for producers and consumers, with a transactional outbox, receipt logs, and an OpenTelemetry logger; a shared logging library and alarms feed GCP Cloud Monitoring alerts on failed processing. *(cv.md; you)*

**Payments and ledger**
- Built Stripe payment workflows with idempotency keys, idempotent webhook listeners, and transaction ledgers to prevent duplicate customer charges, validated under network faults with a two-phase commit simulation; Redis locks with optimistic version checks stop stale balance updates. *(cv.md)*

**Analytics platform**
- Avoided small-part fragmentation in ClickHouse by deploying Debezium, Kafka, and Apache Flink CDC that micro-batches MongoDB changes into large inserts; a natural-language analytics agent on SQLAlchemy and Pydantic generates ClickHouse SQL and auto-provisions dashboards and Materialized Views. *(cv.md)*

**CRM and ticketing**
- Built in-house CRM lead management, outreach automation, and Zendesk- and ServiceNow-style ticketing modules, demoed in the sales process for Blazeup's first enterprise customer. *(cv.md)*

**Platform delivery**
- Built the GitHub-to-GKE deploy path with IAM service accounts, a VPC layer, an allowlisted load balancer, Pub/Sub for async events, and Vault holding PII separate from environment secrets. *(you; Vault and the allowlist are as you described them; confirm the resource-group mapping before using it)*

### Software Engineer | JerseySTEM | Feb 2024 – Sep 2024
- Reduced manual administrative toil by 50% by building an agentic admin workflow on LangGraph, FastAPI, and Pydantic that turns emails and meeting transcripts into structured Jira tasks. *(cv.md; base)*
- Streamlined volunteer operations for 150+ organization members with an employee ledger in TypeScript and Node.js, and a personal portal showing each member's assigned tasks. *(cv.md)*

### Software Engineer | Deloitte | Sep 2020 – Oct 2021
- Accelerated Incentive Management System SQL calculations 2.5x by optimizing Azure Data Factory pipelines and refactoring stored procedures and aggregations for high-volume enterprise sales datasets. *(cv.md)*
- Migrated on-premise ETL workloads onto Azure Data Factory, implementing CI/CD pipelines via Azure DevOps to reduce deployment lead time across enterprise ETL releases. *(cv.md)*

## Technical Projects
- **Siayn** (Rust, CDP, local inference; 2026): Building a cloud-native agent runtime in Rust; DAG workflow orchestration, sandboxed browser automation via CDP, and local model inference support offline, privacy-first tool execution. *(cv.md)*
- **GenAI Powered Auto Salesman** (Python, LangChain, LangGraph, Streamlit, FastAPI, PostgreSQL; Summer '24): Crafted a modular LangChain/LangGraph agent that plugs into any SQL schema, generating sales flows and trimming response latency for inbound leads, with a Streamlit and FastAPI front end. *(cv.md)*
- **Raft Distributed & Fault-tolerant Key-Value Store** (Go, gRPC, Protobuf; Spring '23): Implemented leader election, log replication, and snapshot recovery via the Raft consensus algorithm in a networked, fault-tolerant key-value store over gRPC and Protobuf. *(cv.md)*
- **Deepfake Detection via Video Motion Amplification** (CUDA, CuPy, PyTorch; 2023): Reached 72% detection accuracy on benchmark deepfake datasets by running CUDA/CuPy motion amplification on video frames and feeding the amplified micro-expressions into an ensemble ResNeXt and Xception model in PyTorch. *(cv.md)* — **dropped from the one-page HTML for space; kept here.**

## Education
**Master of Science in Computer Science**, University at Buffalo, SUNY (Feb 2024). Relevant coursework: Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.

---

## Coverage against the six JDs

| JD | Keywords and duties | Covered by | Gap |
| :--- | :--- | :--- | :--- |
| Qualtrics (Senior SWE, Unified Orchestration) | Go, TypeScript, Temporal, Kubernetes; backend ownership; project leadership; pipeline architecture; observability; LLM and ML evaluation; on-call and SEV | Go (Raft); TypeScript; Kubernetes (GKE); pipeline architecture (CDC, Kafka); observability; LLM-as-judge evaluation; leadership of 17 engineers | Temporal (we have a custom workflow engine, not Temporal); on-call and SEV not stated |
| Pump (Backend Engineer, SF) | Python, FastAPI, PostgreSQL, AWS, Docker, Kubernetes; CI/CD; code review; cloud cost; NoSQL; early-stage | Python, FastAPI, PostgreSQL, Kubernetes (GKE), CI/CD, early-stage (Blazeup's first customer), cost (65% latency cut only) | AWS; Docker (only in unverified lines); DynamoDB (swap to "NoSQL document store (MongoDB)" if you want the category term; DynamoDB stays out) |
| People-search startup (Founding-style AI engineer) | TypeScript, React, Next.js, Node.js, PostgreSQL; LLM agents; tool calling; search; recommendations; 0-to-1; voice AI | TypeScript, Node.js, PostgreSQL; agents and tool calling (MCP); NL query agent (search); voice AI (Vapi); 0-to-1 (first customer) | React and Next.js; recommendations |
| Coris (Backend Engineer, Palo Alto) | Stripe; webhooks; idempotent and PCI-safe; partner API; Postgres at scale; Celery; Sentry; circuit breakers; LLM structured extraction; SFTP feeds | Stripe and webhooks; idempotency; partner API rate limits; structured extraction (transcripts to Jira); aggregations (Materialized Views) | Celery; Sentry; circuit breakers; PCI; SFTP and batch files; "billions of rows" partitioning |
| Latent (Backend Engineer, healthcare AI) | TypeScript backend; Kafka; Temporal; PostgreSQL; Redis; Kubernetes; Helm; EHR integrations; prior authorization | TypeScript backend, Kafka, PostgreSQL, Redis, Kubernetes (GKE), async pipelines | Temporal; Helm; EHR, FHIR, and prior authorization |
| Kharon (Senior AI Engineer, NYC) | Python; LangChain and LangGraph; MCP; Agent SDK; Pydantic; SQLAlchemy and Alembic; PySpark, Polars, Pandas; MLflow and Sentry; RAG; memory; fine-tuning; Docker; AWS; GitHub Actions; eval harnesses; dashboards; sandboxes | Python; LangChain and LangGraph; MCP; Pydantic; SQLAlchemy; vector memory; evaluation (LLM judge); dashboards (analytics); sandboxed browser (Siayn) | Agent SDK; Alembic; PySpark, Polars, Pandas; fine-tuning (LoRA, QLoRA); AWS; Docker (unverified); GitHub Actions (CI tool to confirm); MLflow (extrapolated, confirm); RAG (vector memory only) |

**Across all six:** the largest gaps are fine-tuning, the non-GCP cloud (AWS), and the workflow-engine names (Temporal, Celery). None of these exists in the verified record, so none is claimed. Experience is about 4 years against the 3–15 years Pump asks for.

## Left out of this base (not verified)
These appear in the trove `.md` but not in `cv.md` or your statements, so they stay out of the LCM base:
- Stealth (Siayn) metrics: 60 FPS, latency under 200ms, and the Principal title.
- Cisco RCA, Singapore EdTech, and the Brani roles (Java Spring Boot, SQS, DLQ).
- 40+ microservices, the CQRS 45ms p99 claim, the 450k-record onboarding, the 94% audit, the 70% volunteer-screening figure, and "led 5 engineers."
- Deloitte's Java microservice and its 50k events per minute.
