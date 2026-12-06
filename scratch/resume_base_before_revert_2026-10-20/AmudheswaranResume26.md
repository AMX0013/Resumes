# Amudheswaran Sankaranarayanan
**Software Developer • Distributed Systems & Agentic AI**  
+1 (716) 936-4552 | [amudheswaran.professional@gmail.com](mailto:amudheswaran.professional@gmail.com) | [LinkedIn](https://www.linkedin.com/in/amudheswaran/) | [GitHub](https://github.com/AMX0013)

---

## Professional Summary
Software Developer with 4 years of experience engineering agent harnesses, LangGraph workflow runtimes, and event-driven distributed systems on Kafka, Flink, and Debezium. Led engineering teams to establish foundational US payroll and connector architectures on NestJS and TypeScript, delegating modular agentic feature builds. Focused on OLTP-to-OLAP synchronization for near-real-time analytics and high-throughput data pipelines. Proficient in rapid multi-task context switching by running parallel multi-agent Claude Code sessions across Git worktrees to accelerate end-to-end delivery.

---

## Technical Skills
- **Languages:** Python, TypeScript (NestJS), Node.js, SQL, Rust, Go, C++
- **AI & Agents:** LangGraph, LangChain, FastAPI, Pydantic, Model Context Protocol (MCP), agentic memory design, actor-critic reflection loops, context compaction, token budgeting, hybrid reranking, OpenRouter, Claude Code
- **Self-Hosted Open-Weight Models & ML:** vLLM, SGLang (RadixAttention prefix caching), GKE GPU node pools, PyTorch, CUDA, CuPy
- **Distributed Systems & Data:** Apache Kafka, Apache Flink, Debezium, ClickHouse (Materialized Views), MongoDB (vector memory), PostgreSQL, Redis, Transactional Outbox, idempotency, two-phase commit, Raft, gRPC
- **Observability, Security & Payments:** OpenTelemetry, MLflow, GCP Cloud Monitoring, CausationId tracing, AuditTrail (SOC2 evidence), RBAC, OAuth2, JWT, Auth0 (TOTP MFA), Stripe API (webhooks, idempotency keys)
- **Cloud & Integrations:** Kubernetes (GKE), Docker, Azure Data Factory, Azure DevOps (CI/CD), ServiceNow, Salesforce, QuickBooks, Jira, Slack, Zendesk, Outlook 365, Google Workspace

---

## Professional Experience

### Stealth ([Siayn](https://github.com/AMX0013/Siayn))
**Founder & Principal Systems Engineer (Solo)** | *Sep 2026 – Present*
- Architected an asynchronous DAG workflow orchestrator in Rust using Tokio and Axum, implementing topological sort, DFS cycle detection, and exponential backoff retry state machines to execute fault-tolerant browser automation pipelines.
- Engineered an autonomous multi-profile browser runtime in Rust interfacing with the Chrome DevTools Protocol (CDP), isolating authenticated storage states and cookie jars across concurrent worker threads with 60 FPS visual execution traces.
- Built a dual-model System-1 speculative scoring engine running warm in local GPU VRAM to evaluate DOM action candidates, replacing autoregressive LLM round-trips with zero-shot semantic intent routing to stabilize triage latency under 200ms.
- Engineered a telemetry synthesis compiler that parses captured DOM interaction streams into deterministic AST workflow blocks, enforcing dynamic variable parameterization and JSON Schema contracts across multistep execution graphs.

### Terralogic Inc ([Blazeup.ai](https://blazeup.ai))
**Software Developer** | *Sep 2024 – Present*  
*Directing core platform architecture, agentic AI systems, event streaming pipelines, and client consulting workstreams.*
- **Voice AI Agents & Telephony Workflows (Vapi, Webhooks, MCP):** Engineered real-time voice AI agents and telephony workflows by first building low-latency token streaming for chat responses, then integrating Vapi via inbound webhook receivers and outbound automated dispatch endpoints; designed a stateless yet session-scoped architecture preserving multi-turn call context, equipping the agent harness with procedural API knowledge via an MCP server to retrieve data, reason over operational options, and execute actions aligned with configurable operating policies.
- **Automated Regression Analysis & Live Trace RCA Engine (Cisco Engagement):** Engineered an automated triage workflow engine initially built to parse outputs from handwritten regression test suites to analyze failures and auto-generate backlog tickets; subsequently adapted the system to run in production atop live distributed traces and observability platforms, leveraging MCP to pull trace spans for Root Cause Analysis (RCA) and trigger interactive Slack alerts with automated GitHub code rollbacks.
- **EdTech Monolith Modernization (Singapore Engagement):** Overhauled legacy administrative backends into .NET Core REST APIs for a Singapore EdTech client, pairing with a React single-page portal and a LangGraph document-intake agent to automate student enrollment and eliminate slow query timeouts across campus operations.
- Architected Blazey, a multi-step agent harness on LangGraph and FastAPI integrated with OpenRouter models, with actor-critic reflection loops, token-budgeted context selection, and multi-tenant MongoDB vector memory; RBAC guardrails enforce the requesting user's permissions on every agent action.
- Reduced frontier LLM token consumption by embedding a System 1 classifier in Blazey's agent loop for context compaction, tool identification, and data parsing, with LLM-based decisions kept for the calls that need them.
- Designed and built the workflow engine that orchestrates reusable routines across internal and external connector APIs, supporting simple and complex agentic branching with a resilient execution runtime.
- Architected the core SaaS backend on NestJS, TypeScript, Node.js, MongoDB, OAuth2, and dynamic modules; built US payroll flows with request queuing, API batching, and CheckHQ processing, fed by Kafka consumers for attendance, appraisals, and onboarding.
- Secured Blazeup's first enterprise customer contract with in-house CRM lead management, outreach automation, and ticketing modules modeled on Salesforce, HubSpot, Zendesk, and ServiceNow, demoed live in the sales process.
- Engineered a modular connector monolith with reusable SDKs and APIs for ServiceNow, Salesforce, QuickBooks, Jira, Slack, Zendesk, Outlook 365, Google Workspace, and Stripe, exposing each capability as MCP tools for agent tool calling, backed by webhook-based async event processing.
- Hardened agent execution boundaries across 40+ microservices by architecting a dynamic NestJS OpenAPI spec reflector that exposes APIs as Model Context Protocol (MCP) tools, enforcing dual-identity RBAC by delegating user JWTs for synchronous actions and sandboxed bot_actor credentials for async loops.
- Protected partner APIs from rate throttling with a Redis-backed leaky bucket per connector, validating tenant seat quotas and plan tiers through an administrative service to pace asynchronous worker consumption.
- Built a Python natural-language analytics agent with SQLAlchemy and Pydantic that turns user questions into ClickHouse SQL, auto-provisioning dashboard visualization schemas and Materialized Views in post-processing.
- Decoupled heavy analytical workloads from MongoDB to ClickHouse using CQRS architecture and a graph query builder, eliminating connection pool starvation caused by multi-stage $lookup queries to restore dashboard p99 read latencies to 45ms.
- Built a declarative ETL ingestion pipeline with schema-mapping adapters and dry-run reconciliation gates, replacing bespoke migration scripts to shrink enterprise onboarding from 3 weeks of manual coding to 2 days of configuration across 450k+ legacy database records.
- Prevented cross-service cascading failures during employee lifecycle transitions by engineering decoupled Kafka CDC event streams with an idempotent state ledger and deduplication keys, guaranteeing distributed data consistency and zero orphaned payroll records.
- Audited false 94% ticket auto-resolution rates across enterprise portals by correlating silent 24-hour timeout closures with customer escalation spikes, establishing verified device telemetry health heartbeats to eliminate premature closures.
- Led and mentored 5 cross-functional engineers on platform hygiene and API contract testing, mandating explainable Low-Level Design (LLD) RFCs and automated CI/CD staging validation gates that eliminated release regressions across core microservices.
- Prevented duplicate customer charges by building Stripe payment workflows with idempotency keys, idempotent webhook listeners, and transaction ledgers, validating consistency under network faults with a two-phase commit (prepare, commit, abort) simulation.
- Hardened platform access with RBAC and user group management, plus Auth0 TOTP MFA challenge-verify handshakes on financial accounts, validating rate-limited tokens to issue signed JWTs.
- Stopped duplicate event processing across microservices with an idempotent Kafka wrapper for producers and consumers, built on a transactional outbox and receipt logs, with OpenTelemetry and MLflow observability and GCP Cloud Monitoring alerts on failed processing.
- Benchmarked SGLang RadixAttention against vLLM prefix caching on GKE GPU node pools for multi-turn agent tool loops, then deployed prefix caching for shared tool-schema prompts, cutting model inference latency 65% across agentic developer tooling.
- Deployed a Change Data Capture pipeline with Debezium, Kafka, and Apache Flink that micro-batches MongoDB changes into large ClickHouse inserts for real-time analytics, avoiding small-part fragmentation and carrying end-to-end CausationIds for tracing.
- Built an in-app AuditTrail module in NestJS and MongoDB that captures granular mutation diffs across tickets, support teams, and invoices, powering audit screens and SOC2 evidence for traceable changes to business records.
- Prevented concurrent balance-update collisions on financial records with distributed Redis locks and optimistic version checks, rejecting stale writes so high-volume asynchronous transaction requests cannot overwrite each other.

### JerseySTEM
**Software Engineer** | *Feb 2024 – Sep 2024*
- Reduced manual administrative toil by 50% by building the first agentic workflow at JerseySTEM on LangGraph, FastAPI, and Pydantic, turning email requests into structured Jira tasks in place of manual inbox tracking.
- Extended the same LangGraph orchestration to meeting transcripts, extracting discussed action items with Pydantic-structured outputs into Jira tasks for post-meeting accountability.
- Streamlined volunteer operations for 150+ organization members with an employee ledger in TypeScript and Node.js, providing a personal portal that retrieves and displays each member's assigned tasks.
- Cut volunteer screening turnaround by 70% by engineering an NLP matching pipeline with PyTorch and Scikit-learn, using sentence embeddings and cosine similarity scoring to rank applicant resumes against structured role criteria.

### Brani
**Software Developer** | *Oct 2021 – Aug 2022*
- Decomposed a monolithic checkout system into Java Spring Boot microservices using Domain-Driven Design (DDD) bounded contexts, establishing independent Dockerized deployment pipelines and versioned OpenAPI REST contracts.
- Absorbed flash-sale order traffic surges by implementing AWS SQS message queues with Dead Letter Queues (DLQ) for poison-pill isolation, buffering asynchronous event ingestion to process 50k+ transactions/min without throttling.

### Deloitte
**Software Engineer** | *Sep 2020 – Oct 2021*
- Accelerated Incentive Management System SQL calculations 2.5x by optimizing Azure Data Factory ETL pipelines and refactoring complex stored procedures and aggregations for high-volume enterprise sales datasets.
- Migrated on-premise ETL workloads onto Azure Data Factory, implementing CI/CD pipelines via Azure DevOps to reduce deployment lead time across enterprise ETL releases.
- Engineered a high-throughput Java microservice consuming Kafka event streams and AWS SQS message buffers with Dead Letter Queues, processing 50k+ sales events/min without message loss.

### Brani (Financial Systems)
**Software Developer** | *Aug 2019 – Sep 2020*
- Architected 15+ Java Spring Boot microservices with Spring Data JPA and Spring Security, implementing ACID transaction boundaries and immutable audit trail logging to automate double-entry financial ledger reconciliation.

---

## Technical Projects

**Siayn — Cloud-Native Agent Runtime & Local Inference Engine** (Rust, CDP, Local Inference; 2026) [GitHub](https://github.com/AMX0013/Siayn)
- Engineered a cloud-native agent runtime in Rust with DAG workflow orchestration, sandboxed browser automation via CDP, and local model inference for offline, privacy-first tool execution, plus learning from user behavior.

**Low Latency Lock Free Ring Buffer** (C, Windows DLL; Summer '24)
- Implemented a lock-free ring buffer in C for inter-process communication where nanosecond-level context switches are prohibitive; profiled cache performance and released the utility as an open-source Windows DLL.

**GenAI Powered Auto Salesman** (Python, LangChain, LangGraph, Streamlit, FastAPI, PostgreSQL; Summer '24)
- Crafted a modular LangChain/LangGraph agent that plugs into any SQL schema, dynamically generating audio/text sales flows and trimming response latency for inbound leads.
- Delivered a Streamlit + FastAPI front end with observability hooks, boosting user engagement and accelerating workflow handoffs for the founding team.

**Authentication Server in Rust** (Tokio, Rust, Warp, JWT; Summer '24)
- Engineered a Rust/Tokio/Warp authentication service with JWT, IAM, and structured logging to highlight memory-safe systems programming and systematic debugging of auth flows.

**Raft Distributed & Fault-tolerant Key-Value Store** (Go, TCP/IP, Protobuf, gRPC, UNIX WSL; Spring '23)
- Architected a networked, fault-tolerant KV store implementing leader election, log replication, and snapshot recovery via the Raft consensus algorithm to validate large-scale system design expertise.

**Kademlia's Distributed Hash Table** (Go, UDP, Protobuf, gRPC, UNIX; Spring '23)
- Built a peer-to-peer DHT over UDP with gRPC, demonstrating distributed routing-table optimization and low-level networking proficiency.

**Deep Reinforcement Learning Algorithms** (PyTorch, OpenAI Gym; Spring '23)
- Recreated DQN, DDQN, Deep SARSA, PPO, and A3C agents in PyTorch as part of UB's CSE 574 course, benchmarking policy stability and convergence across OpenAI Gym environments to evaluate sample efficiency.

**Deepfake Detection via Video Motion Amplification** (C++, CUDA, Python, PyTorch, CuPy; Spring '23)
- Reached 72% detection accuracy on benchmark deepfake datasets with a CUDA/CuPy motion-amplification pipeline for video frames, feeding amplified micro-expressions into an ensemble ResNeXt and Xception model in PyTorch, with explainable cues for QA teams.

---

## Education
**Master of Science in Computer Science** — University at Buffalo, SUNY *(Graduated Feb 2024)*
*Relevant Coursework:* Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.
