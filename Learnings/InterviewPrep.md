# Interview Prep: Questions from the Resume

**Source resume:** `Resumes/6/base/AmudheswaranResume26.md`
**Facts subset:** `Resumes/6/base/ResumeFacts.md` (the only fact store for this prep; not checked against `career-ops/cv.md`)
**Created:** 2026-10-29

**How to use:** Answer each question in the `Answer:` line, or in chat. The `Probe:` line is the follow-up an interviewer is likely to ask. Where a question depends on a `[confirm]` fact, answer that fact first.

---

## 1. Career Arc and Ownership

### 1.1 Walk me through the move from co-founder to employee roles.
- **Probe:** What ended the Stealth Product in Feb 2024, and what was the outcome of the 43North pitch?
- **Answer:**

### 1.2 At the Stealth Product, what did you personally build, and how big was the team?
- **Probe:** Which of the four HPC/DAG components would you hand over to a new engineer, and why?
- **Answer:**

### 1.3 You are the "Founding Software Engineer" at Terralogic. How many engineers were there when you joined?
- **Probe:** Which parts did you own alone, and which did you share?
- **Answer:**

### 1.4 You say you "secured Blazeup's first enterprise contract." What did you build or demo in the POC, and what did the customer decide?
- **Probe:** What objection did the customer raise, and how did the architecture answer it?
- **Answer:**

---

## 2. Terralogic: Agent Harness and MCP

### 2.1 Why did the harness move from Google ADK, Claude SDK, and AutoGen to LangGraph with Pydantic? What specifically failed?
- **Probe:** What would you check before choosing a framework today?
- **Answer:**

### 2.2 Explain semantic memory versus episodic memory in your agents. How is each written, stored, and retrieved?
- **Probe:** What happens when episodic memory conflicts with newer facts?
- **Answer:**

### 2.3 What is the difference between MCP tools, resources, and prompts? Which did you use for the FastMCP server, and over which transport?
- **Probe:** Why did you choose that transport, and what breaks with the other one?
- **Answer:**

### 2.4 Agents act with a user's JWT. How does a tool call respect the user's permissions? What stops the agent from calling an endpoint the user cannot access?
- **Probe:** Where is the check enforced: the MCP layer, the microservice, or both? What is "dual-identity RBAC" in your summary, and who are the two identities?
- **Answer:**

### 2.5 Walk me through the autonomous ticket triage agent: document extraction, retrieval, then decision.
- **Probe:** Where did Vector-Graph RAG beat plain vector search, and what example shows it?
- **Answer:**

---

## 3. Terralogic: Connectors Platform

### 3.1 Which SCIM operations did you implement? How do you handle a deprovision event that arrives before the create?
- **Probe:** What does idempotent user provisioning look like with SCIM PATCH?
- **Answer:**

### 3.2 How did credential rotation work for third-party SaaS connections without breaking running syncs?
- **Probe:** What happens to in-flight requests during rotation?
- **Answer:**

### 3.3 Redis rate and seat limits: which algorithm did you use? How is check-and-increment atomic across replicas?
- **Probe:** Where is the race condition if you use INCR and then EXPIRE separately?
- **Answer:**

### 3.4 How are the connector REST APIs secured and versioned, and what is the error contract?
- **Probe:** What does a client do on a 429?
- **Answer:**

---

## 4. Terralogic: Temporal Workflow Builder

### 4.1 Why Temporal for the visual workflow builder? What does deterministic replay require of workflow code? Give one change that would break replay.
- **Probe:** How do you ship a change to a workflow with thousands of running executions?
- **Answer:**

### 4.2 A worker crashes in the middle of an activity. What happens? How do heartbeats and timeouts interact?
- **Probe:** What is the difference between a heartbeat timeout and a start-to-close timeout?
- **Answer:**

### 4.3 How do you version workflows that have running executions?
- **Probe:** When do you use `workflow.patch` (or your equivalent) and when do you create a new workflow type?
- **Answer:**

---

## 5. Terralogic: Payroll Microservice and Kafka Adapters

### 5.1 What is CheckHQ API batching? What did batching trade off, and how do you handle a partial batch failure?
- **Probe:** Which items are retried, and how do you avoid double-submitting a payroll change?
- **Answer:**

### 5.2 The Kafka adapters consume onboarding, expense, and attendance events. What is your partition key, and how is per-employee ordering kept?
- **Probe:** What happens when a topic is repartitioned?
- **Answer:**

### 5.3 How do you handle duplicate delivery? Did you use idempotency keys, a transactional outbox, or consumer dedupe? Why that one?
- **Probe:** Where is the dedupe state stored, and how long is it kept?
- **Answer:**

### 5.4 What did you monitor for consumer lag, and what alert did you set?
- **Probe:** What was the first thing you did when the alert fired?
- **Answer:**

---

## 6. Terralogic: CDC Pipeline (MongoDB → Debezium → Kafka → Flink → ClickHouse)

### 6.1 How does Debezium read MongoDB changes? What must be configured on MongoDB? What happens if the connector is down longer than the retention window?
- **Probe:** What is the failure mode for a resume token that has expired?
- **Answer:**

### 6.2 Explain "part fragmentation" in ClickHouse. Why do many small inserts hurt MergeTree? What batch size and flush interval did Flink use?
- **Probe:** What error do you see when there are too many parts?
- **Answer:**

### 6.3 How do updates and deletes reach ClickHouse? ReplacingMergeTree, CollapsingMergeTree, or append-only with versions?
- **Probe:** When does a query see a duplicate row before the merge runs?
- **Answer:**

### 6.4 Your summary says "zero part fragmentation." How did you measure "zero"?
- **Probe:** Which system table did you query (for example `system.parts`), and what was the threshold?
- **Answer:**

---

## 7. Terralogic: Analytics Agent and Materialized Views

### 7.1 How does the NL-to-SQL agent turn a question into ClickHouse SQL? How do you stop it generating unsafe or expensive queries?
- **Probe:** What validation runs before the query executes?
- **Answer:**

### 7.2 Which Materialized View engine did you use, and how did the agent decide to create one? Who approved it?
- **Probe:** What is the cost of a Materialized View on insert?
- **Answer:**

---

## 8. Terralogic: Observability

### 8.1 Why an OpenTelemetry Collector as a daemonset rather than a sidecar or a gateway? Which receivers, processors, and exporters did you use?
- **Probe:** What do you lose if the daemonset pod on a node dies?
- **Answer:**

### 8.2 Define MTTD. What was it before and after your change, and how did you measure it?
- **Probe:** The resume says "worker contention MTTD." Which part of that phrase is the metric, and what is the number?
- **Answer:**

### 8.3 What is a trace causation ID, and how did it propagate across Kafka and Temporal?
- **Probe:** How is it different from a trace ID or a span parent?
- **Answer:**

---

## 9. Terralogic: LLM Serving and Evaluation

### 9.1 vLLM versus SGLang: why route short-context tasks to vLLM and long agentic runs to SGLang? What was the routing rule?
- **Probe:** What signal did the router use: prompt length, tool count, or something else?
- **Answer:**

### 9.2 What does RadixAttention cache, and when does a request hit it? Why does tool-schema reuse matter for TTFT?
- **Probe:** Why does a shared prefix that differs by one token miss the cache?
- **Answer:**

### 9.3 Your "65% TTFT reduction": what was the baseline, model, hardware, prompt length, cache hit rate, and percentile?
- **Probe:** Was the 65% measured at p50 or p95, and was it warm or cold?
- **Answer:**

### 9.4 LLM-as-a-judge: how did you calibrate the judge against human labels? Which biases did you guard against?
- **Probe:** What agreement rate did you accept, and how did you measure it?
- **Answer:**

### 9.5 Hallucination gating: when a gate fires, does it block, retry, or route to a human? What threshold did you use, and how was it tuned?
- **Probe:** What is the cost of a false positive versus a false negative for your users?
- **Answer:**

### 9.6 How many golden scenarios did you have, how were they built, and how did you catch a multi-step tool-misuse regression?
- **Probe:** How did you detect schema drift, and what triggered a failed release?
- **Answer:**

---

## 10. Stealth Product: HPC Scheduler and Memory Control

### 10.1 The admission interceptor estimates P99 peak working-set memory and CPU. How? What happens when the estimate is too low? Too high?
- **Probe:** What data did you train on, and how often was the model refreshed?
- **Answer:**

### 10.2 The backfill scheduler uses quantile runtime models. Which quantile, what model, and how did you keep large distributed jobs from starving?
- **Probe:** What is the reservation-gap rule, and what happens when a short job overruns its gap?
- **Answer:**

### 10.3 What was the queue discipline before and after the admission interceptor?
- **Probe:** Why does FIFO cause head-of-line blocking, and what did you change to avoid it?
- **Answer:**

### 10.4 What is the difference between `memory.min`, `memory.low`, `memory.high`, and `memory.max` in cgroups v2? Which did your two tiers use?
- **Probe:** Which one causes throttling, and which one invokes the OOM killer?
- **Answer:**

### 10.5 What do PSI's "some" and "full" metrics measure? How did you pick the threshold that evicts low-priority workers?
- **Probe:** What is the averaging window, and why does it matter for eviction timing?
- **Answer:**

### 10.6 Why evict in user space rather than let the kernel OOM killer act? What did the kernel do without your controls?
- **Probe:** What does `oom.group` change?
- **Answer:**

### 10.7 How many nodes, how many jobs per day, and was the system ever in production?
- **Probe:** What did the UB HPC admins say about it?
- **Answer:**

---

## 11. Deloitte

### 11.1 The 2.5x speedup: what was the bottleneck in the stored procedures, and what changed (set-based logic, indexing, incremental loads, partitioning)?
- **Probe:** How did you measure before and after, and on what data volume?
- **Answer:**

### 11.2 Airflow: how did you handle retries, idempotent tasks, backfills, and catchup? Why self-managed rather than MWAA or Cloud Composer?
- **Probe:** What is the difference between `catchup` and a manual backfill, and when did you use each?
- **Answer:**

### 11.3 What did the Azure DevOps pipeline gate on, and how were ADF artifacts promoted between environments?
- **Probe:** What happened when a deploy failed midway?
- **Answer:**

---

## 12. JerseySTEM

### 12.1 The triage time cut of 50%: what was the baseline, how was it measured, and what did the LangGraph pipeline get wrong?
- **Probe:** What fraction of items still needed a human?
- **Answer:**

### 12.2 Webhook ingestion: how did you verify signatures, deduplicate deliveries, and handle retries?
- **Probe:** What does the sender do if your endpoint returns 500 for 24 hours?
- **Answer:**

---

## 13. Brani

### 13.1 When you decomposed the monolithic checkout, what order did you split it in (strangler fig?), and what happened to the shared database?
- **Probe:** Which tables did you split first, and what broke?
- **Answer:**

### 13.2 After the split, how were cross-service transactions handled? Sagas, or something simpler?
- **Probe:** What is the compensating action for a failed payment capture?
- **Answer:**

### 13.3 SQS: standard or FIFO? How do you handle duplicates and ordering? How did you set the visibility timeout against processing time?
- **Probe:** What happens when processing takes longer than the visibility timeout?
- **Answer:**

### 13.4 DLQ: what was `maxReceiveCount`, and how were DLQ messages reprocessed or alerted on?
- **Probe:** How do you tell a poison message from a transient failure?
- **Answer:**

### 13.5 "50,000+ events per minute" is about 833 per second. Was that measured or designed? How many consumers, and how long did each message take?
- **Probe:** What was the peak, and how did the queue behave at peak?
- **Answer:**

### 13.6 Double-entry ledger reconciliation with zero discrepancy: over what period, how was it verified, and what would a discrepancy have looked like?
- **Probe:** Who signed off on the reconciliation?
- **Answer:**

---

## 14. Cross-Cutting Fundamentals

### 14.1 Explain idempotency and the transactional outbox with a concrete example from your work.
- **Probe:** What is the failure between "write to the database" and "publish to Kafka" without an outbox?
- **Answer:**

### 14.2 Where did you apply backpressure across Kafka, Flink, and the FastAPI services?
- **Probe:** What signal tells a producer to slow down?
- **Answer:**

### 14.3 In FastAPI, how did you keep blocking calls off the event loop?
- **Probe:** When would you use `run_in_threadpool` versus a process pool?
- **Answer:**

### 14.4 Which Kubernetes service did you run on (AKS, EKS, or GKE), and what differed between them?
- **Probe:** How did you handle node-pool sizing for the OTel daemonset?
- **Answer:**

### 14.5 The skills list includes Go CLIs and packaging through npm, PyPI, and standalone binaries. Which project was that, what does the CLI do, and what was one design decision?
- **Probe:** Where does it appear in your work history? The resume does not say.
- **Answer:**

### 14.6 What is "Dynamic Spec Reflection," and where did you use it?
- **Probe:** What does it generate, and what happens when the spec changes?
- **Answer:**

### 14.7 What were Azure OpenAI and Azure AI Search used for, and how did they fit with the other agent components?
- **Probe:** Which of these were in production?
- **Answer:**

---

## 15. Behavioral

### 15.1 Tell me about a time the agentic system failed in production. What was the root cause, and what changed afterwards?
- **Probe:** How did you find out, and how long did it take to detect?
- **Answer:**

### 15.2 Describe a framework or architecture decision you reversed. What did the reversal cost?
- **Probe:** What would make you reverse the LangGraph choice?
- **Answer:**

### 15.3 When you partnered with business leadership in the POCs, what did you push back on?
- **Probe:** Give a case where the business asked for something the architecture could not support.
- **Answer:**
