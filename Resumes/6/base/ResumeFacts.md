# Resume Facts

**Source:** `Resumes/6/base/AmudheswaranResume26.md`, populated 2026-10-29.
**Scope:** Bare facts as the resume states them. No interpretation. Fact-checking against `career-ops/cv.md` is disabled for this folder; this file is the only fact store for interview prep.
**Markers:** `[confirm]` = the resume gives no detail (baseline, scope, or meaning) that an interviewer will ask for. User answers from interview prep are appended in a separate section at the bottom, labelled with the date they were stated.

---

## Summary and Education

- Total experience: 8 years (Professional Summary).
- Degree: Master of Science in Computer Science, University at Buffalo, SUNY.
- Coursework: Distributed Systems, Advanced Algorithms, Operating Systems, Database Systems.

## Stated Skills (listed, not tied to a bullet)

- Agentic AI: FastMCP, LangGraph, LangChain, Azure OpenAI, Vector-Graph RAG, Document Extraction, Azure AI Search, LLM Evals (LLM-as-a-Judge, Golden Datasets, Hallucination Gating).
- Developer tooling: Go (Golang) and Python CLIs, Plugin SDKs, packaging (npm, PyPI, standalone binaries), REST APIs, OpenAPI Specs, OAuth 2.0, SCIM Identity, Webhooks, SaaS Connectors. `[confirm]` No experience bullet mentions Go, a CLI, or plugin SDKs.
- Backend: Python (FastAPI, Django, Pydantic, SQLAlchemy), TypeScript (Node.js, Next.js), Temporal Durable Execution, Apache Airflow, Dynamic Spec Reflection. `[confirm]` "Dynamic Spec Reflection" is not explained anywhere in the resume.
- Distributed systems and cloud: Apache Kafka, Flink, Debezium CDC, ClickHouse OLAP, Linux cgroups v2 / PSI, PostgreSQL, MongoDB, Redis, Docker, Kubernetes (AKS/EKS/GKE), Azure Data Factory, AWS, OpenTelemetry.

---

## Terralogic Inc (Blazeup.ai)

**Founding Software Engineer (AI & Platform)** | Sep 2024 – Present

1. Built an enterprise multi-agent harness across Google Agent Development Kit, Claude SDK, and AutoGen, then standardized on LangGraph and Pydantic Python.
2. Specialist agents use semantic memory. Personal agents use episodic memory.
3. Designed the Model Context Protocol (MCP) foundation using FastMCP in Python.
4. The MCP layer exposes internal microservice APIs as procedural memory tools for Blazey.
5. The MCP layer enforces OpenAPI contracts and user JWT delegation.
6. Architected the Connectors platform and SDK in Python and FastAPI for third-party SaaS apps.
7. The Connectors platform manages SCIM user provisioning and credential rotation.
8. Connector REST APIs are published securely via Redis rate and seat limits.
9. Built the visual workflow builder in Python.
10. The workflow execution runtime is backed by Temporal durable execution.
11. Temporal dispatches task activities with deterministic replay and worker heartbeats.
12. Engineered the US payroll microservice in Python (FastAPI) with CheckHQ API batching.
13. Built Kafka event-driven adapters that consume async state changes from onboarding, expense, and attendance modules.
14. Streamed MongoDB CDC mutations into ClickHouse via Debezium and Kafka.
15. Apache Flink buffers micro-writes into wide columnar batches. `[confirm]` Batch size and flush interval are not stated.
16. The Flink buffering stops part fragmentation. Summary says "zero part fragmentation." `[confirm]` How "zero" was measured.
17. Built an in-house ticket management service in Python and FastAPI.
18. Built an autonomous triage agent that uses document extraction and hybrid Vector-Graph RAG to resolve service requests against compliance policies.
19. Deployed an OpenTelemetry Collector daemonset across Kubernetes node pools, unifying structured pod logs, trace causation IDs, and container metrics.
20. Cut "worker contention MTTD across microservices." `[confirm]` Term and before/after numbers are not stated.
21. Routed parallel short-context tasks to vLLM.
22. Deployed SGLang with RadixAttention prefix caching for long agentic runs (e.g., workflow builder).
23. Cut multi-turn TTFT by 65% over uncached prefill via tool-schema KV reuse. `[confirm]` Baseline, hardware, prompt length, and percentile are not stated.
24. Built an automated agent evaluation framework using LLM-as-a-judge benchmarks, golden scenario suites, and hallucination checks.
25. The evaluation framework caught multi-step tool-misuse regressions and schema drift across release cycles.
26. Built a natural language analytics agent using SQLAlchemy and Pydantic that converts questions into ClickHouse SQL.
27. The analytics agent auto-provisions Materialized Views to accelerate dashboard aggregations.
28. Partnered with business leadership during live POC evaluations to translate administrative workflows into agentic architectures.
29. The POC work secured Blazeup's first enterprise contract.

## JerseySTEM

**Software Engineer** | Feb 2024 – Sep 2024

1. Built a LangGraph automation pipeline in Python that parses inbound emails and meeting transcripts into structured action items.
2. The pipeline auto-generates validated tracking tickets in Jira.
3. Cut administrative triage time by 50%. `[confirm]` Baseline and measurement are not stated.
4. Engineered asynchronous webhook ingestion pipelines with Pydantic validation contracts and LangGraph workflows.
5. The webhook pipelines automate request routing and task dispatch across internal team modules.
6. Built an internal volunteer management portal using TypeScript, Node.js, and Next.js.
7. The portal administers an organization roster of 150+ members.
8. The portal delivers role-based member profiles and personalized Jira task synchronization.

## Stealth Product (43North Accelerator Pitch • UB HPC)

**Co-Founder** | Oct 2021 – Feb 2024

1. Architected an asynchronous DAG workflow engine in Python and FastAPI.
2. The DAG engine schedules distributed AI training loops and MLOps pipelines.
3. The DAG engine dispatches custom Docker containers with automated parameter sweeps and failure retries.
4. Built a predictive admission interceptor that estimates P99 peak working-set memory and CPU.
5. The admission interceptor eliminates head-of-line queue blocking and reclaims stranded cluster capacity.
6. The admission interceptor prevents kernel OOM kills. `[confirm]` Cluster size and job volume are not stated.
7. Implemented predictive backfill scheduling on UB's HPC cluster using quantile runtime models.
8. Backfill packs short training tasks into reservation gaps while large distributed jobs drain.
9. Engineered two-tier cgroups v2 memory limits and Linux PSI oversubscription controls.
10. The PSI controls evict low-priority batch workers before memory pressure stalls cluster nodes.
11. Built for the 43North accelerator pitch. `[confirm]` Whether it ran in production is not stated.

## Deloitte

**Software Engineer** | Sep 2020 – Oct 2021

1. Refactored complex SQL stored procedures and multi-stage aggregations on Azure Data Factory.
2. The refactor accelerated sales compensation calculations 2.5x.
3. Established automated CI/CD release pipelines via Azure DevOps.
4. Engineered self-managed Apache Airflow pipelines with custom Python DAGs for high-volume sales ETL.
5. The Airflow pipelines orchestrate dependency graphs and task retries across enterprise reporting datasets.

## Brani

**Software Developer** | Aug 2018 – Aug 2020

1. Decomposed a monolithic legacy checkout into Python Django services and REST APIs.
2. Configured AWS SQS asynchronous message buffers and Dead Letter Queues for flash-sale order traffic.
3. Resume states the event ingestion handles 50,000+ transaction events per minute without throttling. `[confirm]` Measured or designed; consumer count not stated.
4. Architected 15+ secure RESTful services in Python and Django to modernize legacy desktop systems.
5. Automated double-entry ledger reconciliation and compliant financial audit trails.
6. Resume states zero discrepancy in reconciliation. `[confirm]` Verification period and method not stated.

---

## User-Stated Facts (interview prep answers)

### UB HPC initiative (user-stated, 2026-10-29)

- Began as a master's applicant around fall 2020 for the fall 2021 MS program; admitted to UB.
- While reaching out for campus research assistantships, learned of a requirement to set up a mechanism that makes UB's HPC cluster accessible to all students.
- Before this, the cluster was used primarily by specific teams.
- Purpose: let each student run personal research and assignments on it.
- Enrolled with a close friend, who is the co-founder named in the resume.
- Paired with system administrators, who provided triage and support.
- Wrote a high-level design (HLD), then deep-dived into each component.
- Students submitted and tracked jobs through a web portal with a submit API.
- Team-owned capacity and student capacity were kept separate by partitions.
- A student job was kept from taking down a node by admission control on predicted memory.
- The hardest component to design was onboarding and access control.
- A student's UB account granted access to the cluster.
- Each student got a small, personal-sized allocation of compute.
- The allocation measure was GPU VRAM, inspired by Google Colab. `[confirm]` Exact method forgotten by user.
- Large models and training setups ran on a distributed setup that was virtualised. `[confirm]` Details forgotten by user.
- A student could create a project and allocate resources to it.
- Available resources were confined to one GPU category: NVIDIA Tesla cards from 2020.
- More resources than the allocation required approval from the project's professor.
- The approval flow and the upper-level access controls were built by the team. Stated as "built more on these fronts like approval flow and upper level, not the level below."
- Separate queues on shared nodes split the cluster between teams and students.
- The cgroups v2 limits and PSI eviction were part of the same cluster design.
