# Behavioral & Systems Leadership Stories: Tailored for Lonza (MES / OT Systems & Production Software)

> **Target Role:** Software Developer — Global MES / OT Systems & Production Software  
> **Target Organization:** [Lonza](https://www.lonza.com) (Capsules & Health Ingredients Division, Greenwood, SC)  
> **Candidate:** Amudheswaran Sankaranarayanan (Senior Software Engineer, Blazeup.ai / Terralogic)  
> **Operational Context:** High-throughput 24/7 continuous 2-piece capsule manufacturing facility; high-concurrency SQL Server databases, .NET/C# services, real-time telemetry, 21 CFR Part 11 electronic records, and rotating on-call support.  
> **Format:** STAR (Situation, Task, Action, Result) with 100% first-person ("I") accountability, mechanical realism, exact technical levers, and direct Lonza plant-floor hooks.

---

## 🧭 Lonza Competency & Engineering Values Matrix

| Lonza Core Engineering Requirement | Target Value / Competency | Lived Experience & Mechanical Story Anchor | Key Operational Metric & Production Result |
| :--- | :--- | :--- | :--- |
| **1. SQL Server, Stored Procedures & ADF ETL Pipelines** | Database Scalability & Data Transformation | **Optimizing Azure Data Factory & T-SQL Stored Procedures at Deloitte** (Ingesting Materialized Views for Sales Incentive Engines) | Accelerated quarterly batch processing by 2.5x across 10M+ records; eliminated batch job lock contention |
| **2. 21 CFR Part 11 & Electronic Record Integrity** | Compliance, Auditability & Zero Data Loss | **Transactional Outbox & Causation IDs at Blazeup.ai** (Tamper-evident audit logging for state mutations) | 100% audit trail completeness; zero dropped event mutations across multi-service transactions |
| **3. Real-Time Telemetry & Batch Stream Ingestion** | High-Throughput Stream Processing | **CDC Streaming (Debezium + Kafka + Flink to ClickHouse)** with Unaligned Checkpoints | Maintained 400–800ms synchronization latency under 10x write bursts; eliminated columnar part fragmentation |
| **4. 24/7 On-Call Triage & Production Resilience** | Calm Incident Response & Root-Cause Triage | **Triaging Production Starvation & Lock Escalation** under peak operational traffic | Restored 99.99% availability; diagnosed thread/connection pool exhaustion in <15 minutes |
| **5. Concurrency Control & State Invariants** | Operational Rigor & Defect Prevention | **In-Memory Interval Scheduling & Optimistic Versioning (`__v`)** for Shift Records | 0 overlapping punches/timesheets across 10,000+ daily operational events; zero database row-locking deadlocks |
| **6. Enterprise MES & ERP Systems Integration** | Resilient System Integration | **Modular Enterprise SaaS/ERP Connectors** with Token-Bucket Rate Limiting & OAuth2 Lifecycles | Prevented 429 rate-limit throttling; unified data interchange across disparate operational systems |
| **7. Engineering Governance & Validation Lifecycle** | GxP Validation & Team Mentorship | **Mandating Low-Level Designs (LLDs) & Automated Contract Testing Suites** | Eliminated regression escapes prior to prod; standardized testing hygiene adopted across 14 platform engineers |

---

## Section 1: SQL Server, Stored Procedures & High-Volume ETL (Deloitte Ground Truth)

### Story 1.1: Ingesting Materialized Views via Azure Data Factory & Optimizing T-SQL Stored Procedures
- **Lonza Competency**: *Strong SQL skills, query optimization, indexing, and ETL processes for handling large volumes of manufacturing data.*
- **Plant Floor Analogy**: Just as a manufacturing plant aggregates raw sensor and machine readings into summarized batch lot records, enterprise financial engines must ingest raw transactional data without causing locking on operational reporting views.
- **STAR Narrative**:
  - **Situation**: At Deloitte, our enterprise client managed high-volume transaction datasets stored across complex Materialized Views (MVs). The quarterly incentive calculation pipeline—which calculated tiered commission payouts across thousands of sales personnel—was experiencing severe runtime degradation, taking over 14 hours to complete and frequently timing out due to lock contention and memory grant exhaustion.
  - **Task**: I was tasked with re-architecting the ETL pipeline in Azure Data Factory (ADF) and optimizing the underlying SQL Server stored procedures to clean, validate, and transform over 10 million transaction records within a strict 6-hour batch window.
  - **Action**:
    1. **ETL Orchestration in ADF**: Configured modular Azure Data Factory copy activities with partitioned data slices to extract transaction batches incrementally from the source Materialized Views without placing exclusive shared locks on the source tables.
    2. **Staging & Validation via Stored Procedures**: Authored modular T-SQL stored procedures in SQL Server to execute multi-stage data hygiene routines:
       - Validated transactional integrity (flagging null foreign keys, currency mismatches, and duplicate invoice IDs into an exception quarantine table).
       - Replaced cursor-based iterative row processing with set-based windowing functions (`ROW_NUMBER()`, `SUM() OVER(PARTITION BY...)`).
    3. **Indexing & Query Plan Tuning**: Inspected the SQL Server Execution Plans and identified severe index scans and spilled tempdb sorts. Replaced fragmented non-clustered indexes with covering indexes matching the exact `JOIN` and `WHERE` predicates of the incentive rules, and implemented partition switching for staging tables.
    4. **Incentive Calculation Engine**: Transformed the cleaned data through mathematical tiering stored procedures that computed exact payouts, updating the target ledger tables in batched transactions to minimize transaction log growth.
  - **Result**: Cut end-to-end quarterly ETL execution runtimes by 2.5x (from 14+ hours down to under 5.5 hours), completely eliminated batch timeout failures, and ensured 100% mathematical accuracy across 10M+ transaction records.
  - **Lonza Interview Hook**: *"In a 24/7 capsule plant, you cannot have batch tracking ETL jobs locking production tables. At Deloitte, I learned that high-scale data handling in SQL Server requires clean set-based stored procedures, disciplined index coverage, and partitioned staging in ADF to keep production systems unblocked."*

---

## Section 2: 21 CFR Part 11, Electronic Records & Transactional Outbox (Blazeup.ai)

### Story 2.1: Enforcing Tamper-Evident Audit Trails with Transactional Outbox & Database Causation IDs
- **Lonza Competency**: *Ensuring data accuracy and compliance with 21 CFR Part 11 (electronic records, signatures, and audit trails).*
- **Plant Floor Analogy**: In pharmaceutical manufacturing, if an action was not recorded with an immutable timestamp, user identity, and change reason, it legally never happened.
- **STAR Narrative**:
  - **Situation**: At Blazeup.ai, our enterprise platform handled payroll, employee lifecycles, and operational approvals. Our initial architecture relied on dual-writing mutations: the service first updated the operational database, and then fired an asynchronous notification to a messaging broker for compliance audit logging.
  - **Task**: During peak load, network blips caused secondary message publishes to fail silently, resulting in database state changes with missing audit records—a fatal flaw under regulatory compliance standards like 21 CFR Part 11 and SOC2. As Senior Engineer, I had to ensure absolute auditability and zero data loss.
  - **Action**:
    1. **Transactional Outbox Implementation**: Eliminated the dual-write anti-pattern by engineering a shared Transactional Outbox library. Whenever a state change occurred (e.g., a tax withholding change or an operational approval), the business record and the audit event were committed within the exact same atomic database transaction.
    2. **Audit Schema & Causation IDs**: Designed an immutable audit schema capturing the actor identity, cryptographic hash, before-and-after state snapshots, and W3C distributed tracing causation IDs.
    3. **Reliable Relaying**: Deployed a dedicated CDC change-stream worker that read the outbox commits and guaranteed at-least-once delivery to downstream audit ledgers, backed by consumer deduplication keys to eliminate duplicate entries.
  - **Result**: Achieved 100% audit log completeness with zero orphaned state transitions across hundreds of thousands of mutations, creating an air-tight, tamper-evident audit trail that passed external enterprise security and compliance audits without findings.
  - **Lonza Interview Hook**: *"To satisfy 21 CFR Part 11, audit logging cannot be an afterthought or a loose webhook. By binding the state change and the audit event to the exact same atomic transaction using the transactional outbox pattern, you guarantee that an operational change can never exist without its immutable audit record."*

---

## Section 3: High-Throughput Real-Time Telemetry & Batch Tracking (Blazeup.ai)

### Story 3.1: CDC Streaming (Debezium + Kafka + Flink to ClickHouse) Under Heavy Write Surges
- **Lonza Competency**: *Real-time monitoring, batch tracking, and handling large volumes of production data in a 24/7 manufacturing setting.*
- **Plant Floor Analogy**: Like continuous monitoring of capsule pin-bar temperatures, drying tunnel humidity, and capsule weight measurements streaming into plant SCADA/MES systems.
- **STAR Narrative**:
  - **Situation**: Operational users needed real-time visibility into high-volume event streams, but running analytical queries directly on our primary operational OLTP database caused CPU spikes to 95% and severe lock contention that degraded core transaction processing.
  - **Task**: Architect a real-time data replication pipeline to stream operational mutations into an analytical datastore with sub-second latency while completely isolating operational workloads.
  - **Action**:
    1. **Change Data Capture**: Deployed Debezium on Kafka Connect to stream change events directly from database transaction logs without running intrusive polling queries.
    2. **Stream Processing & Buffer Tuning**: Configured Apache Flink to consume the Kafka changelog, aggregate event windows, and buffer writes into ClickHouse.
    3. **Resolving Part-Throttle Bottlenecks**: During surge testing, ClickHouse began throwing `Too many parts in all data parts in table` errors due to high-frequency tiny inserts. I widened the dual-batch sink window in Flink and increased the ClickHouse `background_pool_size` to allow efficient background part merges.
    4. **Unaligned Checkpoints**: Enabled unaligned checkpoints in Flink to prevent backpressure from stalling upstream Kafka partitions during burst ingestion.
  - **Result**: Slashed end-to-end data replication lag from 11+ minutes down to 400–800ms, sustained 10x write spikes with zero event loss, and offloaded 100% of analytical reporting from the primary database.
  - **Lonza Interview Hook**: *"Whether you are streaming capsule dimension checks from machine vision cameras or transactional ERP events, columnar stores will choke if you hit them with unbuffered row-by-row inserts. Tuning ingestion windows and stream buffers ensures you get sub-second visibility without crashing the plant database."*

---

## Section 4: 24/7 Production On-Call & Incident Triage

### Story 4.1: Diagnosing Connection Pool Starvation and Lock Contention During an On-Call Escalation
- **Lonza Competency**: *Part of a 24/7 rotating on-call group; troubleshoot and resolve production issues promptly, minimizing downtime.*
- **Plant Floor Analogy**: When a physical capsule dipping machine halts at 2:00 AM, shift mechanics cannot afford developers spending hours guessing; they need methodical, data-driven isolation of the failure mode.
- **STAR Narrative**:
  - **Situation**: While on call for our core platform, a high-severity alert triggered at 1:45 AM: API error rates spiked to 48%, response latency breached 12 seconds, and multiple microservices were failing readiness probes.
  - **Task**: Triage the incident immediately, restore system availability, and identify the root cause without masking the underlying defect.
  - **Action**:
    1. **Immediate Triage & Isolation**: Joined the incident bridge, checked operational dashboards, and observed that CPU and memory on application pods were normal, but database active connection metrics were pinned at 100% capacity with massive thread wait queues.
    2. **Inspecting Wait Stats & Lock Hierarchy**: Rather than restarting services blindly (which would only cause connection floods on reboot), I inspected active database sessions and lock wait trees. Discovered that a batch reporting query had acquired an exclusive table lock on a shared operational table due to a missing index, causing all subsequent transactional writes to queue behind it until client connection pools starved.
    3. **Remediation**: Terminated the blocking batch session to immediately drain the connection pool backlog and restore API latency to normal within 8 minutes.
    4. **Permanent Hardening**: Introduced query timeout thresholds on all reporting sessions, tuned connection pool eviction timeouts, and deployed a covering non-clustered index in the next deployment window with automated regression tests.
  - **Result**: Restored full production availability within 8 minutes, maintained 99.99% monthly SLA, and authored a post-mortem runbook that prevented recurrence.
  - **Lonza Interview Hook**: *"When a 2:00 AM on-call alert sounds, restarting services is a trap that destroys forensics. By methodically reading wait stats and lock hierarchies, I pinpointed the exact blocking query in minutes and engineered systemic guards so the issue could never recur."*

---

## Section 5: Concurrency Control & State Invariants

### Story 5.1: In-Memory Interval Scheduling & Optimistic Concurrency (`__v`)
- **Lonza Competency**: *High-stakes production data accuracy; preventing overlapping shifts, batch tracking errors, and state collisions.*
- **Plant Floor Analogy**: Ensuring that two operators cannot assign conflicting lot numbers or overlapping machine time slots to the same capsule drying chamber.
- **STAR Narrative**:
  - **Situation**: In our workforce and time-tracking module, machine operators and employees registered over 10,000 daily clock-in/clock-out events. Due to network latency on floor mobile devices and concurrent edits by floor managers, overlapping time records were occasionally committed, corrupting downstream payroll calculations.
  - **Task**: Prevent overlapping temporal intervals without introducing pessimistic database table locks that would serialize requests and stall user logins during shift changeovers.
  - **Action**:
    1. **In-Memory Interval Scheduling**: Implemented an interval-scheduling algorithm that evaluates requested shift boundaries in memory against existing active intervals.
    2. **Optimistic Concurrency Control**: Attached atomic version keys (`__v` / timestamp tokens) to every record. If two concurrent requests attempted to modify the same employee's shift record simultaneously, the second transaction failed cleanly with a concurrency conflict exception rather than overwriting data.
    3. **Graceful Client Handling**: Configured the API client to catch concurrency exceptions and prompt the user with the refreshed state rather than corrupting the database.
  - **Result**: Completely eliminated overlapping record errors (0 incidents across 10,000+ daily punches) with zero database locking overhead, ensuring 100% data integrity for financial and compliance runs.
  - **Lonza Interview Hook**: *"Pessimistic locking kills throughput during shift changes when hundreds of workers interact with terminals simultaneously. Implementing in-memory interval checks paired with optimistic version validation guarantees mathematical consistency without sacrificing sub-second response times."*
