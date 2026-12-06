# Amudheswaran Sankaranarayanan
**Founding Software Engineer • Backend Engineering, AI Infrastructure & Security**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Founding Software Engineer with 4 years of experience building secure backend services, high-throughput telemetry ingestion pipelines, and AI agent infrastructure. Shipped scalable microservices across 10 product areas at Blazeup.ai, developing inline System-1 guardrails to intercept prompt injections, Kafka/Flink event streaming into ClickHouse, and high-performance distributed systems in Go, Rust, and Python. Proven track record partnering directly with enterprise clients during live POC evaluations to design, test, and ship production-ready solutions.

---

## Technical Skills
- **Languages & Backend:** Go, Rust, Python, TypeScript, Node.js, NestJS, Next.js, SQL, C++
- **AI Systems & Security:** Inline System-1 Guardrails, LLM Vulnerability Testing, Prompt Injection Defense, LangGraph, MCP, SGLang, Vector Search
- **Distributed Systems & Data:** Apache Kafka, Apache Flink, Debezium CDC, ClickHouse, Redis, Postgres, pgvector, Transactional Outbox
- **Cloud, Infra & Telemetry:** Kubernetes (GKE), Cloudflare Workers, OpenTelemetry, Docker, OAuth2, Auth0, Linux

---

## Professional Experience

### Terralogic Inc ([Blazeup.ai](https://blazeup.ai))
**Founding Software Engineer** | *Sep 2024 – Present*
- Hardened Blazey's agent harness by deploying a lightweight System-1 model as an inline guardrail layer, intercepting prompt injections and enforcing real-time policy detection across multi-turn tool hops.
- Built an automated evaluation pipeline to test agent workflows against adversarial datasets, benchmarking security vulnerabilities to isolate unauthorized tool use, data exfiltration, and behavioral drift.
- Shipped core platform microservices by engineering NestJS backends and Next.js v1 interfaces, building request queuing and API batching pipelines to transform and serve high-volume data to downstream agents.
- Partnered directly with enterprise customer stakeholders during POC evaluations, prepping live product demos and shipping curated architectural changes that secured Blazeup's first enterprise contract.
- Engineered a modular connector SDK and API suite across SaaS platforms to expose structured capabilities as Model Context Protocol (MCP) tools, backed by webhook-based asynchronous event processing for agent tool calling.
- Shielded payroll and ticketing APIs from frequent query surges by deploying Cloudflare Workers with CDN-first edge routing and Redis rate-limiting, absorbing webhook bursts and protecting origin endpoints.
- Prototyped a fast inline classifier trained on simulated adversarial telemetry to detect bad-actor agent behaviors and anomalous tool sequences, safeguarding downstream services in under 15ms.
- Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries.
- Secured enterprise security integrations across cloud gateways by deploying Auth0 challenge-verify handshakes, rate-limited token validation, and scoped JWTs to prevent unauthorized API access.
- Engineered an idempotent Kafka event wrapper with a transactional outbox and OpenTelemetry distributed tracing, establishing causation-ID propagation to debug asynchronous message pipelines and eliminate dropped events.
- Routed parallel short-context tasks to vLLM while deploying SGLang with RadixAttention prefix caching for long agentic runs (e.g., workflow builder), cutting multi-turn TTFT by 65% over uncached prefill via tool-schema KV reuse.
- Engineered a high-throughput data ingestion pipeline using Debezium, Kafka, and Apache Flink to stream heterogeneous enterprise telemetry into ClickHouse, preventing small-part table fragmentation.

### JerseySTEM
**Software Engineer** | *Feb 2024 – Sep 2024*
- Cut administrative toil by 50% by building an agentic workflow using Python, LangGraph, and LangChain, transforming unstructured email requests into validated schemas and automated tracking tasks.
- Extended the LLM orchestration layer to parse meeting audio transcripts with Pydantic schemas, extracting action items and verifying tool-call outputs against expected execution contracts.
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
- Eliminated slow autoregressive LLM round-trips by engineering a sandboxed CDP browser runtime in Rust paired with a local System-1 scoring engine, evaluating DOM action candidates in single-digit milliseconds.

**Deepfake Detection via Video Motion Amplification** — CUDA, CuPy, PyTorch (2023)
- Reached 72% detection accuracy on benchmark datasets by engineering a CUDA/CuPy motion-amplification pipeline for video frames, feeding amplified micro-expressions into an ensemble ResNeXt and Xception model in PyTorch.

**Distributed Fault-Tolerant Key-Value Store** — Go, gRPC, Protobuf, Raft Consensus (2023)
- Architected a distributed, fault-tolerant key-value store in Go implementing Raft consensus, leader election, log compaction, and gRPC routing pipelines to ensure linearizable consistency under network partitions.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY | *Feb 2024*  
**Relevant Coursework:** Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
