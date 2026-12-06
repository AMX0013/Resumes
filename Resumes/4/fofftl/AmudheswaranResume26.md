# Amudheswaran Sankaranarayanan
**Software Engineer • Agentic AI & Distributed Systems • UB Alum**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Software Engineer with 4 years of experience architecting autonomous multi-agent harnesses, Go and TypeScript developer tooling, and distributed systems across AWS, Azure, and GCP. Shipped production agentic systems using LangGraph, FastMCP, and Pydantic Python, integrating with enterprise REST APIs, SCIM provisioning, and OpenAPI connectors. Proven success engineering Temporal durable workflows, Debezium-Kafka CDC pipelines to ClickHouse OLAP with zero part fragmentation, hybrid Vector-Graph RAG evaluation suites, and Raft consensus engines in Go.

---

## Technical Skills
- **Agentic AI & LLM Orchestration:** FastMCP, LangGraph, LangChain, Azure OpenAI, Vector-Graph RAG, Document Extraction, Azure AI Search, LLM Evals (LLM-as-a-Judge, Golden Datasets, Hallucination Gating)
- **Developer Tooling & Integration:** Go (Golang) & TypeScript CLIs, Plugin SDKs, Packaging (npm, Standalone Binaries), REST APIs, OpenAPI Specs, OAuth 2.0, SCIM Identity, Webhooks, SaaS Connectors
- **Backend Runtimes & Microservices:** Python (FastAPI, Pydantic, SQLAlchemy), TypeScript / Node.js (NestJS), Temporal Durable Execution, Raft Distributed Consensus, Dynamic Spec Reflection, Microservices
- **Distributed Systems & Cloud:** Apache Kafka, Flink, Debezium CDC, ClickHouse OLAP, PostgreSQL, MongoDB, Redis, Docker, Kubernetes (AKS/GKE), Azure Data Factory, Azure DevOps, GitHub Actions, OpenTelemetry

---

## Professional Experience

### Terralogic Inc ([Blazeup.ai](https://blazeup.ai))
**Founding Software Engineer (AI & Platform)** | *Sep 2024 – Sep 2026*
- Engineered an enterprise multi-agent harness across Google Agent Development Kit, Claude SDK, and AutoGen before standardizing on LangGraph and Pydantic Python, building specialist agents with semantic memory and personal agents with episodic memory.
- Designed the Model Context Protocol (MCP) foundation using FastMCP in Python to expose internal microservice APIs as procedural memory tools for Blazey, enforcing OpenAPI contracts and user JWT delegation.
- Architected the Connectors platform and SDK in TypeScript for third-party SaaS apps, managing SCIM user provisioning, credential rotation, and publishing connector REST APIs securely via Redis rate and seat limits.
- Built the visual workflow builder in Python and execution runtime backed by Temporal durable execution, dispatching task activities with deterministic replay and worker heartbeats to guarantee crash resilience.
- Engineered the US payroll microservice in TypeScript (NestJS) with CheckHQ API batching, building Kafka event-driven adapters to consume asynchronous state changes from onboarding, expense, and attendance modules.
- Decoupled heavy analytics from transactional stores by streaming MongoDB CDC mutations into ClickHouse via Debezium and Kafka, utilizing Apache Flink to buffer micro-writes into wide columnar batches and stop part fragmentation.
- Built an in-house ticket management module in TypeScript and an autonomous Python triage agent, using document extraction and hybrid Vector-Graph RAG to resolve service requests against compliance policies.
- Cut worker contention MTTD across microservices by deploying an OpenTelemetry Collector daemonset across Kubernetes node pools, unifying structured pod logs, trace causation IDs, and container metrics.
- Routed parallel short-context tasks to vLLM while deploying SGLang with RadixAttention prefix caching for long agentic runs (e.g., workflow builder), cutting multi-turn TTFT by 65% over uncached prefill via tool-schema KV reuse.
- Built an automated agent evaluation framework using LLM-as-a-judge benchmarks, golden scenario suites, and hallucination checks, catching multi-step tool-misuse regressions and schema drift across release cycles.
- Built a natural language analytics agent using SQLAlchemy and Pydantic converting user questions into optimized ClickHouse SQL, auto-provisioning Materialized Views to accelerate dashboard aggregations.
- Partnered directly with business leadership during live POC evaluations to translate complex administrative workflows into agentic architectures that secured Blazeup's first enterprise contract.

### JerseySTEM
**Software Engineer** | *Feb 2024 – Sep 2024*
- Cut administrative triage time by 50% by building a LangGraph automation pipeline in Python, parsing inbound emails and meeting transcripts into structured action items and auto-generating validated tracking tickets in Jira.
- Engineered asynchronous webhook ingestion pipelines with Pydantic validation contracts and LangGraph workflows, automating request routing and task dispatch across internal team modules.
- Built an internal volunteer management portal using TypeScript, Node.js, and Next.js to administer an organization roster of 150+ members, delivering role-based member profiles and personalized Jira task synchronization.

### Deloitte
**Software Engineer** | *Sep 2020 – Oct 2021*
- Accelerated sales compensation calculations 2.5x by refactoring complex SQL stored procedures and multi-stage aggregations on Azure Data Factory, establishing automated CI/CD release pipelines via Azure DevOps.
- Automated enterprise ETL deployments by migrating legacy on-premise workloads to Azure Data Factory, implementing automated CI/CD pipelines via Azure DevOps to reduce deployment lead times.

---

## Technical Projects

**Siayn — Autonomous Agent Runtime & DAG Workflow Studio** (2026) [GitHub](https://github.com/AMX0013/Siayn)  
*Rust (Tokio, Axum), PostgreSQL, CLI*
- Architected a multithreaded DAG workflow orchestrator in Rust using Tokio, Axum, and sqlx, implementing topological sorting, DFS cycle rejection, and persistent worker heartbeats to recover stalled execution states.
- Eliminated slow autoregressive round-trips by engineering a sandboxed CDP browser runtime in Rust paired with a local System-1 scoring engine, evaluating DOM action candidates in single-digit milliseconds.

**Distributed Fault-Tolerant Key-Value Store** (2023)  
*Go, gRPC, Protobuf, Raft Consensus*
- Architected a distributed key-value store and CLI in Go implementing the Raft consensus algorithm, leader election, log compaction, and snapshot recovery via gRPC to guarantee linearizable consistency under network partitions.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY | *Graduated Feb 2024*  
**Relevant Coursework:** Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
