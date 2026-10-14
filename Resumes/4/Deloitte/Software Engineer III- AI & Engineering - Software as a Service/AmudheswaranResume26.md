# Amudheswaran Sankaranarayanan
**Senior Software Engineer III • Full-Stack SaaS Platforms, Agentic AI Systems & Cloud Architecture • Deloitte Alum**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Hands-on Technical Leader and Senior Software Engineer III with 4 years of experience architecting scalable full-stack SaaS systems, production-grade agentic AI platforms, and cloud-native microservices across enterprise and consulting environments. Former Deloitte engineer with a proven track record delivering multi-agent orchestrations (LangGraph, LangChain, MCP, tool-calling agents, context memory management), resilient distributed event streaming pipelines (Kafka, Flink, AWS SQS), and secure API backbones (TypeScript, Python, Java Spring Boot, C#/.NET). Adept at guiding distributed delivery teams across time zones, mentoring engineers, conducting rigorous code reviews, enforcing Low-Level Designs (LLDs), and collaborating with cross-functional product stakeholders to deliver high-impact client solutions.

---

## Technical Skills
- **Agentic AI & Multi-Agent Systems:** LangGraph, LangChain, Semantic Kernel, Model Context Protocol (MCP), Tool-Calling Agents, Orchestrator-Agent Hierarchies, RAG Pipelines, Context & Memory Management, SGLang (RadixAttention), Pydantic, Guardrails
- **Languages & Full-Stack Frameworks:** Python (FastAPI), TypeScript, JavaScript, Java (Spring Boot), C#/.NET, Rust, Node.js, NestJS, React, Angular, Next.js, Go, C, SQL
- **Cloud, Containers & DevOps:** AWS (EKS, SQS, Lambda, CloudWatch, IAM), Azure, GCP, Docker, Kubernetes, CI/CD Pipelines, OpenTelemetry, Infrastructure as Code, Microservices Architecture, RESTful & Asynchronous APIs
- **Databases & Event Streaming:** Apache Kafka, Debezium (CDC), Apache Flink, ClickHouse (Columnar OLAP), PostgreSQL, MongoDB (NoSQL Persistence & Change Streams), Redis (Caching & Distributed Locks)
- **Technical Leadership & Delivery:** Architecture Reviews & LLDs, Mentorship & Code Reviews, Cross-Timezone Delivery Pods, Agile / Scrum, SAFe, Kanban, OWASP & Zero-Trust Security, Technical Debt Refactoring

---

## Professional Experience

### Stealth (Siayn)
**Founder & Principal Systems Engineer (Solo)** | *Sep 2026 – Present*  
*Sole creator and systems engineer building the full-stack platform end-to-end—spanning native Rust DAG scheduling, local ROCm GPU inference, activity-monitored workflow synthesis, and React visual studio.*
- Built the entire platform from scratch as solo engineer, architecting a multithreaded DAG orchestrator in Rust (Tokio, Axum) with topological sorting, DFS cycle rejection, and error routing to run user-monitored browser workflows.
- Preserved authenticated enterprise sessions across headless runs by engineering an autonomous multi-profile Playwright runtime in Rust, enforcing zero cookie leakage while capturing 60 FPS session GIF replays.
- Eliminated expensive autoregressive LLM calls during browser tasks by building a fast System 1 scoring engine running dual models warm in GPU VRAM, stabilizing intent triage latency under 200ms.
- Automated routine workflow creation by engineering a telemetry synthesis engine that compiles monitored user interactions into deterministic DAG blocks, enforcing dynamic variable bindings across execution steps.

### Terralogic Inc (Blazeup.ai)
**Software Engineer & Technical Lead** | *Sep 2025 – Present*  
*Directing full-stack SaaS platform architecture, real-time streaming engines, agent reflection layers, and engineering culture across core product lines.*
- Engineered a high-throughput Debezium-Kafka-Flink-ClickHouse CDC pipeline to absorb burst writes by expanding background_pool_size and widening dual-batch sink windows, eliminating explosive part fragmentation—the Achilles' heel of columnar stores—while unaligned checkpoints collapsed 11-minute lag to 400ms.
- Eliminated 8s+ OLTP connection starvation caused by complex multi-$lookup aggregations by decoupling analytics to ClickHouse via a graph query builder, restoring real-time dashboard fidelity at 45ms p99 latency.
- Hardened agent execution boundaries across 40+ microservices by architecting a dynamic NestJS spec reflector that exposes APIs as MCP tools, enforcing dual-identity RBAC—delegating user JWTs for synchronous actions while confining autonomous tasks to sandboxed bot_actor principals for zero-trust compliance.
- Built a modular ingestion pipeline with declarative schema-mapping adapters to replace bespoke one-off migration scripts, shrinking enterprise onboarding from 3 weeks of custom code to 2 days of configuration across 450k+ legacy records with dry-run reconciliation gates.
- Prevented cross-service cascading failures during employee lifecycle transitions by rejecting a brittle synchronous API mandate in favor of decoupled Kafka CDC streams, engineering an idempotent state ledger and superadmin telemetry views that guarantee zero orphaned payroll records.
- Audited false 94% ticket auto-resolve metrics across enterprise portals by correlating silent 24-hour timeout closures with customer hotline escalations, establishing verified device telemetry health heartbeats to eliminate premature closures.
- Standardized engineering rigor and mentored junior engineers across distributed delivery teams to eliminate regressions, leading architecture reviews, code reviews, and mandating explainable LLDs.
- Cut Time-to-First-Token (TTFT) by 65% and attained an 80%+ KV-cache hit rate by deploying Qwen 2.5 on SGLang with RadixAttention prefix caching on AWS EKS GPU node pools, eliminating redundant tool-schema re-ingestion across multi-turn agent hops.
- Combated "lost-in-the-middle" context drift in multi-turn support loops by building a dynamic sliding-window context compressor with Pydantic summarization, pruning verbose tool payloads to slash per-query LLM token costs by 25% while preserving immutable entity constraints.
- Deployed an OpenTelemetry Collector daemonset across Kubernetes node pools to unify structured pod logs, causation trace IDs, and container metrics into AWS CloudWatch, slashing mean-time-to-detection (MTTD) for async worker thread contention and database connection starvation.

### Terralogic Inc (Blazeup.ai)
**Founding Software Developer** | *Sep 2024 – Sep 2025*  
*Engineered foundational SaaS platform APIs (TypeScript, NestJS, Python), real-time audit event pipelines, and core product services from inception to production.*
- Eradicated cross-datastore dual-write gaps between MongoDB and Kafka by authoring a shared NestJS transactional outbox library, enforcing at-least-once delivery semantics and deterministic consumer deduplication across all state mutations.
- Architected an agentic text-to-dashboard engine using LangChain, Python, and Pydantic to translate natural language into ClickHouse analytical queries, creating self-service dynamic visualizations without developer intervention.
- Stopped overlapping shift timesheets by implementing an in-memory interval-scheduling algorithm that evaluates concurrent clock-in boundaries and optimistic version keys before committing to MongoDB NoSQL collections.
- Guaranteed SOC2-ready audit compliance across tenant mutations by engineering a MongoDB change-stream worker with durable Kafka publishing, establishing tamper-resistant event tracking and automated fallback alerting.

### JerseySTEM
**Software Engineer** | *Feb 2024 – Sep 2024*
- Developed a stateful LangGraph and FastAPI orchestration pipeline with streaming responses to automate volunteer ticket triage, creating zero-touch classification and automated routing for incoming organizational inquiries.
- Reduced volunteer screening time by 70% by building a candidate matching engine with Scikit-learn and PyTorch to score applicant resumes against role requirements, generating automated technical fit and experience rankings.

### Deloitte
**Software Engineer** | *Sep 2020 – Oct 2021*
- Accelerated e-commerce checkout throughput by decomposing monolithic legacy services into Java Spring Boot microservices and REST APIs, creating decoupled domain boundaries and clean service contracts.
- Integrated AWS SQS asynchronous message buffers and Dead Letter Queues to absorb flash-sale order traffic spikes, creating resilient event ingestion pipelines that handle 50,000+ transaction events per minute without throttling.

---

## Technical Projects
- **Low Latency Lock Free Ring Buffer** (C, Windows DLL): Eliminated kernel context-switching latency in inter-process communication by engineering a lock-free ring buffer in C that delivers deterministic sub-microsecond message queues.
- **Raft Distributed & Fault-Tolerant Key-Value Store** (Go, TCP/IP, Protobuf, gRPC): Architected a fault-tolerant key-value store in Go implementing the Raft consensus protocol to guarantee distributed consistency, preventing split-brain states via automated leader election and log compaction.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY *(Graduated Feb 2024)*  
*Relevant Coursework:* Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
