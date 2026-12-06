# Amudheswaran Sankaranarayanan
**Founding Software Engineer • Backend Engineering & Distributed Systems**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Founding Software Engineer with 4 years of experience building scalable backend microservices, resilient distributed systems, and high-throughput event streaming pipelines. Shipped production services for payroll, CRM, and ticketing at Blazeup.ai, developing CDC data replication from MongoDB into ClickHouse via Kafka and Flink, idempotent transactional outbox pipelines, and low-latency microservices in Go, Rust, and Python. Proven track record partnering directly with enterprise stakeholders during live POC evaluations to design, test, and ship production-ready architectures.

---

## Technical Skills
- **Languages & Backend:** Go, Rust, Python, TypeScript, Node.js, NestJS, Next.js, SQL, C++, Java
- **Distributed Systems & Data:** Apache Kafka, Apache Flink, Debezium CDC, ClickHouse, Redis, Postgres, MongoDB, Transactional Outbox, gRPC, REST APIs
- **Cloud, Infra & Telemetry:** Kubernetes (GKE), Docker, OpenTelemetry, Cloudflare Workers, Linux, CI/CD, OAuth2, Auth0
- **AI Infrastructure & Systems:** Model Context Protocol (MCP), System-1 Guardrails, SGLang, vLLM, Vector Search, LangGraph

---

## Professional Experience

### Terralogic Inc ([Blazeup.ai](https://blazeup.ai))
**Founding Software Engineer** | *Sep 2024 – Present*
- Shipped core backend microservices for payroll, CRM, ticketing, and SaaS connectors by engineering NestJS backends and Next.js interfaces, building request queuing and API batching pipelines to serve high-concurrency workloads.
- Decoupled heavy analytics from transactional MongoDB stores by streaming CDC change events into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop small-part fragmentation.
- Engineered an idempotent Kafka event wrapper with a transactional outbox and OpenTelemetry distributed tracing, establishing causation-ID propagation to debug asynchronous message pipelines and eliminate dropped events.
- Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries.
- Shielded payroll and ticketing APIs from frequent query surges by deploying Cloudflare Workers with CDN-first edge routing and Redis rate-limiting, absorbing webhook bursts and protecting origin endpoints.
- Engineered a modular connector SDK and REST API suite across SaaS platforms to expose structured service capabilities as Model Context Protocol (MCP) tools, backed by webhook-based asynchronous event processing.
- Hardened service harnesses by deploying a lightweight System-1 model as an inline guardrail layer, intercepting prompt injections and anomalous API sequences in under 15ms across multi-turn execution loops.
- Built a natural language analytics service using SQLAlchemy and Pydantic converting user questions into optimized ClickHouse SQL, auto-provisioning Materialized Views to accelerate dashboard aggregations.
- Built an automated evaluation pipeline to test system workflows against adversarial datasets, benchmarking security vulnerabilities to isolate unauthorized tool use, data exfiltration, and contract regressions.
- Routed parallel short-context tasks to vLLM while deploying SGLang with RadixAttention prefix caching for long agentic runs (e.g., workflow builder), cutting multi-turn TTFT by 65% over uncached prefill via tool-schema KV reuse.
- Secured enterprise security integrations across cloud gateways by deploying Auth0 challenge-verify handshakes, rate-limited token validation, and scoped JWTs to prevent unauthorized API access.
- Partnered directly with enterprise customer stakeholders during POC evaluations, prepping live product demos and shipping curated architectural changes that secured Blazeup's first enterprise contract.

### JerseySTEM
**Software Engineer** | *Feb 2024 – Sep 2024*
- Cut administrative toil by 50% by building an automated backend workflow using Python and LangGraph, transforming unstructured email requests into validated schemas and automated tracking tasks.
- Engineered asynchronous webhook ingestion pipelines with Pydantic validation contracts and LangGraph workflows, automating request routing and task dispatch across internal team modules.
- Streamlined operations for 150+ organization members by building a responsive internal portal using TypeScript, Next.js, and Node.js, providing role-based data retrieval and task synchronization.

### Deloitte
**Software Engineer** | *Sep 2020 – Oct 2021*
- Cut calculation runtimes by 2.5x by optimizing Azure Data Factory ETL pipelines and refactoring complex SQL stored procedures and aggregations across high-volume sales datasets.
- Automated enterprise ETL deployments by migrating legacy on-premise workloads to Azure Data Factory, establishing automated CI/CD pipelines via Azure DevOps to reduce deployment lead times.

---

## Technical Projects

**Siayn — Autonomous Agent Runtime & DAG Workflow Studio** (2026) [GitHub](https://github.com/AMX0013/Siayn)  
*Rust (Tokio, Axum), CDP, PostgreSQL (sqlx), System 1 Inference*
- Architected a multithreaded DAG workflow orchestrator in Rust using Tokio, Axum, and sqlx (PostgreSQL), implementing topological sort, DFS cycle rejection, and heartbeat state recovery across concurrent worker threads.
- Eliminated slow autoregressive round-trips by engineering a sandboxed CDP browser runtime in Rust paired with a local System-1 scoring engine, evaluating DOM action candidates in single-digit milliseconds.

**Distributed Fault-Tolerant Key-Value Store** — Go, gRPC, Protobuf, Raft Consensus (2023)
- Architected a distributed, fault-tolerant key-value store in Go implementing Raft consensus, leader election, log compaction, and gRPC routing pipelines to ensure linearizable consistency under network partitions.

**Deepfake Detection via Video Motion Amplification** — CUDA, CuPy, PyTorch (2023)
- Reached 72% detection accuracy on benchmark datasets by engineering a CUDA/CuPy motion-amplification pipeline for video frames, feeding amplified micro-expressions into an ensemble ResNeXt and Xception model in PyTorch.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY | *Feb 2024*  
**Relevant Coursework:** Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
