# Amudheswaran Sankaranarayanan
**Senior Backend & Systems Engineer • Rust, Distributed Systems & High-Throughput Runtimes**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Senior Backend and Systems Engineer with 4 years of experience architecting high-throughput distributed systems, concurrent async runtimes in Rust, and streaming event infrastructure. Creator of Siayn, a native Rust DAG orchestration runtime with topological scheduling, DFS cycle rejection, and crash-safe SQLite WAL persistence. Deep production track record building transactional outbox event pipelines, low-latency Kafka consumers, Redis optimistic locking, and sub-12ms inline System-1 guardrails in Rust. Proven expertise decoupling transactional OLTP stores into ClickHouse OLAP via Debezium CDC and Apache Flink, optimizing inference serving via prefix caching on GPU pools, and shipping resilient services for enterprise production workloads.

---

## Technical Skills
- **Languages & Core Systems:** Rust (Rust 2024, Tokio, Axum, Serde, sqlx, Rusqlite, Rayon), Python (asyncio, FastAPI, Pydantic), Go, C/C++, TypeScript, Node.js, SQL
- **Distributed Systems & Streaming:** Apache Kafka (rdkafka), Apache Flink, Debezium CDC, ClickHouse OLAP, Redis, Transactional Outbox, Idempotency Keys, Dead Letter Queues
- **Runtime, Concurrency & Storage:** DAG Workflow Orchestration, Topological Schedulers, DFS Cycle Detection, CDP Browser Control, SQLite WAL, PostgreSQL (sqlx, RLS), Raft Consensus
- **Cloud, Telemetry & Security:** Kubernetes (GKE), Docker, Cloudflare Workers, OpenTelemetry (tracing, metrics), Prometheus, Grafana, OAuth2, Auth0, SGLang, vLLM, Linux Systems

---

## Professional Experience

### Terralogic Inc ([Blazeup.ai](https://blazeup.ai))
**Founding Software Engineer** | *Sep 2024 – Present*
- Shipped core backend microservices for payroll, CRM, ticketing, and SaaS connectors by engineering NestJS backends and Next.js interfaces, building request queuing and API batching pipelines to serve high-concurrency workloads.
- Decoupled heavy analytics from transactional MongoDB stores by streaming CDC change events into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop small-part fragmentation.
- Engineered an idempotent Kafka event wrapper with a transactional outbox in Rust and OpenTelemetry tracing, establishing causation-ID propagation across async message pipelines to eliminate dropped events under worker restarts.
- Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger in Rust with Redis deduplication keys and webhook listeners, ensuring data consistency under asynchronous network retries.
- Shielded payroll and ticketing APIs from frequent query surges by deploying Cloudflare Workers with CDN-first edge routing and Redis rate-limiting, absorbing webhook bursts and protecting origin endpoints.
- Hardened Blazey service harnesses by deploying a lightweight System-1 model as an inline guardrail layer in Rust, intercepting prompt injections and anomalous tool sequences in under 12ms across multi-turn execution loops.
- Engineered a modular connector SDK and REST API suite across SaaS platforms to expose structured capabilities as Model Context Protocol (MCP) tools, backed by webhook-based asynchronous event processing.
- Accelerated analytical dashboard queries from 8s to under 100ms by deploying a natural language query service using SQLAlchemy and ClickHouse SQL, auto-provisioning Materialized Views to pre-aggregate high-frequency metrics.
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
*Rust (Tokio, Axum, Serde), sqlx (PostgreSQL), SQLite WAL, CDP*
- Architected a multithreaded DAG workflow orchestrator in Rust using Tokio, Axum, and sqlx (PostgreSQL), implementing topological sort, DFS cycle rejection, and worker heartbeat recovery across concurrent async task pools.
- Eliminated slow autoregressive LLM round-trips by engineering a sandboxed CDP browser runtime in Rust paired with an embedded System-1 scoring engine, evaluating DOM action candidates in single-digit milliseconds.
- Guaranteed crash-safe execution telemetry by engineering a zero-raw-file storage engine with SQLite WAL concurrency and automated ANSI PostgreSQL exports via sqlx, isolating concurrent reads from high-throughput writes.

**Distributed Fault-Tolerant Key-Value Store** (2023)  
*Go, gRPC, Protobuf, Raft Consensus*
- Protected data integrity across network partitions by engineering a distributed key-value store in Go implementing Raft consensus, automated leader election, log compaction, and gRPC routing pipelines.

**High-Throughput Authentication Server in Rust** (2024)  
*Rust (Tokio, Axum, Serde), JWT, OpenTelemetry*
- Engineered an asynchronous authentication server in Rust using Tokio and Axum, implementing sub-millisecond JWT cryptographic verification, token-bucket rate limiting, and structured OpenTelemetry span propagation.

**Low-Latency Lock-Free Ring Buffer** (2024)  
*C / Rust FFI, Windows DLL, Atomic Memory Barriers*
- Eliminated kernel context-switching latency for inter-process communication by implementing a single-producer single-consumer lock-free ring buffer in C with atomic memory barriers, achieving sub-microsecond message queuing.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY | *Feb 2024*  
**Relevant Coursework:** Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
