# Amudheswaran Sankaranarayanan
**Senior Backend Engineer • Distributed Systems, Event-Driven Financial Platforms & Cloud Architecture • UB Alum**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Senior Backend Engineer with 4 years of professional experience architecting high-throughput distributed systems, event-driven financial microservices, and cloud-native platforms. Proven track record processing real-time credit transactions, building idempotent state ledgers, eliminating dual-writes with shared Transactional Outbox libraries (Kafka, NestJS, TypeScript), and enforcing PCI-aligned zero-trust data security standards. Experienced collaborator across product, risk, compliance, and platform teams who drives technical decisions balancing scalability and urgency. Passionate builder and mentor dedicated to raising engineering rigor, test automation, and operational reliability across production microservices.

---

## Technical Skills
- **Distributed Systems & Event Streaming:** Apache Kafka, Event-Driven Microservices, Transactional Outbox, Idempotent Consumers, Debezium (Kafka Connect CDC), Apache Flink, Redis (Distributed Locks & Caching), CQRS
- **Backend Languages & Frameworks:** TypeScript, NestJS, Node.js, Go, Java (Spring Boot), Python (FastAPI), Rust, Stripe API, REST APIs, GraphQL, gRPC, SQL
- **Financial Data Security & Compliance:** PCI DSS Compliance, Auth0 MFA (TOTP), Sensitive Financial Data Protection, Idempotent Transaction Recording, Data Encryption, Dual-Identity RBAC, Zero-Trust Boundaries, PII Masking, SOC2 Audit Logging
- **Cloud Infrastructure & DevOps:** Kubernetes (AWS EKS), AWS (CloudWatch Logs & Metrics, SQS, Lambda, IAM), Docker, OpenTelemetry (Collector DaemonSets), CI/CD Automated Canaries, Prometheus, Grafana
- **Databases & Persistence:** PostgreSQL (ACID Transactions), MongoDB (NoSQL Persistence & Change Streams), ClickHouse (Columnar OLAP), SQLite, In-Memory Ring Buffers

---

## Professional Experience

### Stealth (Siayn)
**Founder & Principal Systems Engineer (Solo)** | *Sep 2026 – Present*  
*Sole creator and systems engineer building the full-stack platform end-to-end—spanning native Rust DAG scheduling, local ROCm GPU inference, activity-monitored workflow synthesis, and React visual studio.*
- Built an autonomous agent harness and DAG execution engine in Rust (Tokio, Axum) across distributed worker pipelines, implementing topological sorting and DFS cycle rejection to execute multi-step workflows with sub-millisecond dispatch.
- Preserved sensitive enterprise credentials across distributed browser environments by engineering an isolated multi-profile sandbox in Rust, enforcing zero credential leakage and encrypted state isolation.
- Eliminated expensive inference bottlenecks across execution pipelines by building a fast dual-model scoring engine in Python running warm in GPU VRAM, stabilizing intent routing latency under 150ms.
- Automated complex workflow synthesis across client services by engineering an agentic compiler in Python, compiling monitored user actions into deterministic execution blocks to eliminate runtime execution drift.

### Terralogic Inc (Blazeup.ai)
**Senior Backend Engineer** | *Sep 2024 – Present*  
*Leading backend platform architecture, event-driven transaction pipelines, zero-trust security boundaries, and engineering quality across core product services from inception to scale.*
- Engineered a high-throughput CDC pipeline using Kafka and Flink to batch writes into ClickHouse, eliminating table part fragmentation while absorbing high-volume transaction surges.
- Eliminated 8s+ OLTP connection pool starvation during peak transaction activity by decoupling heavy reporting queries to ClickHouse, restoring real-time backend API responsiveness to 45ms p99 latency.
- Hardened backend service boundaries across 40+ NestJS microservices by architecting dual-identity RBAC, enforcing zero-trust access controls that delegate user JWTs for synchronous actions while isolating automated background tasks to sandboxed principals.
- Built modular partner integration services with declarative schema-mapping adapters to ingest enterprise employer and HCM data, cutting partner onboarding from 3 weeks to 2 days across 450k+ financial records with dry-run reconciliation gates.
- Prevented cascading failures during real-time financial lifecycle events by replacing synchronous HTTP calls with decoupled Kafka event streams, engineering an idempotent state ledger that guarantees zero orphaned financial transaction records.
- Audited customer dispute escalations across payment gateways alongside risk and compliance teams by analyzing Kafka transaction timeout failures, engineering verified telemetry heartbeats to eliminate false status confirmations.
- Led and mentored 5 backend engineers on distributed systems hygiene and test automation, mandating explainable Low-Level Designs (LLDs) and live-fire staging runs that raised code quality and eliminated production regressions across services.
- Cut model inference latency by 65% across agentic developer tooling by deploying prefix caching on AWS EKS Kubernetes GPU node pools, eliminating redundant tool schema parsing to accelerate internal developer workflows.
- Hardened login security across 40+ NestJS microservices by architecting Auth0 MFA challenge-verify handshakes, validating rate-limited TOTP tokens to issue signed JWTs that protect sensitive financial accounts.
- Deployed an OpenTelemetry Collector daemonset across AWS EKS Kubernetes clusters to aggregate distributed traces, structured logs, and metrics into AWS CloudWatch, slashing MTTD for async worker thread contention and connection pool exhaustion.
- Eradicated cross-datastore dual-write inconsistencies between MongoDB and Kafka by authoring a shared NestJS transactional outbox library, enforcing at-least-once delivery semantics and deterministic deduplication across financial state mutations.
- Architected the core payments and billing platform across NestJS microservices by integrating the Stripe payment gateway with webhook listeners, enforcing idempotency keys and transaction recording to prevent duplicate charges.
- Stopped concurrent balance mutation race conditions by implementing distributed Redis locks and optimistic versioning on financial records, guaranteeing ACID consistency across high-volume asynchronous transaction requests.
- Guaranteed PCI-aligned and SOC2-ready audit compliance across all financial account mutations by engineering a MongoDB change-stream worker with durable Kafka publishing, establishing tamper-resistant event logging and alerting.

### JerseySTEM
**Software Engineer** | *Feb 2024 – Sep 2024*
- Built a lightweight volunteer HR management suite using TypeScript and Node.js to automate onboarding and shift records, eliminating manual spreadsheet coordination across 150+ organizational volunteers.
- Streamlined applicant evaluation pipelines across the HR suite by engineering an automated profile scoring service in TypeScript, cutting volunteer onboarding review time by 70% through automated qualification matching.

### Deloitte
**Software Engineer** | *Sep 2020 – Oct 2021*
- Accelerated incentive compensation calculations for AT&T sales data by engineering a Java microservice consuming Kafka event streams across ingestion pipelines, authoring stored procedures in an OLTP database to eliminate batch reconciliation lag.
- Integrated AWS SQS message buffers with Dead Letter Queues to absorb transaction spikes across AT&T sales pipelines, creating resilient event ingestion services that process 50,000+ sales events per minute without message loss.

---

## Technical Projects
- **Low Latency Lock Free Ring Buffer** (C, Windows DLL): Eliminated kernel context-switching latency in inter-process communication by engineering a lock-free ring buffer in C, delivering deterministic sub-microsecond message queuing for high-throughput concurrency.
- **Raft Distributed & Fault-Tolerant Key-Value Store** (Go, TCP/IP, Protobuf, gRPC): Architected a fault-tolerant distributed key-value store in Go implementing the Raft consensus protocol, guaranteeing data consistency and preventing split-brain states via automated leader election and log compaction.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY *(Graduated Feb 2024)*  
*Relevant Coursework:* Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
