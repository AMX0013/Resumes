# Amudheswaran Sankaranarayanan
**Senior Software Engineer • Agentic AI & Distributed Systems • UB Alum**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Senior Software Engineer with 8 years of experience architecting high-throughput distributed systems, autonomous multi-agent harnesses, and predictive batch computing platforms across AWS, Azure, and Linux HPC environments. Shipped production event streaming pipelines (Kafka, Debezium, Flink, ClickHouse) with zero part fragmentation, resilient microservices (Python FastAPI, Django), and secure agent execution harnesses (FastMCP, LangGraph, dual-identity RBAC). Proven success engineering Temporal durable workflows, closed-loop batch schedulers with Linux cgroups v2 / PSI controls, self-managed Apache Airflow Python DAGs, and hybrid Vector-Graph RAG evaluation suites.

---

## Technical Skills
- **Agentic AI & LLM Orchestration:** FastMCP, LangGraph, LangChain, Azure OpenAI, Vector-Graph RAG, Document Extraction, Azure AI Search, LLM Evals (LLM-as-a-Judge, Golden Datasets, Hallucination Gating)
- **Developer Tooling & Integration:** Go (Golang) & Python CLIs, Plugin SDKs, Packaging (npm, PyPI, Standalone Binaries), REST APIs, OpenAPI Specs, OAuth 2.0, SCIM Identity, Webhooks, SaaS Connectors
- **Backend Runtimes & Microservices:** Python (FastAPI, Django, Pydantic, SQLAlchemy), TypeScript (Node.js, Next.js), Temporal Durable Execution, Apache Airflow, Dynamic Spec Reflection
- **Distributed Systems & Cloud:** Apache Kafka, Flink, Debezium CDC, ClickHouse OLAP, Linux cgroups v2 / PSI, PostgreSQL, MongoDB, Redis, Docker, Kubernetes (AKS/EKS/GKE), Azure Data Factory, AWS, OpenTelemetry

---

## Professional Experience

### Terralogic Inc ([Blazeup.ai](https://blazeup.ai))
**Founding Software Engineer (AI & Platform)** | *Sep 2024 – Present*
- Engineered an enterprise multi-agent harness across Google Agent Development Kit, Claude SDK, and AutoGen before standardizing on LangGraph and Pydantic Python, building specialist agents with semantic memory and personal agents with episodic memory.
- Designed the Model Context Protocol (MCP) foundation using FastMCP in Python to expose internal microservice APIs as procedural memory tools for Blazey, enforcing OpenAPI contracts and user JWT delegation.
- Architected the Connectors platform and SDK in Python and FastAPI for third-party SaaS apps, managing SCIM user provisioning, credential rotation, and publishing connector REST APIs securely via Redis rate and seat limits.
- Built the visual workflow builder in Python and execution runtime backed by Temporal durable execution, dispatching task activities with deterministic replay and worker heartbeats to guarantee crash resilience.
- Engineered the US payroll microservice in Python (FastAPI) with CheckHQ API batching, building Kafka event-driven adapters to consume asynchronous state changes from onboarding, expense, and attendance modules.
- Decoupled heavy analytics from transactional stores by streaming MongoDB CDC mutations into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop part fragmentation.
- Built an in-house ticket management service in Python and FastAPI alongside an autonomous triage agent, using document extraction and hybrid Vector-Graph RAG to resolve service requests against compliance policies.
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

### Stealth Product ([43North Accelerator Pitch](https://43north.org/) • UB HPC)
**Co-Founder** | *Oct 2021 – Feb 2024*
- Architected an asynchronous DAG workflow engine in Python and FastAPI to schedule distributed AI training loops and MLOps pipelines, dispatching custom Docker containers with automated parameter sweeps and failure retries.
- Eliminated head-of-line queue blocking by engineering a predictive admission interceptor that estimates P99 peak working-set memory and CPU, reclaiming stranded cluster capacity while preventing kernel OOM kills.
- Accelerated batch throughput across UB's HPC cluster by implementing predictive backfill scheduling, using quantile runtime models to pack short training tasks into reservation gaps while large distributed jobs drained.
- Engineered two-tier cgroups v2 memory limits and Linux PSI oversubscription controls to evict low-priority batch workers before memory pressure stalled cluster nodes for our 43North accelerator pitch.

### Deloitte
**Software Engineer** | *Sep 2020 – Oct 2021*
- Accelerated sales compensation calculations 2.5x by refactoring complex SQL stored procedures and multi-stage aggregations on Azure Data Factory, establishing automated CI/CD release pipelines via Azure DevOps.
- Automated high-volume sales ETL ingestion by engineering self-managed Apache Airflow pipelines with custom Python DAGs, orchestrating dependency graphs and task retries across enterprise reporting datasets.

### Brani
**Software Developer** | *Aug 2018 – Aug 2020*
- Decomposed monolithic legacy checkout into Python Django services and REST APIs to decouple domain boundaries, creating independent deployment lifecycles and clean modular contracts.
- Buffered flash-sale order traffic spikes by configuring AWS SQS asynchronous message buffers and Dead Letter Queues, creating resilient event ingestion pipelines that handle 50,000+ transaction events per minute without throttling.
- Architected 15+ secure RESTful services in Python and Django to modernize legacy desktop systems, creating automated double-entry ledger reconciliation and compliant financial audit trails with zero discrepancy.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY  
**Relevant Coursework:** Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
