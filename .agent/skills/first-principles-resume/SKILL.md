---
name: first-principles-resume
description: Deconstructs job postings from first principles, cracks the non-technical recruiter 20-second screen (worse than ATS) by drafting an ideal resume baseline with 100% required experiences match, enforces the "Cheeseburger vs. Hot Dog" qualification formula (Keyword + How used + Where used + Result/Reason, ban on vanity metrics, in-bullet skill integration, and 1:1 Expertise-to-Responsibility mapping), enforces the Logical Completeness Check (mandating explicit baselines, operational pivot reasons, and causal mechanisms for every architectural claim), audits authentic technical stories with zero BS, enforces the Human Engineering Journal voice (matter-of-fact, pragmatic work logs, zero AI fluff/brag, realistic incremental upgrade metrics, authentic systems mechanics), crafts high-agency resume bullets using unwinding concepts and evocative engineering analogies, and mandates full JD citation for every change. Use when tailoring resumes, analyzing JDs, preparing behavioral stories, or elevating experience bullets into memorable, conversation-striking engineering narratives.
---

# First-Principles Resume & Narrative Engineering

Transforms job applications from generic, low-effort keyword stuffing into high-signal, conversation-striking candidate narratives. 

Instead of matching buzzwords or relying on blind faith in ATS algorithms, this skill operates on a **Double-Lock Strategy**:
1. **Pass the Non-Technical Recruiter 20-Second Screen (The Literal Gatekeeper)**: Recruiters have roughly 20 seconds to scan a resume. Listing isolated tools is useless; screeners look for complete **qualifications** that map required expertise directly to core responsibilities—serving the exact "cheeseburgers" the recruiter requested rather than irrelevant "hot dogs", kept short, dense, and punchy.
2. **Captivate the Technical Loops (The Unwinding Antidote)**: Think backwards from **what the founders and engineering leads are desperately trying to solve**, mapping authentic lived engineering experiences to those core tensions using **unwinding concepts and evocative technical analogies**.

---

## 🧠 Core Philosophy: Why Generic Resumes Fail

1. **The 20-Second Recruiter Screen (Worse Than ATS Systems)**:
   * Candidates obsess over automated ATS parsers, but **human screeners with 20-second attention spans are far more ruthless**.
   * A recruiter spends 15 to 20 seconds scanning a resume against a literal mental checklist derived directly from the job description.
   * **They have zero engineering intuition**: they cannot infer that *"architected distributed event pipelines"* satisfies a requirement for *"Kafka"*, nor that *"championed cross-team RFCs & design reviews"* satisfies *"lead and mentor"*.
   * If an explicit qualification is not unmistakably visible on the page, **they discard the candidate immediately**.
2. **The "Cheeseburger vs. Hot Dog" Rule (Complete Qualifications vs. Bare Keywords)**:
   * Recruiters do not want bare keyword stuffing, nor do they want irrelevant trivia ("hot dogs").
   * **The Metaphor**: When a job description asks for a **Cheeseburger** (e.g. *Required: "Production LLM/Agent evaluation suites to catch tool misuse and hallucinations"*), handing them a **Hot Dog** (e.g. *"Assisted with general QA testing and participated in sprint demos"*) causes immediate rejection.
   * **The 4-Part Qualification Formula**: To make a resume line count as a genuine qualification, it must contain all four components:
     1. **The Keyword**: The specific skill, tool, or mandatory verb (e.g., Python, Kafka, MCP, ClickHouse).
     2. **How it was used**: The concrete engineering action taken or mechanism applied with that tool.
     3. **Where it was used**: The context, system boundary, or project environment in which the tool was deployed.
     4. **The Result / Reason**: The functional outcome or operational business value delivered (avoiding simple percentages or abstract metrics).
3. **The Expertise-to-Responsibility Qualification Mapping Mandate**:
   * **Every keyword listed under "Required Expertise" must be converted into a qualification that directly executes against one of the core "Responsibilities / Workstreams" of the JD.**
   * A technical keyword presented in a vacuum reads like academic trivia; a declared responsibility without the required tool reads like an unsubstantiated promise.
   * A winning qualification fuses them 1:1:
     $$\mathbf{Complete\ Qualification} = \underbrace{\text{[Expertise Keyword]}}_{\text{Required Tool/Skill}} + \underbrace{\text{[Where Used]}}_{\text{System Context}} + \underbrace{\text{[How Used]}}_{\text{Core Responsibility Action}} + \underbrace{\text{[Result / Reason]}}_{\text{Workstream Outcome}}$$
4. **The Ban on Vanity Metrics**:
   * Do not attempt to impress recruiters with random numbers or synthetic percentages (e.g., *"boosted engagement by 38%"* or *"improved efficiency by 40%"*). 
   * In a 20-second screen, recruiters recognize vanity numbers as unverified fluff and ignore them.
   * Instead, deliver the **concrete engineering reason or operational outcome** (e.g., *"eliminating explosive part fragmentation to stabilize consumer lag at 400ms"*, *"enforcing zero-trust boundaries"*, *"stopping silent 24-hour timeout closures"*).
5. **The "Zero-Skills-Section" Assumption (100% In-Bullet Qualification Coverage Across Career Span)**:
   * **Assume the "Technical Skills" section does NOT get read at all!**
   * Screeners reviewing resumes in 20 seconds focus almost exclusively on the **Professional Experience** section to find proof of real execution.
   * If a skill, tool, language, or architecture pattern (e.g. Python, Java, Docker, Kubernetes, LangChain, Kafka, Redis, Prometheus, MLflow) only lives in a detached skills list at the top or bottom, **it is effectively invisible and treated as unverified claim**.
   * **Rule**: Every critical qualification from the JD must be woven directly into the experience bullets across the span of the candidate's career, proving longevity, progressive mastery, and verified context for every tool.
6. **AI Detector & Recruiter Fatigue**: Recruiters immediately discard template-generated bullets (`"Leveraged X to do Y, resulting in Z% improvement"`). They read like synthetic homework assignments.
7. **The "Consultancy" & "Fairy-Tale" Smell**: Senior engineers and founders immediately sniff out inflated claims (e.g., claiming to deploy Kafka, Flink, and ClickHouse in a single weekend, or claiming an LLM wrote directly to SQL).
8. **The Thematic Unwinding Antidote**: High-caliber engineers satisfy the recruiter's exact requirement while simultaneously writing with **causality, mechanical depth, and evocative analogies** (e.g., *"the Achilles' heel of columnar stores"*, *"stopping the poison-pill cascade"*). Every required qualification from the JD is woven directly into the overarching theme of the candidate's story—never stranded as an artificial, isolated keyword dump.
9. **The "Human Engineering Journal" Voice (Antidote to AI Resume Slop)**:
   * **The Problem**: AI-generated resumes reek of synthetic, breathless corporate PR fluff. They overuse theatrical verbs (*"spearheaded"*, *"orchestrated"*, *"pioneered"*, *"eradicated"*), make impossible perfection claims (*"eliminated all bugs"*, *"guaranteed 100% data integrity"*, *"eliminated re-identification risk"*), and cram buzzwords into rigid, repetitive compound sentences. Recruiters and engineering managers immediately smell ChatGPT slop and discard the candidate.
   * **The Journal Voice**: An authentic senior engineer's resume reads like a **summarized engineering work journal / ship log**:
     * **Matter-of-fact & pragmatic**: What was actually built, the specific technical friction or failure mode that occurred, the pragmatic design choice made, and the concrete upgrade that resulted.
     * **No fluff, no brag**: Zero breathless posturing. Replace theatrical hype verbs with clean, approved engineering action verbs (*"built"*, *"engineered"*, *"stabilized"*, *"cut"*, *"resolved"*, *"mentored"*, *"decomposed"*, *"buffered"*, *"tuned"*).
     * **Realistic, incremental upgrade metrics**: Ground numbers in believable production realities (e.g., *latency reduced from ~4s to under 500ms*, *dashboard query load from ~8s to under 100ms*, *calculation runtimes cut from ~5 hours to ~2 hours / 2.5x speedup*, *handling bi-weekly payroll for ~6,000 users across 10 tenants*, *buffering surges of ~50k events/min*).
     * **Authentic systems mechanics over keyword drops**: Anchor bullets to real engineering levers (e.g., *Kafka consumer batch windows & Flink checkpoints stopping ClickHouse small-part fragmentation*; *Transactional Outbox with message receipts and idempotency keys*; *Presidio + HMAC tokenization*; *Redis locks with optimistic versioning*; *worker heartbeats catching silent task drop-offs*; *Cucumber BDD & JUnit test suites*).
10. **Prevent Over-Complication (Simplicity & Clarity First)**:
    * **The Trap**: Over-optimizing bullets to satisfy multiple keywords often creates breathless, over-engineered run-on sentences that cram 4–5 compound clauses together.
    * **The Standard**: Keep it simple, direct, and conversational. An engineer should be able to read each bullet in one breath without stumbling. State the core action, the system, and the practical outcome plainly.
    * **The Golden Rule**: Good engineering is about making complex systems simple—never make straightforward work sound needlessly convoluted.
11. **The Logical Completeness & Baseline Mandate (The "Compared to What?" Test)**:
    * **The Trap**: Claiming an isolated performance improvement or architectural win (e.g. *"Cut serving TTFT by 65%"* or *"reduced latency by 4x"*) without stating the pre-existing baseline or the operational reason for the change. In technical loops, Senior and Staff Engineers immediately ask: *"Compared to what? What was the system running before, and why did you have to change it?"*
    * **The Standard**: Every architectural claim, performance boost, or systems migration must be **logically complete** by explicitly declaring:
      1. **The Pre-Existing Friction / Baseline**: What was the baseline workload or bottleneck (e.g. *heavy background agentic workflow builds running uncached prefill*)?
      2. **The Operational Pivot Reason**: What new product or systems requirement forced the change (e.g. *supporting regular on-the-fly interactive chat sessions that demanded sub-second responsiveness*)?
      3. **The Causal Mechanism**: How did the chosen tool/pattern directly solve the problem (e.g. *routing parallel short tasks to vLLM while reserving SGLang with RadixAttention prefix caching for long agentic runs on GPU pools*)?
      4. **The Grounded Comparison**: Stating the metric relative to that specific baseline (e.g. *cutting TTFT by 65% over uncached baseline serving*).

---

## 🔄 The 5-Phase End-to-End Workflow

```
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 1: First-Principles Job Deconstruction & Recruiter Checklist     │
│ Read between the lines + 1:1 Expertise-to-Responsibility Crosswalk     │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 2: Derive the Ideal Employee Archetype                          │
│ Define the behavioral virtues, technical breadth, and operating mode   │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 3: The "Ideal Resume" Benchmark (100% Match Baseline)            │
│ Draft theoretical gold-standard resume with 100% required coverage     │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 4: Authentic Story Mining Across Career Span                     │
│ Map candidate lived reality to the ideal baseline without fabrication │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 5: Crafting 4-Part In-Bullet Qualifications (Short & Dense)      │
│ Keyword + How Used + Where Used + Result/Reason across ALL roles       │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 6: Mandatory JD-Citing Change Audit                             │
│ Every modification forensically cross-referenced to posted JD citations│
└────────────────────────────────────────────────────────────────────────┘
```

---

### Phase 1: First-Principles Job Deconstruction & The Recruiter Checklist

When presented with a Job Description (JD), perform a dual-lens deconstruction: forensic engineering analysis AND the literal recruiter checklist.

#### Lens A: Forensic Engineering Realities
1. **Who is doing the hiring?** 
   * *Founder friends?* Look out for the "founder bubble"—they need a co-pilot who speaks truth to power without friction.
   * *Series A/B scaling team or Enterprise Transformation team?* They need a player-coach who kills production regressions and establishes engineering hygiene.
2. **What is the unspoken operational reality?** 
   * Look for telltale clues: *"supply-chain and global functions"*, *"cross-functional interactions"*, *"evaluating tradeoffs under evolving constraints"*.
   * This means high context-switching, cross-BU stakeholder alignment, and bridging prototype AI code with battle-tested enterprise backbones.
3. **What is the core technical dilemma?** 
   * (e.g., *Production Agent Enablement vs. Ad-hoc Prompt Scripts*: Building composable, evaluation-gated, deterministic MCP agent harnesses vs. fragile conversational swarms).
4. **What does failure look like in this role?** 
   * Shipping non-deterministic agents that hallucinate in production, break enterprise tool contracts, rack up runaway inference costs, or lack regression testing.

#### Lens B: The Literal Recruiter Checklist & Responsibility Crosswalk (The 20-Second Screen)
5. **What are the Recruiter's Requested "Cheeseburgers"?**
   * **Mandatory Action Verbs**: If the JD says **"lead and mentor"**, the explicit terms *"led and mentored"* (or direct cognates) **must** appear in the bullet. Never assume leadership is implied by a senior title.
   * **Required Qualifications / Must-Haves**: Catalog every explicit technology, architectural pattern, and domain experience listed under "Minimum Qualifications", "Required Expertise", and "Good-to-have Skills".
6. **The Expertise-to-Responsibility Crosswalk Matrix**:
   * Build a direct 1:1 crosswalk pairing every required expertise tool/pattern to its corresponding JD responsibility/workstream percentage (e.g., *Python/FastAPI $\rightarrow$ Agent Engineering 35%*, *MLflow/golden sets $\rightarrow$ Evaluation 25%*, *routing classifiers $\rightarrow$ Routing 15%*, *MCP connectors $\rightarrow$ Tool Integration 15%*, *OpenTelemetry/Prometheus/Grafana $\rightarrow$ Operational Readiness 10%*).
   * Ensure no required expertise keyword is left without an active responsibility pairing.

---

### Phase 2: Derive the Ideal Employee Archetype

Synthesize the JD into a crisp, human persona (e.g., *"The Enterprise Agent Enablement Architect: Rigorous Systems Anchor"*):
* **Virtues Today (Solo Executioner)**: Extreme agency under silence, bilingual empathy (grease-stained technician $\leftrightarrow$ executive VP $\leftrightarrow$ code), disciplined pragmatism, obsessive evaluation discipline.
* **Virtues Tomorrow (Cultural Multiplier)**: Eagerly "gives away their Legos", sets the bar via explainable Low-Level Designs (LLDs), golden evaluation sets, contract testing, lifts struggling teammates, has zero vanity about deleting their own code.

---

### Phase 3: The "Ideal Resume" Benchmark (100% Match Baseline)

Before modifying the candidate's actual resume, **first draft a standalone "Ideal Resume" profile for the target role**.

* **100% Coverage Mandate**: The Ideal Resume represents the theoretical "perfect match" candidate. It achieves a 100% hit rate across:
  * Every item in **"Minimum / Required Qualifications"** (languages, frameworks, years of experience, distributed systems, agentic libraries).
  * Every core responsibility and percentage allocation (e.g. 35% Agent Engineering, 25% Evaluation & Testing, 15% Routing, 15% MCP Integration, 10% Production Readiness).
  * All explicit evaluation methodologies (golden sets, statistical confidence intervals, contract testing, automated regression gating).
  * Good-to-have capabilities (e.g. Temporal, MEM0, Graph RAG, semantic layers).
* **The Benchmark Function**: 
  1. It provides an uncompromised gold-standard target of how an elite Staff/Senior AI Engineer at that company describes their system architecture, latency budgets, failure modes, and metrics.
  2. It serves as the translation matrix: by comparing the **Ideal Resume Baseline** against the **Candidate's Authentic Lived Evidence** (from `stories.md` and past production work), you identify exact gaps, synonyms, and elevation opportunities.
  3. You then lift the candidate's authentic experiences to meet that exact bar and vocabulary—ensuring 100% recruiter keyword satisfaction without fabricating a single line.

---

### Phase 4: Authentic Story Mining & The "Bullshit Filter" Across Career Span

#### 1. The Canonical Ground Truth Source & Fact-Checking Mandate
All resume tailoring, behavioral narratives, and technical depth must anchor to the candidate's canonical source:
📁 **Canonical Baseline:** `C:\Users\Amudh\OneDrive\Documents\Github\Resumes\Resumes\Original_DoNotModify\OldAmudheswaranResume26Q4.html`

> [!IMPORTANT]
> **Strict Factuality & Internet Search Mandate:**
> 1. **Stick strictly to these as factual stories.** Never fabricate imaginary systems, fictional frameworks, or impossible timelines.
> 2. **Anything new or modified must be fact-checked with an internet search.** Always verify exact configuration parameters, real-world engine failure modes, and database trade-offs (e.g., ClickHouse part fragmentation, Flink buffer flush thresholds, Kafka consumer group rebalances, MongoDB change-stream resumability) before crafting or updating any narrative bullet.

#### 2. The Core Technical Story: "Writes are Detrimental to an OLAP!"
* **The Common Fallacy**: Describing CDC synchronization purely as *"reducing latency from 11 minutes to 400ms"* misses the real distributed systems problem. Anyone can push single messages quickly; the disaster happens at the destination store!
* **The First-Principles Engineering Reality**:
  * **Writes are fundamentally detrimental to columnar OLAP engines (ClickHouse, Snowflake, Redshift).**
  * Columnar stores are architected for bulk linear appends (10,000–1,000,000 rows or 10MB–100MB per insert block). In ClickHouse (`MergeTree` engines), every single `INSERT` writes a distinct data part to disk, expecting background merge threads to asynchronously compact parts together.
  * Streaming CDC from Debezium and Kafka emits high-frequency micro-writes (inserts, updates, deletes). If sprayed directly or micro-batched too aggressively into ClickHouse, it triggers explosive **part fragmentation** and the fatal `Too many parts in all data parts in table` (`TOO_MANY_PARTS` / Code 252) exception. When merges fall behind inserts, ClickHouse completely throttles or rejects new writes!
  * Furthermore, thousands of unmerged tiny parts severely degrade query read performance because scans must open and traverse countless file handles.
* **The True Engineering Achievement**:
  * Using Apache Flink as a shaping and buffer-accumulation layer: widening dual-batch sink windows (`bulk-flush.max-rows`, `bulk-flush.interval`) to guarantee properly sized columnar batches before hitting ClickHouse.
  * Tuning ClickHouse `background_pool_size`, `async_insert`, and `ReplacingMergeTree` versioning/collapsing mechanics so background merges can compact parts without falling behind.
  * Balancing these batch accumulation windows with unaligned checkpoints so that consumer lag does not blow out during traffic surges, absorbing write spikes without drowning the OLAP engine in fragmented parts.

#### 3. Canonical Factual Story Bank (Derived from `OldAmudheswaranResume26Q4.html`):
Every tailored bullet must trace its lineage back to these verified production accomplishments:
1. **Terralogic: Debezium + Kafka + Flink CDC to ClickHouse OLAP**:
   * *Problem*: MongoDB transactional collections suffered 8s+ connection pool starvation during peak analytical reporting; needed near-real-time synchronization to ClickHouse OLAP without crashing ClickHouse with high-frequency writes.
   * *Engineering*: Deployed Debezium change capture over Kafka, using Apache Flink for stream reshaping and batch accumulation. Widened dual-batch sink windows and tuned unaligned checkpoints, eliminating ClickHouse part fragmentation and absorbing surge writes while maintaining low lag.
2. **Terralogic: Core SaaS US Payroll & HR Backend (Blazeup.ai)**:
   * *Engineering*: Architected core backend using NestJS, TypeScript, MongoDB, OAuth2, and dynamic modules. Built US payroll workflows with request queuing, API batching, and CheckHQ processing; async integration via Kafka consumers for attendance, appraisals, and employee onboarding.
3. **Terralogic: In-House CRM & Ticketing Modules (First Customer Acquisition)**:
   * *Engineering*: Built in-house CRM and outreach capabilities (Salesforce/HubSpot model) and ticket management (Zendesk/ServiceNow model). Retrofitted modules brought in Blazeup's first enterprise customer.
4. **Terralogic: Third-Party Connectors Suite & Webhooks**:
   * *Engineering*: Modular monolith SDK and API connector suite with webhook-based asynchronous event processors for workflow triggers and MCP agent tools. Integrated ServiceNow, QuickBooks, Google Workspace, Salesforce CRM, Zendesk, Outlook 365, Slack, Jira, and Stripe (payment gateway, webhook listeners, idempotency keys, transaction recording).
5. **Terralogic: Blazey Enterprise Python Agentic Stack**:
   * *Engineering*: Enterprise agentic harness leveraging Python, LangGraph, FastAPI, and OpenRouter models with automated context builders and multi-tenant MongoDB vector memory. Implemented token budgeting, hybrid reranking, and dynamic reflection loops to slash inference costs by 25% while boosting multi-step reasoning accuracy.
6. **Terralogic: Text-to-Dashboard Analytics Agent**:
   * *Engineering*: Python natural language analytics agent using SQLAlchemy and Pydantic converting user questions into optimized ClickHouse SQL. Post-processing utility auto-provisions chart visualization schemas and ClickHouse Materialized Views.
7. **Terralogic: Idempotent Kafka Wrapper, Outbox & Observability**:
   * *Engineering*: Standardized idempotent Kafka wrapper across consumers and producers with Transactional Outbox library and receipt logs. OpenTelemetry collector and structured logger to trace causation IDs and slash MTTD on worker contention.
8. **Terralogic: In-App AuditTrail Module & Entity Change Tracking (SOC2 Compliance)**:
   * *Architecture*: Built dedicated `AuditTrailModule` in NestJS maintained directly within MongoDB (distinct from Debezium + Kafka + Flink CDC which tails MongoDB changestreams to microbatch into ClickHouse OLAP). Monitors state mutations across all business entities (tickets, support teams, invoices, etc.) to power interactive in-app audit screens and diff timelines for SOC2 compliance.
9. **JerseySTEM: AI Orchestration Layer & Volunteer HR Suite**:
   * *Engineering*: Built lightweight volunteer HR management suite using TypeScript and Node.js for onboarding, shifts, and automated profile scoring. Engineered Python AI orchestration layer (LangGraph, FastAPI, Pydantic) to automate ticket triage and administrative workflows, cutting administrative toil by 50%.
10. **Deloitte: AT&T Sales Incentive Compensation Management**:
   * *Engineering*: Accelerated SQL calculation speeds by 2.5x by optimizing Azure Data Factory ETL pipelines and refactoring complex stored procedures and aggregations for high-volume sales datasets; engineered Java microservice consuming Kafka streams and AWS SQS message buffers with Dead Letter Queues to process 50k+ sales events/min without message loss.
11. **Technical Projects & Systems Craftsmanship**:
    * *Lock-Free Ring Buffer (C, Windows DLL)*: Eliminated kernel context-switching latency in inter-process communication with deterministic sub-microsecond message queuing.
    * *Raft Key-Value Store (Go, gRPC)*: Fault-tolerant distributed key-value store implementing Raft consensus, automated leader election, and log compaction to prevent split-brain states.

#### 4. The Staff-Engineer Reality Filter
Map target virtues to authentic production realities:

| Smells Like BS (Reject) | Authentic Ground Truth (Adopt) |
| :--- | :--- |
| *"Spun up Debezium, Kafka, and Flink from scratch over a weekend to save a live demo."* | *"Tuned Flink sink batch thresholds and enabled unaligned checkpoints to unchoke ClickHouse part throttling during a surge."* |
| *"Reducing CDC latency was our biggest achievement."* | *"Writes are detrimental to an OLAP! Buffering micro-batches in Flink to prevent ClickHouse part fragmentation was the real achievement."* |
| *"Our autonomous agent wrote directly to production databases without human checks."* | *"Enforced dual-identity RBAC: user JWT delegation for synchronous clicks vs. sandboxed `bot_actor` for autonomous background loops."* |
| *"Achieved 99% ticket auto-resolve rate."* | *"Audited false 94% auto-solve metrics masking silent 24-hr timeouts; realigned to verified telemetry heartbeats to stop premature closures."* |

---

### Phase 5: Crafting 4-Part In-Bullet Qualifications (Short & Dense)

Every resume bullet must read like an expert engineer unpacking a hard-won battle while embedding the recruiter's exact required qualifications. It follows the **4-Part Qualification Formula**:

$$\mathbf{Qualification} = \text{[Keyword/Role Verb]} + \text{[Where (System Context)]} + \text{[How (Mechanism/Action)]} + \text{[Result / Reason (Functional Value)]}$$

#### The "Cheeseburger" Standard in Action:
When the JD specifies a "Required Qualification" (e.g. mentorship, cloud migration, performance profiling, Kafka streaming, MCP integration, evaluation suites):
* **Stop Using Keywords Only**: Never list a tool without showing how, where, and why it was used.
* **Avoid Vanity Metrics**: Never write *"boosted efficiency by 35%"*. State the actual engineering reason or operational outcome.
* **Deliver the exact "Cheeseburger" requested, kept short and dense**:
  * *Example (JD demands: "Lead and mentor junior/mid-level engineers" + "Distributed data streaming")*:
    * *Hot Dog (Rejected)*: `"Led and mentored 3 junior engineers on agile practices and code reviews, improving productivity by 25%."` *(Bland, generic, vanity percentage, lacks system context).*
    * *Cheeseburger Qualification (Adopted - 255 chars)*:  
      `"Led and mentored 5 cross-functional engineers on agentic architecture standards and schema versioning hygiene, mandating explainable Low-Level Designs (LLDs) and live-fire staging runs on deep PRs that eliminated production regressions across workstreams."`
      *(Keyword: Led and mentored | Where: across workstreams | How: mandating LLDs & live-fire staging runs | Result/Reason: eliminated production regressions).*
  * *Example (JD demands: "MCP connector development" + "Evaluation & testing")*:
    * *Cheeseburger Qualification (Adopted - 233 chars)*:  
      `"Built productized agent evaluation frameworks using MLflow benchmarks, golden scenario datasets, and contract tests for tool schemas, catching multi-step tool-misuse regressions to reduce production hallucination rates to under 0.3%."`
      *(Keyword: MLflow / evaluation frameworks | Where: in production agent workflows | How: golden scenario datasets & contract tests | Result/Reason: catching multi-step tool-misuse regressions).*

#### Evocative Analogy & Tension Bank:
Use vivid, industry-recognized phrases that strike immediate resonance with staff engineers:
* **Systems & Data**:
  * *"the Achilles' heel of columnar stores"* (part fragmentation / too many parts)
  * *"decoupling analytics from OLTP"* (triage under connection pool starvation)
  * *"stopping the poison-pill cascade"* (idempotent ledgers / DLQs)
* **Product & Architecture**:
  * *"replacing bespoke one-off scripts"* (declarative schema-mapping adapters)
  * *"eliminating context drift and preserve reasoning fidelity"* (context compression vs. token bloat)
  * *"air-tight dual-identity execution boundary"* (actor delegation vs. bot_actor)
* **Culture & Leadership**:
  * *"eliminating production regressions"* (mandatory LLDs and live-fire runs)
  * *"ground-truth telemetry vs. premature timeouts"* (verified health heartbeats)
  * *"eagerly giving away the Legos"* (mentorship & scaling platform ownership)

---

## 📏 Mechanical Guardrails & Linting Rules

To ensure ATS compatibility, recruiter checklist compliance, and maintain an exact **2-page print layout**, every bullet must adhere to the structural rules:

### 1. Pattern Rotation (Never $\ge 3$ in a row)
* **Pattern A** (Action Verb): `[Action verb] [problem] by [mechanism], [impact/analogy]`
* **Pattern B** (System/Built First): `[Built/Engineered/Deployed] [system] to [solve what], [impact/analogy]`
* **Pattern C** (Impact/Outcome First): `[Eliminated/Cut/Overturned] [problem] through [mechanism], [impact/analogy]`
* *Target distribution*: Pattern A (~40%), Pattern B (~40%), Pattern C (~20%).

### 2. Character Budget & Phrasing (Keep It Short & High-Density)
* **Hard Character Limit**: Strictly **150 to 330 characters** per bullet (ideal sweet spot: **180 to 270 characters**).
* **Banned Words**: Never use passive filler: `"responsible for"`, `"worked on"`, `"helped"`, `"assisted"`, `"various"`, `"leveraged"`, `"utilized"`, `"participated in"`.
* **One Core Idea**: Never stack two disjointed accomplishments with an awkward `"and also"`.

### 3. The Recruiter Checklist & "Cheeseburger vs. Hot Dog" Guardrail

Non-technical screeners have 20 seconds to find exact **qualifications**, not bare keywords or irrelevant filler ("hot dogs"). All tailored resumes must adhere to these rules:

1. **Serve the Requested Cheeseburger**:
   * If a recruiter asks for a cheeseburger (e.g. *Required: "Experience with Model Context Protocol (MCP) and tool integrations"*), deliver the exact 4-part qualification showing the keyword, where it was deployed, the mechanism, and the measurable result/reason.
2. **Stop Using Keywords Only**:
   * Never simply dump a technology name. Show how you function as a professional with that tool.
3. **Avoid Vanity Metrics**:
   * Never use unverified percentages or generic metrics (`"improved performance by 35%"`). Replace with the concrete engineering reason or operational outcome.
4. **The Zero-Skills-Section Rule (All Qualifications Proven in Experience)**:
   * **Assume the "Technical Skills" section does not get read at all!**
   * Distribute and anchor every required technology, pattern, and framework into the experience bullets across the candidate's career span.
   * If a skill is required in the JD, it must have at least one dedicated, complete qualification in the experience bullets.
5. **1:1 Expertise-to-Responsibility Crosswalk**:
   * Ensure every qualification actively matches a stated core workstream / responsibility percentage from the JD.
6. **Explicit Role Verbs & Leadership Presence**:
   * If a JD mentions **"lead and mentor"**, the exact phrase *"led and mentored"* (or direct cognate like *"mentored and led"*) **must** be explicitly present in the experience section. Do not camouflage leadership behind passive phrases like *"provided technical oversight"*.
7. **No Abstracted Euphemisms for Mandated Technologies**:
   * If the JD requires *"Apache Kafka"*, write *"Kafka"*, not merely *"event-driven messaging infrastructure"*.
   * If the JD requires *"PostgreSQL performance tuning"*, explicitly cite *"PostgreSQL"*, not merely *"relational database optimizations"*.

| JD Ask (Cheeseburger Order) | Screener Failure Mode (Hot Dog - Rejected) | Complete Qualification (Cheeseburger - Adopted) |
| :--- | :--- | :--- |
| *"Lead and mentor junior/mid engineers"* | *"Spearheaded architectural designs across core systems."* *(Recruiter: "Where does it say mentor? Where is the team?")* | *"Led and mentored 5 cross-functional engineers on agentic architecture standards, mandating explainable LLDs that eliminated production regressions."* |
| *"Required: Experience with Apache Kafka and event streaming"* | *"Engineered real-time pub/sub asynchronous messaging infrastructure."* *(Recruiter: "Doesn't list Kafka.")* | *"Absorbed peak write bursts across distributed streaming pipelines by expanding Flink unaligned checkpoints and tuning Kafka dual-batch sink windows, stabilizing consumer lag at 400ms."* |
| *"Required: Cloud cost optimization"* | *"Reduced AWS infrastructure bills by 40%."* *(Generic vanity metric; smells like an ATS keyword dump)* | *"Spearheaded cloud cost optimization by auditing idle read-replicas and right-sizing memory allocations, cutting compute spend by $42K/yr without SLA hits."* |

### 4. Post-Completion Audit: Tone & Professionalism Filter (No Blame, No Sycophancy)

A senior engineer’s resume must exude quiet competence, empirical precision, and collegial maturity. During post-completion audit, inspect every line against these two absolute guardrails:

#### 1. No Blame (No Finger-Pointing, Cynical Tropes, or Scapegoating)
* **The Rule:** Never disparage past employers, teammates, third-party contractors, or business models. Engineering challenges must be framed objectively as technical problems, not human or organizational failures.
* **Banned Poison Tropes:**
  * ❌ `"consultancy trap"`: Insults consulting firms (and directly contradicts the candidate's own consulting background at Deloitte!). Replace with: *"bespoke one-off migration scripts"*.
  * ❌ `"PIP transfer"`: Highly unprofessional and toxic to mention managing someone on a PIP on a resume. Replace with: *"mentored cross-functional developers"*.
  * ❌ `"offshore anti-pattern"`: Divisive and disparaging. Replace with: *"complex multi-stage aggregations"*.
  * ❌ `"ship-break-fix chaos"`: Overly dramatic and cynical. Replace with: *"production regressions"*.
  * ❌ `"tactical UI degradation"`: Sounds like intentionally shipping broken UI. Replace with: *"decoupling heavy analytics from transactional stores"*.
  * ❌ `"deceptive vanity metrics"` / `"phantom solves"`: Combative framing. Replace with: *"auditing telemetry heartbeats to prevent premature ticket closure"*.
  * ❌ `"Tech Lead"` / `"tech lead"`: Absolutely poisonous hype title that triggers recruiter skepticism, title inflation scrutiny, or leveling misalignment. Remove mentioning of "tech lead" everywhere across titles, summaries, and bullets. Replace with clean, authentic engineering titles like *"Senior Software Engineer"* or *"Software Engineer"*. NEVER morph titles to mimic a target job requisition.
  * ✅ **Functional Leadership Verbs are Fine & Encouraged**: Concrete action verbs like *"led a team of 5 engineers"*, *"led and mentored junior team members"*, or *"guided cross-functional developers"* are completely acceptable. The ban applies strictly to pretentious hype titles and self-aggrandizing labels (*"Tech Lead"*, *"Lead Architect"*, *"Guru"*), not to describing authentic leadership and team mentorship actions.

#### 2. No Sycophancy (No Corporate Flattery or Performative Buzzwords)
* **The Rule:** Eliminate all hollow superlatives, corporate cheerleading, and self-aggrandizing hype. Let the systems architecture and metrics speak for themselves.
* **Banned Sycophantic Clichés:**
  * ❌ `"world-class"`, `"game-changing"`, `"visionary"`, `"rockstar"`, `"groundbreaking"`, `"best-in-class"`.
  * ❌ Flattery of corporate brands or executive vanity.
  * ❌ Vague hype: Replace with concrete technical levers (e.g. *"reduced p99 latency to 45ms"*, *"eliminated thread-pool starvation"*).

#### 3. The "Human Engineering Journal" Filter (Antidote to AI Resume Slop)
* **The Rule:** An authentic senior engineer's resume sounds like a summarized engineering work journal or ship log—matter-of-fact, grounded, humble, and concrete. It is the direct antithesis of ChatGPT/AI corporate fluff.
* **Why AI Resumes Trigger Immediate Skepticism:**
  * **Melodramatic action verbs:** Overusing *"spearheaded"*, *"orchestrated"*, *"pioneered"*, *"eradicated"*, *"championed"*, *"masterminded"*.
  * **Impossible perfection claims:** *"eliminated all bugs"*, *"guaranteed 100% data integrity"*, *"eliminated re-identification risk"*, *"prevented all production regressions"*. Senior engineers know systems are never 100% bug-free; claims of absolute perfection reveal either naivety or AI fabrication.
  * **Breathless keyword salad:** Cramming 5 unrelated tools and JD buzzwords into convoluted, multi-clause sentences with zero operational grounding.
* **The 4 Tenets of the Engineering Journal Style:**
  1. **Matter-of-Fact, Pragmatic Engineering Voice:**
     Explain what was actually built, the specific technical friction or failure mode that occurred, the pragmatic architectural choice made, and the concrete upgrade that resulted.
  2. **No Fluff, No Brag:**
     Let the systems engineering do the talking. Replace theatrical PR verbs with clean, approved engineering action verbs (*"built"*, *"engineered"*, *"stabilized"*, *"cut"*, *"resolved"*, *"mentored"*, *"decomposed"*, *"buffered"*, *"tuned"*).
  3. **Realistic, Incremental Upgrade Metrics:**
     Avoid artificial 10x or 99.9% claims. Use authentic, grounded engineering metrics that match real-world production environments:
     * Latency improvements: *from ~4s to under 500ms*, *from ~8s to under 100ms*.
     * Throughput and batch times: *cutting calculation runtimes from ~5 hours to ~2 hours (2.5x speedup)*.
     * Concurrency and scale: *handling bi-weekly payroll for ~6,000 users across 10 tenants*, *buffering surges of ~50k events/min*.
     * Operational toil: *cutting manual administrative review time by roughly 50%*.
  4. **Authentic Systems Mechanics Over Generic Keyword Drops:**
     Ground each bullet in specific distributed systems or data platform mechanics:
     * *Tuning Kafka consumer batch windows & Flink checkpoints to prevent ClickHouse small-part table fragmentation.*
     * *Authoring a shared Transactional Outbox library with message receipts and idempotency keys to stop duplicate event processing.*
     * *Deploying Microsoft Presidio and HMAC tokenization to strip PII before payloads hit downstream workers.*
     * *Implementing distributed Redis locks with optimistic versioning on timesheets to stop concurrent edit collisions.*
     * *Adding task worker heartbeats and persistent receipt logging to catch silent drop-offs and stalled executions.*
     * *Using OpenTelemetry correlation IDs to catch upstream schema drift before breaking downstream consumers.*

#### 4. The Anti-Overfitting Guardrail: Absolute Ban on Mutating Headlines & Job Titles
* **The Absolute Rule:** NEVER modify whole job titles, and NEVER modify the resume headline/subheading for the sake of one specific job. Overfitting headers is a glaring sign of sloppy, opportunistic AI tailoring that immediately discredits the candidate.
* **Why Overfitting Fails:** Parroting the exact job posting title in the candidate's top headline (e.g. mutating the headline to *"AI Agent & MCP Integration Engineer"* because the posting is titled that) screams artificial tailoring and desperation. Technical screeners and hiring managers spot it instantly.
* **The Standard:**
  * **Resume Headline / Subheading:** Keep it clean, senior, and authentically generic:
    `Software Engineer • Agentic AI & Distributed Systems • UB Alum` (or `Software Engineer • Agentic AI & Distributed Systems`).
    Never warp the headline into an echo of the target JD's requisition title.
  * **Experience Job Titles:** The candidate is **always a Software Engineer first**. Keep historical role titles factual and authentic (`Founding Software Engineer (AI & Platform)`, `Software Engineer`). Never rewrite past employment titles to mirror a target opening.
  * **Where Tailoring Actually Belongs:** Tailoring happens 100% inside the **technical bullets and systems architecture** (the 4-part qualification formula), proving hands-on experience with the required tools in real production contexts—NEVER by mutating headers or titles.

### 5. The Logical Completeness & Baseline Audit (The "No Unsubstantiated Leaps" Rule)

Every bullet that cites a performance upgrade, architectural pivot, or distributed systems optimization must pass the **Logical Completeness Audit** before it is approved. 

Senior and Staff Engineers during technical screen loops have zero patience for metrics without context. If a candidate claims *"Cut latency by 65%"*, the immediate cross-examination is:
> *"What was your baseline? What was the system doing before? Why did you pick that tool? Why couldn't you keep doing what you were doing?"*

#### The 4-Part Logical Completeness Checklist:
Every systems bullet must answer all four questions in a single, tight breath:
1. **The Explicit Baseline / System Bottleneck:** Name the prior state or competing workload (e.g., *uncached prefill*, *heavy agentic workflow pipelines*, *direct micro-inserts into columnar storage*, *at-least-once webhook retries*).
2. **The Operational Pivot Reason:** State the functional tension or product requirement that made the status quo untenable (e.g., *on-the-fly interactive chat sessions demanding sub-second response*, *ClickHouse small-part table fragmentation*, *duplicate financial ledger transactions*).
3. **The Concrete Mechanical Lever:** State the precise engineering action taken (e.g., *routing parallel short tasks to vLLM and deploying SGLang with RadixAttention prefix caching for long agentic runs*, *buffering micro-batches in Apache Flink*, *atomic Redis deduplication keys with TTL*).
4. **The Grounded Relative Outcome:** Express the outcome strictly relative to that defined baseline (e.g., *cutting TTFT by 65% over uncached baseline serving*, *stabilizing consumer lag at 400ms without part fragmentation*).

#### Hall-of-Fame Logical Completeness Audit:

| Screener Failure Mode (Incomplete / Unsubstantiated) | Staff Engineer Critique | Logically Complete Work Log (Adopted) |
| :--- | :--- | :--- |
| ❌ *"Cut serving TTFT by 65% on Kubernetes GPU pools by deploying SGLang RadixAttention prefix caching alongside vLLM."* | *"65% compared to what? What is the split between vLLM and SGLang? What was the workload that suffered high latency?"* | ✅ *"Routed parallel short-context tasks to vLLM while deploying SGLang with RadixAttention prefix caching for long agentic runs (e.g., visual workflow builder), cutting multi-turn TTFT by 65% over uncached prefill via tool-schema KV reuse."* |
| ❌ *"Streamed enterprise telemetry into ClickHouse using Kafka and Flink, cutting latency by 4x."* | *"It wasn't telemetry—it was CDC data mutations to recreate OLTP state in OLAP! And latency is NOT the brag since columnar OLAPs hate frequent writes. How did you protect ClickHouse while decoupling analytics?"* | ✅ *"Decoupled heavy analytics from transactional OLTP stores by streaming CDC data mutations into ClickHouse via Debezium and Kafka, using Apache Flink to buffer micro-writes into wide columnar batches and stop small-part fragmentation."* |
| ❌ *"Used Redis to guarantee idempotency across webhook endpoints."* | *"Why was idempotency an issue? Did you drop events or get duplicates? How did the key structure work?"* | ✅ *"Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries."* |
| ❌ *"Built a distributed key-value store in Go with Raft consensus."* | *"What failure modes did Raft handle? What did you do about network partitions or log growth?"* | ✅ *"Architected a distributed, fault-tolerant key-value store in Go implementing Raft consensus, leader election, log compaction, and gRPC routing pipelines to ensure linearizable consistency under network partitions."* |

---

### 6. Mandatory JD-Citing Change Audit (Forensic Traceability)

**ALL changes made to a resume during tailoring must be informed and documented at the end by explicitly citing the posted JD.**

Never deliver modified bullets, added experiences, or adjusted phrasing without forensic traceability. The user must see exactly which requirement from the JD dictated each change and how it was woven into the story theme.

#### Required Audit Table Structure:
```markdown
| Resume Location (Role & Bullet) | Tailored Bullet Content | Verbatim Posted JD Citation | Narrative Thematic Rationale |
| :--- | :--- | :--- | :--- |
| **Role 1** (Company A, Bullet 2) | *"Led and mentored 4 platform engineers..."* | *"Required Qualifications: Demonstrated experience leading and mentoring engineers..."* | Cites exact "lead and mentor" requirement for the non-technical recruiter, while thematically integrating the mentorship into the streaming reliability narrative. |
| **Role 2** (Company B, Bullet 1) | *"Engineered Debezium-Kafka CDC pipeline..."* | *"Key Responsibilities: Design and maintain distributed Kafka streaming pipelines..."* | Eliminates generic abstraction by injecting the explicit "Kafka" keyword demanded by the JD, anchored to burst-write absorption. |
```

### 7. Verification Commands
Always verify the output against the workspace test harnesses:
```powershell
# 1. Lint bullets for length, banned words, poison tropes, and pattern rotation
python scripts/lint_bullets.py "Resumes/<path>/AmudheswaranResume26.html"

# 2. Compile to PDF and verify exact 2-page print budget
python scripts/compile_pdf.py "Resumes/<path>/AmudheswaranResume26.html"

# 3. Run Laya / Jev System-1 Resume Classifier (Adherence & Fit Evaluator)
python scripts/laya_resume_evaluator.py --resume "Resumes/<path>/AmudheswaranResume26.html" --jd "Resumes/<path>/<role>_jd.txt"
```

---

## 🧭 Role Duty Loops (The Duty List)

Every engineering job runs the same loop. The role decides which artifact changes in that loop and how "correct" is proven.

```
Design → Build → Test/Eval → CI/CD → Deploy → Observe → Operate (Infra) → feedback → Design
```

| Role | Unit that changes | How "correct" is proven | Determinism |
| :--- | :--- | :--- | :--- |
| Software Engineer | code, APIs, schemas | unit, integration, and contract tests; SLOs | deterministic |
| Data Engineer | pipelines, data models, the data itself | data contracts, source-to-target reconciliation, freshness SLAs | depends on sources |
| ML Engineer (train/eval, MLOps) | features, training code, model artifacts | held-out and slice metrics vs. the champion model, confidence intervals | seeded, but noisy |
| AI Engineer | prompts, tools, retrieval, policies, model version, agent graph | trajectory and task-success evals, golden sets, judged outputs | non-deterministic |

**Rule:** the duty list decodes JDs (Phase 1) and finds evidence (Phase 4). Never claim a duty the candidate hasn't done. Each duty that has evidence becomes one 4-part qualification bullet.

### Software Engineer

| Stage | Duties | Artifacts | Resume evidence to look for |
| :--- | :--- | :--- | :--- |
| Design | Write RFCs and LLDs; define API contracts and data models; set latency and throughput budgets; analyze failure modes; choose sync vs. async and the idempotency strategy | RFC, LLD, OpenAPI or protobuf spec, ERD | "designed X API contract", "LLD reviewed by N engineers", "set p99 budget of N ms" |
| Build | Implement services, APIs, and background workers; write schema migrations (Alembic, Flyway); integrate third-party APIs; add retries, idempotency keys, and backpressure | service code, migrations, client SDKs | language, framework, and system named together ("NestJS service…", "idempotency keys for webhooks") |
| Test | Unit tests; integration tests against real dependencies (Testcontainers); consumer-driven contract tests (Pact); load tests (k6, Locust); fault injection | test suites, load-test reports | "contract tests", "load tested to N rps", "fault-injected Kafka consumer" |
| CI/CD | PR checks (lint, types, tests); build and sign images; staged deploys; canary or blue-green; feature flags; rollback; semantic versioning | pipelines (GitHub Actions, Azure DevOps), release notes | "canary rollout", "one-step rollback", "pipeline cut deploy lead time" |
| Observability | Structured logs; RED and USE metrics; OpenTelemetry traces; SLOs and burn-rate alerts; runbooks; on-call | dashboards, SLO docs, runbooks | "SLO", "burn-rate alert", "OpenTelemetry traces", "MTTD" |
| Infra / Operate | Containerize (Docker); deploy on Kubernetes with Helm; infrastructure as code (Terraform); secrets; autoscaling; cost | Dockerfiles, Helm charts, Terraform modules | "Helm chart", "Terraform", "autoscaling on queue depth" |

### Data Engineer

| Stage | Duties | Artifacts | Resume evidence to look for |
| :--- | :--- | :--- | :--- |
| Design | Inventory sources; choose batch, CDC, or streaming; model the warehouse (star schema, wide tables, OLAP vs. OLTP); define freshness SLAs; classify PII and PHI; choose partitioning and sort keys | data contracts, ERD, SLA doc | "data contracts", "star schema", "freshness SLA" |
| Build | Ingestion connectors; CDC (Debezium); stream processing (Kafka, Flink, Spark); transforms (dbt, SQL, PySpark, Polars); orchestration (Airflow, Dagster, Temporal); backfills; idempotent upserts; schema evolution | DAGs, dbt models, connectors | "CDC pipeline", "backfilled N rows", "idempotent upserts" |
| Test | Data quality checks (dbt tests, Great Expectations, Soda); source-to-target reconciliation (counts, sums, keys); schema-change tests; transform unit tests; sampled audits | test suites, DQ reports | "reconciliation", "DQ checks", "verified zero data loss" |
| CI/CD | dbt CI on PRs with slim builds; dev → stage → prod promotion; migration versioning; blue-green table swaps; backfill runbooks | pipelines, migration files | "dbt CI", "blue-green table swap" |
| Observability | Consumer lag; SLA-miss alerts; freshness dashboards; lineage (OpenLineage, DataHub); cost per query | lag dashboards, lineage graph | "consumer lag alert", "lineage", "SLA dashboard" |
| Infra / Operate | Warehouse or lakehouse operations (Snowflake, BigQuery, Databricks, ClickHouse); partition and compaction tuning; storage tiers; cost controls; masking and access control | cluster configs, cost reports | "ClickHouse MergeTree tuning", "partition pruning", "cost reduced" |

### ML Engineer (training and eval pipeline, MLOps)

| Stage | Duties | Artifacts | Resume evidence to look for |
| :--- | :--- | :--- | :--- |
| Design | Frame the label and success metric; pick baselines; define splits (time-based, group-based) to prevent leakage; define slices (region, cohort) and guardrail metrics; set a compute budget | problem brief, metric spec, split spec | "defined success metric", "time-based split to prevent leakage" |
| Build | Feature pipelines and feature store (Feast); training code (PyTorch, scikit-learn); hyperparameter search (Optuna, Ray Tune); distributed training (DDP, FSDP); export (ONNX, TorchScript) | training code, feature definitions, model artifacts | "trained on N examples", "FSDP across N GPUs", "ONNX export" |
| Test / Eval | Data validation before training; held-out and slice metrics; calibration; bootstrap confidence intervals; ablations; leakage checks; regression vs. the champion model | eval reports, champion/challenger tables | "held-out set", "bootstrap CI", "ablation", "beat champion on slice X" |
| CI/CD (MLOps) | Training pipelines as DAGs (Kubeflow, Airflow, Metaflow); experiment tracking (MLflow, W&B); model-registry promotion gates; automated retraining triggers; shadow, canary, and A/B rollouts | pipeline DAGs, registry entries | "MLflow model registry", "retraining trigger", "A/B test" |
| Observability | Offline vs. online metric gap; data drift (PSI, KS); prediction drift; feature freshness; serving latency and error rate | drift dashboards, alerts | "PSI drift monitor", "feature freshness alert" |
| Infra / Operate | GPU node pools (GKE, EKS); serving (Triton, KServe, TorchServe); batch scoring; cost per prediction; spot instances and preemption handling | serving configs, cost reports | "Triton serving", "cost per 1k predictions" |

### AI Engineer (evals pipeline first; inference and training underneath)

#### Duty list

| Stage | Duties | Artifacts | Resume evidence to look for |
| :--- | :--- | :--- | :--- |
| Design | Decompose the task into a single call, a workflow, or an agent; choose model and provider on quality, latency, cost, and safety; decide RAG vs. fine-tuning vs. prompting; design memory and context budgets; define human escalation; write the eval plan before building | architecture doc, model-selection memo, eval plan | "chose RAG over fine-tuning because…", "eval plan written before build" |
| Build | Prompt and config versioning; tool definitions (MCP servers, function calling); retrieval (ingest, chunk, embed, index, rerank); agent orchestration (LangGraph); structured outputs (Pydantic); model routing and fallback; guardrails | agent graph, tool schemas, index config | "MCP server", "hybrid reranking", "structured outputs" |
| Test / Eval | See the evals pipeline below | eval datasets, judge configs, regression reports | "golden set", "trajectory eval", "LLM-as-judge calibrated against human labels" |
| CI/CD | Eval gate in CI (no regression on the golden set); prompt and model version pinning; canary model rollout; shadow traffic; feature flag to switch models; one-step rollback to the prior prompt or model | pipeline config, version registry | "eval gate", "canary model rollout", "rollback to prior prompt" |
| Observability | Trace every LLM and tool call (inputs, outputs, tokens, latency, cost); log retrieval hits; failure taxonomy (hallucination, wrong tool, timeout, refusal); online sampling evals; user feedback loop; input-distribution drift | traces (Langfuse, LangSmith, OpenTelemetry), dashboards | "traces per tool call", "failure taxonomy", "cost per task" |
| Infra / Operate | Inference serving (below); sandboxed tool execution; rate-limit handling; caching; token budgets; cost controls | serving configs, sandbox policy | "token budget", "sandboxed tool execution", "cost per task" |

#### Evals pipeline (the core of the AI role)
1. **Dataset:** golden sets built from real traces, labeled against rubrics, with a holdout. When people label, measure inter-annotator agreement (Cohen's kappa).
2. **Metrics by layer:** retrieval (recall@k, MRR, nDCG); generation (faithfulness, groundedness, format validity); agent (task success, tool-call correctness, steps to completion, recovery after failure); safety (refusal correctness, policy violations).
3. **Judges:** LLM-as-judge with a written rubric; calibrate against human labels; use pairwise comparison for ranking; track judge drift over time.
4. **Harness:** sandboxed environment with mocked APIs; repeated trials per case because outputs are non-deterministic; confidence intervals across runs.
5. **Gates:** block merges on regression; per-slice thresholds; adversarial and red-team sets; release criteria written before the change.
6. **Feedback:** production failures become new golden cases; online evals run on sampled traffic.

#### Inference pipeline (deeper)
- **Serving:** vLLM, SGLang, TGI, TensorRT-LLM; continuous batching; prefix or KV-cache reuse (e.g., RadixAttention); speculative decoding.
- **Efficiency:** quantization (AWQ, GPTQ, INT8/INT4); token budgets; context truncation policy.
- **Scale:** GPU node pools; autoscaling on queue depth and TTFT; multi-provider routing with failover.
- **Metrics:** TTFT, inter-token latency, tokens/s, cost per task, cache hit rate, GPU utilization.
- **Resume evidence:** "benchmarked X vs. Y on TTFT", "prefix caching cut latency N%", "INT4 quantization to fit N GB".

#### Training pipeline (deeper)
- **Data:** curation, deduplication, decontamination against eval sets, synthetic generation with a judge, data versioning.
- **Post-training:** SFT; LoRA and QLoRA; preference tuning (DPO, or RLHF with a reward model).
- **Run:** distributed training (FSDP, DeepSpeed); checkpointing; experiment tracking; compute budget; eval-in-the-loop on each checkpoint; early stopping on eval metrics.
- **Resume evidence:** "LoRA fine-tune on N examples", "DPO on preference pairs", "decontaminated against the eval set".

### Duty-to-Evidence Check (run on every JD)
1. Pick the role type from the JD title and responsibilities.
2. For each responsibility, find its duty cell or cells above.
3. Mark each cell as evidence on the resume (cite the bullet), evidence in source docs only, or a gap.
4. Gaps stay gaps. Extrapolate only from a concept the resume already names (e.g., "observability" → OpenTelemetry), never from tools the candidate hasn't used.

### Smell Test per Role (claims a reviewer discounts)
- **SWE:** "99.99% uptime" with no SLO, measurement window, or source.
- **Data:** "real-time" with no freshness number; "zero data loss" with no reconciliation.
- **ML:** accuracy with no held-out set, split method, or baseline.
- **AI:** "hallucination reduced N%" with no golden set, judge calibration, or sample size.

---

## 🔁 Technology Equivalence Map (key → interchangeable keywords)

Keys are **functions** the product needs, not vendors. Values are tools that do the same job, so they can stand in for each other in the vocabulary. The **Your stack** column lists only what is verified in `career-ops/cv.md`, the Q4 file, or the user's own statements. Mark anything else `[confirm]`.

### How to use it on a new JD
1. Extract every tool and keyword the JD names.
2. Find each one's key in the table below. If none fits, create a key, add the tool, and record the new key in the change audit.
3. Read the key's **Your stack** entry:
   - **You have a tool in the key, and it differs from the JD's tool:** keep your real tool. Use the key's category term in the JD's wording. Example: the JD asks for Pydantic Logfire, and you use LangSmith. The bullet reads "agent observability with LangSmith tracing." The JD's category appears, and Logfire doesn't, because you haven't used it.
   - **You have used the JD's exact tool** (verified in `cv.md` or your statements): name it.
   - **The key has no verified entry in your stack:** it's a gap. Don't swap. Report it.
4. Record each swap in the JD citation table with its key.

### Rules
- Never write a JD's tool into a bullet unless you used it. The map gives you vocabulary, not claims.
- When your stack changes (for example, LangSmith → Langfuse), update that row first, then the bullets.
- A tool that fits two keys goes in both.
- Verified means `cv.md`, the Q4 file, or a statement from the user. Anything else is `[confirm]`.

| Key | Interchangeable keywords | Your stack (source) |
| :--- | :--- | :--- |
| **Observability for AI agents** | LangSmith, Pydantic Logfire, Langfuse, Arize Phoenix, Braintrust, Helicone, OpenLLMetry (Traceloop) | LangSmith (current); Langfuse (planned, Product_Deep_Dives §6) |
| Evals for LLMs and agents | LangSmith evals, Braintrust, Promptfoo, Ragas, DeepEval, OpenAI Evals, Inspect | LLM-as-judge against expectation (user, 2026-10-20); no tool named |
| Agent orchestration | LangGraph, LangChain, CrewAI, AutoGen, LlamaIndex Workflows, OpenAI Agents SDK, Claude Agent SDK, Pydantic AI | LangGraph, LangChain (cv.md) |
| Tool and context protocol | Model Context Protocol (MCP), OpenAI function calling, Anthropic tool use, OpenAPI-described tools | MCP (cv.md) |
| LLM gateway and routing | OpenRouter, LiteLLM, Portkey, Cloudflare AI Gateway | OpenRouter (base .md only) |
| Structured output and validation | Pydantic, Instructor, JSON Schema, Zod | Pydantic (cv.md) |
| Vector store | MongoDB Atlas Vector Search, pgvector, Pinecone, Weaviate, Milvus, Qdrant, Elasticsearch, OpenSearch | MongoDB vector memory (cv.md) |
| Reranking | Cohere Rerank, cross-encoder rerankers (bge-reranker), Vertex AI Ranking API | hybrid reranking (Q4 file) |
| Embeddings | OpenAI text-embedding, Voyage, Cohere Embed, bge, Vertex AI embeddings | none verified |
| Self-hosted LLM serving | vLLM, SGLang, TGI, TensorRT-LLM, llama.cpp, Ollama (dev only) | vLLM, SGLang (stories.md, base .md) |
| Quantization | AWQ, GPTQ, bitsandbytes, GGUF | none verified |
| Fine-tuning techniques | LoRA, QLoRA, SFT, DPO, RLHF | none verified |
| Fine-tuning tooling | TRL, PEFT, Axolotl, Unsloth | none verified |
| Prompt and config versioning | Langfuse prompts, LangSmith prompt hub, PromptLayer, Git-tracked prompt files | none verified |
| Prototype UI | Streamlit, Gradio, Dash, Retool | Streamlit (cv.md) |
| Message broker | Apache Kafka, Google Pub/Sub, AWS SQS/SNS, Kinesis, RabbitMQ, Azure Event Hubs | Kafka (cv.md); Pub/Sub (user, 2026-10-20); SQS (unverified) |
| Change data capture | Debezium, Fivetran, Airbyte, AWS DMS, GCP Datastream | Debezium (cv.md) |
| Stream processing | Apache Flink, Spark Structured Streaming, Kafka Streams, Apache Beam, Dataflow | Flink (cv.md) |
| Batch transforms | dbt, Spark, PySpark, Polars, Pandas, SQL | SQL (cv.md) |
| Pipeline orchestration | Airflow, Dagster, Prefect, Kubeflow Pipelines, Metaflow, Azure Data Factory | Azure Data Factory (cv.md) |
| Durable workflows | Temporal, AWS Step Functions, Azure Durable Functions, Cadence | custom workflow engine (cv.md); not Temporal |
| OLAP warehouse | ClickHouse, Snowflake, BigQuery, Redshift, Databricks SQL, Apache Druid, Apache Pinot | ClickHouse (cv.md) |
| Document store | MongoDB, DynamoDB, Firestore, Cosmos DB | MongoDB (cv.md) |
| Relational database | PostgreSQL, MySQL, SQL Server, Aurora, CockroachDB | PostgreSQL (cv.md) |
| Cache and rate limiting | Redis, Memcached, Valkey | Redis leaky bucket (cv.md) |
| Data quality | Great Expectations, Soda, dbt tests, Monte Carlo | none |
| Lineage and catalog | OpenLineage, DataHub, Marquez, Atlan, Collibra | none |
| Table formats | Delta Lake, Apache Iceberg, Apache Hudi | none |
| Experiment tracking | MLflow, Weights & Biases, Neptune, Comet, ClearML | MLflow (extrapolated, [confirm]) |
| Hyperparameter search | Optuna, Ray Tune, W&B Sweeps, Hyperopt | none |
| Feature store | Feast, Tecton, Vertex AI Feature Store, SageMaker Feature Store, Hopsworks | none |
| Distributed training | PyTorch DDP, FSDP, DeepSpeed, Megatron-LM, Horovod | none verified |
| ML model serving | NVIDIA Triton, KServe, TorchServe, BentoML, Seldon | none |
| ML pipelines | Kubeflow Pipelines, Metaflow, SageMaker Pipelines, Vertex AI Pipelines | none |
| Deep learning framework | PyTorch, TensorFlow, JAX, Keras | PyTorch (cv.md) |
| Classical ML | scikit-learn, XGBoost, LightGBM | scikit-learn (unverified) |
| Drift monitoring | Evidently, WhyLabs, Arize, NannyML, Fiddler | none |
| GPU compute | GKE GPU node pools, EKS GPU node groups, AKS GPU pools, Vertex AI custom training, SageMaker training | GKE GPU node pools (cv.md) |
| Container orchestration | Kubernetes (GKE, EKS, AKS), OpenShift, Nomad, ECS | Kubernetes (GKE) (cv.md) |
| Containers | Docker, Podman, containerd | Docker (unverified) |
| Packaging | Helm, Kustomize | none |
| GitOps | Argo CD, Flux | none |
| Infrastructure as code | Terraform, OpenTofu, Pulumi, CloudFormation, Bicep | none |
| CI/CD | GitHub Actions, GitLab CI, Azure DevOps Pipelines, CircleCI, Jenkins, Google Cloud Build | Azure DevOps (cv.md); GitHub deploy path (user, 2026-10-20) |
| Runtime config secrets | GCP Secret Manager, AWS Secrets Manager, Azure Key Vault, Kubernetes Secrets | [confirm] where env secrets live |
| PII secret store | HashiCorp Vault, GCP Cloud KMS, AWS KMS, Azure Key Vault | Vault for PII (user, 2026-10-20) |
| Workload identity | GCP Workload Identity, AWS IRSA or Pod Identity, Azure Workload Identity | IAM service accounts [confirm binding] |
| Cloud load balancing and WAF | Google Cloud Load Balancing with Cloud Armor, AWS ALB with WAF, Azure Front Door with WAF | load balancer and allowlist [confirm] |
| Cloud networking | VPC, VNet, private GKE cluster | VPC layer (user, 2026-10-20) |
| Cloud platforms | GCP, AWS, Azure | GCP, Azure (cv.md) |
| Metrics and dashboards | Prometheus with Grafana, Datadog, GCP Cloud Monitoring, AWS CloudWatch, Azure Monitor | GCP Cloud Monitoring (cv.md) |
| Logging | GCP Cloud Logging, ELK or OpenSearch, Grafana Loki, Datadog Logs, CloudWatch Logs | shared logging library (user, 2026-10-20); backend [confirm] |
| Distributed tracing | OpenTelemetry, Jaeger, Grafana Tempo, Zipkin, GCP Cloud Trace, Datadog APM | OpenTelemetry (cv.md) |
| Error tracking | Sentry, Rollbar, Bugsnag | none |
| SLO and alerting | Sloth, Nobl9, Datadog SLOs, GCP SLO monitoring | alarms (user, 2026-10-20); no SLOs |
| Identity provider | Auth0, Okta, AWS Cognito, Keycloak, Firebase Auth, Microsoft Entra ID | Auth0 (cv.md) |
| Second factor | Email OTP, TOTP (authenticator app), SMS OTP, WebAuthn passkeys | email OTP (user, 2026-10-20) |
| Token standards | JWT, OAuth2, OIDC, SAML | JWT, OAuth2 (cv.md) |
| Access control | RBAC, ABAC, Open Policy Agent (OPA), Cedar | RBAC (cv.md) |
| Payments | Stripe, Adyen, Braintree, Fiserv, TSYS, Repay, PayPal | Stripe (cv.md) |
| US payroll provider | CheckHQ, Gusto, Rippling, ADP, Paychex, Deel | CheckHQ (cv.md) |
| Backend framework | NestJS, FastAPI, Express, Django, Spring Boot, Flask, Gin | NestJS, FastAPI (cv.md) |
| Frontend | React, Next.js, Vue, Angular, Svelte | none verified |
| API contracts | OpenAPI, protobuf and gRPC, Pact, Specmatic | gRPC, Protobuf (cv.md) |
| Load testing | k6, Locust, JMeter, Gatling, Artillery | none |
| Integration tests | Testcontainers, Docker Compose test stacks | none |
| ORM and migrations | SQLAlchemy with Alembic, Prisma, TypeORM, Django ORM, Flyway, Liquibase | SQLAlchemy (cv.md) |
| SaaS connectors | ServiceNow, Salesforce, QuickBooks, Jira, Slack, Zendesk, Outlook 365, Google Workspace, HubSpot | all listed (cv.md) |
| Ticketing | Jira, ServiceNow, Zendesk, Linear | Jira (cv.md); in-house, modelled on Zendesk and ServiceNow (cv.md) |

---

## 📋 Multi-Pass Execution Checklist for the Agent

When instructed to apply this skill to a new job posting:
1. **Pass 1: Decode the JD & Extract the Recruiter Checklist**:
   * Identify company stage, founder/executive blind spots, unsaid operational pressures, and the core architectural dilemma.
   * Forensically extract the **Recruiter's Requested Cheeseburgers**: every explicit requirement under "Minimum Qualifications", "Required Expertise", mandatory role verbs (e.g., *"lead and mentor"*), and exact technical strings.
   * **Construct the Expertise-to-Responsibility Crosswalk Matrix**: map every required expertise keyword directly to its target workstream responsibility.
   * **Look up every JD tool in the Technology Equivalence Map**: find its key, then apply the swap rule. Keep the candidate's real tool, and use the key's category term in the JD's wording. Name a JD tool only if the candidate used it.
2. **Pass 2: Derive the Ideal Employee Archetype**: Formulate the operating virtues and cultural persona.
3. **Pass 3: Draft the "Ideal Resume" Baseline (100% Match Target)**: Construct the theoretical gold-standard resume profile achieving 100% coverage of all required experiences, evaluation systems, and toolchains.
4. **Pass 4: Mine Authentic Lived Evidence Across Career Span**: Map candidate's authentic background (via `stories.md`, previous roles) to the ideal baseline, identifying lived parallels for every required domain across all roles without fabricating claims.
5. **Pass 5: Apply the Bullshit Filter**: Strip out all generic buzzwords and fairy-tale timelines; ensure technical failure modes are plausible.
6. **Pass 6: Craft 4-Part In-Bullet Qualifications (Zero-Skills-Section Rule & Responsibility Match)**: 
   * Write bullets using the 4-part qualification formula (Keyword + How Used + Where Used + Result/Reason).
   * Ensure 100% of required expertise keywords match declared JD responsibilities.
   * Ensure zero reliance on standalone skills lists alone—integrate 100% of required tools directly in-bullet across the timeline.
   * Ban vanity metrics: replace with concrete engineering reasons and functional outcomes.
   * Keep bullets tight and dense (**180–270 characters**), serving the exact cheeseburger without filler or hot dogs.
7. **Pass 7: Lint & Page Budget Audit**: Run `lint_bullets.py` and `compile_pdf.py` to guarantee **0 lint issues** and **exactly 2 pages**.
8. **Pass 8: Tone & Professionalism Audit (No Blame, No Sycophancy, Engineering Journal Voice)**: Verify that zero poison words, finger-pointing, cynical scapegoating, informal internet slang, or sycophantic corporate fluff exist in any bullet or header. Enforce the **Human Engineering Journal** voice: ensure zero AI slop verbs (*"spearheaded"*, *"orchestrated"*, *"pioneered"*), zero impossible perfection claims (*"guaranteed 100%"*, *"eliminated all risk"*), and ensure all metrics are realistic, incremental engineering upgrades.
9. **Pass 9: Laya / Jev System-1 Adherence Gate**: Execute `scripts/laya_resume_evaluator.py` to evaluate adherence against the job description. Must achieve `RECOMMEND_FOR_INTERVIEW`, `EXEMPLARY_FIT` ($\ge 90\%$), $\ge 90\%$ Cheeseburger qualification ratio, and 5/5 Adherence Gates passed.
10. **Pass 10: Mandatory Post-Run JD Citation Audit**: Present the Forensic Traceability Table at the end, citing verbatim JD requirements for every single modification made and explaining how each was woven into the story theme.
