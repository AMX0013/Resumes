# Behavioral & Leadership Question Bank: Tailored for Artisan AI (Hands-on AI Tech Lead)

> **Role Focus**: Hands-on Technical Lead / Frontier Applied AI & Multi-Agent Systems  
> **Company**: Artisan (Creators of Ava, Aaron, Aria AI Employees)  
> **Candidate**: Amudheswaran Sankaranarayanan (Senior SWE & Tech Lead, Blazeup.ai / Terralogic)  
> **Format Purpose**: Each section provides targeted behavioral questions mapped to Artisan's core competencies and Amazon/Big-Tech leadership principles. Below each question are **suggestive notes and narrative hooks** grounded in your actual production experiences (SGLang/vLLM GPU serving, LangGraph/DAG orchestration, MCP tool-use, transactional outbox/CQRS, Flink CDC, semantic guardrails). Use these stubs to flesh out your STAR stories in your own voice.

---

## 🧭 Strategic Interview Themes for Artisan AI

Artisan's JD emphasizes:
1. **Agent Architecture, Tool-Use & Failure Recovery**: Making non-deterministic LLM agents resilient, stateful, and production-ready.
2. **Multi-Agent Coordination & Delegation**: Handling concurrent work, conflicting updates, race conditions, stale results, and knowing when a single agent or deterministic code is better.
3. **Discourse, Disagreements & Alignment**: Handling team friction over complex architectures (e.g., LangGraph vs. custom visual DAGs; fine-tuning vs. prompt/prefix caching; model decisions vs. hardcoded deterministic guarantees).
4. **Scrappy Bias for Action vs. High Standards**: Moving fast in an early-stage startup environment, shipping prototypes, but refusing to compromise on data consistency, idempotency, or safety.
5. **Observability, Evaluations & Honest Evidence**: Using LLM-as-a-judge, trajectory metrics, and telemetry rather than hype to make build-vs-buy decisions.

---

## 1. Technical Disagreements, Discourse & Team Alignment

### Q1.1: Tell me about a time you had a strong disagreement with team members or technical leadership over AI/Agent architecture. How did you handle the discourse and align the team?
- **Core Principle**: Have Backbone; Disagree and Commit / Are Right, A Lot / Effective Communication
- **Context & Resume Anchor**: Blazeup.ai — Architectural choice around Agent Orchestration and Tool Calling (e.g., adopting Model Context Protocol (MCP) vs. ad-hoc JSON tool endpoints; or building the Visual DAG Orchestration engine vs. adopting an off-the-shelf heavyweight framework).
- **Suggested Story Angles & Discourse Hooks**:
  - *The Dispute*: A teammate or manager wanted to hardcode multi-agent orchestration using nested if-else logic or raw sequential LLM calls, or conversely wanted to adopt a bloated, brittle framework that hid execution state. You advocated for standardizing on versioned MCP schemas and an explicit DAG execution model with state checkpoints.
  - *The Friction*: The other engineer felt MCP/DAG was "over-engineering" and would slow down initial feature shipping. They argued for fast regex/JSON parsing scripts.
  - *How you handled it*:
    - Avoided subjective debates. Built a quick side-by-side benchmark / POC demonstrating tool hallucination rates, parameter drift, and failure recovery between the two approaches.
    - Proved how MCP tool versioning and Pydantic validation prevented broken schema contracts across 3 separate microservice teams.
    - Met halfway: Established a clear phase 1 (core tools registered via strict schemas) while providing pre-built utility wrappers so feature engineers didn't feel bogged down.
  - *Outcome & Key Lesson*: Reduced tool calling validation failures to near-zero; other team members adopted the MCP standard for all new module integrations.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What was the exact debate? Who was involved? What was the breakthrough moment?]`

---

### Q1.2: Describe a situation where product or engineering leadership wanted to give an LLM full autonomy, but you insisted on hard deterministic guardrails and code guarantees.
- **Core Principle**: Earn Trust / Customer Obsession / Knowing what belongs to a model vs. code
- **Context & Resume Anchor**: Blazeup.ai — Ticket auto-solving agent with customer SOPs, or mutating financial/payroll data via Graph RAG and MCP tools.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Dispute*: Product management or a founder was excited about "100% autonomous agent resolution" and wanted the agent to directly execute database updates (e.g., ticket closure, credit issuance, or shift schedule changes) directly from LLM tool calls.
  - *The Risk You Saw*: Non-deterministic tool parameters, hallucinated customer IDs, or prompt injection from incoming customer tickets could trigger unauthorized state mutations.
  - *How you navigated the conflict*:
    - You didn't just say "no". You framed it around trust and blast-radius containment.
    - You designed a two-phase commit / human-in-the-loop gate in the Visual DAG engine: read operations (SOP retrieval, entitlement checks) were autonomous, but high-impact write operations required entitlement verification via Graph RAG and explicit policy checks.
    - Created semantic guardrails + Pydantic validation layers that intercepted tool payloads *before* database execution.
  - *Outcome*: Prevented catastrophic data corruption during edge-case tests; gave leadership confidence to ship auto-solving to production without fear of rogue mutations.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What specific scenario or edge case did you catch that proved your point?]`

---

### Q1.3: Tell me about a time you had to commit to a technical direction you initially opposed ("Disagree and Commit"). How did you ensure it succeeded?
- **Core Principle**: Have Backbone; Disagree and Commit / Teamwork
- **Context & Resume Anchor**: Blazeup.ai / Brani / JerseySTEM — Choice of database, serving framework, or message broker (e.g., Kafka vs. Redis PubSub, or MongoDB Vector Search vs. dedicated vector DB like Pinecone/Qdrant).
- **Suggested Story Angles & Discourse Hooks**:
  - *The Dispute*: You may have favored a specialized vector database (like Milvus or Qdrant) for latency and advanced hybrid search filtering, while the lead/team opted to leverage existing MongoDB Atlas Vector Search to minimize operational overhead and prevent multi-system data sync issues.
  - *How you committed*:
    - Once the team decided on MongoDB Vector Search for operational frugality, you didn't drag your feet or complain.
    - You dove deep into MongoDB's vector indexing algorithms, index pre-filtering, and optimized document embedding chunking to squeeze out sub-second retrieval.
    - Designed the two-tier memory store (short-term summaries + long-term vector embeddings) specifically tailored to MongoDB's strengths.
  - *Outcome*: Avoided managing another distributed infrastructure cluster while hitting the latency SLA (<800ms) required for customer ticket triage.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: How did you adapt your implementation once the decision was finalized?]`

---

## 2. Technical Leadership, System Failures & Production Debugging

### Q2.1: Tell me about the hardest production failure or degradation in an agentic/distributed system you personally owned and diagnosed. What was the root cause, how did you fix it, and how did you measure the recovery?
- **Core Principle**: Dive Deep / Deliver Results / Artisan Core Focus: Hardest Failure Fixed
- **Context & Resume Anchor**: Blazeup.ai — Multi-turn agent troubleshooting loop token bloat & context degradation, or SGLang/vLLM KV-cache memory exhaustion / OOM under concurrent load.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Failure*:
    - Multi-turn support tickets caused agent loops to exceed context windows or experience catastrophic context degradation ("lost in the middle"), leading to hallucinated ticket status or looping tool calls.
    - OR: High concurrency on GKE GPU node pools causing sudden GPU OOM crashes or vLLM queue spikes during bursty traffic, stalling real-time customer chats.
  - *How you diagnosed it (Dive Deep)*:
    - Looked beyond surface errors ("LLM timeout"). Analyzed OpenTelemetry traces and token consumption trajectories per conversation step.
    - Profiled KV-cache allocation and identified that repeating full system prompts + entire ticket histories on every tool-call hop was eating memory and driving up latency.
  - *The Fix*:
    - Engineered a sliding-window context compressor that dynamically summarized historical tool outputs while retaining critical ticket constraints.
    - Migrated Qwen 2.5 multi-hop tool execution to SGLang with RadixAttention prefix caching to share the KV-cache of static SOP guidelines across requests.
  - *Measurable Result*: Slashed per-query LLM costs by 25%, reduced p95 latency from several seconds to sub-second, and eliminated context-overflow crashes.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What metrics did you pull up on Grafana/OpenTelemetry? What was the 'aha!' moment?]`

---

### Q2.2: Have you ever made an architectural trade-off or technical shortcut under extreme deadline pressure that resulted in technical debt? How did you pay it down?
- **Core Principle**: Bias for Action vs. Insist on the Highest Standards
- **Context & Resume Anchor**: Blazeup.ai — Founding Developer phase: Text-to-dashboard agent or initial CDC pipeline to ClickHouse.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Situation*: When building the initial text-to-dashboard prototype for executives, you used direct SQL generation with dynamic query execution against ClickHouse to hit an urgent investor/customer demo deadline.
  - *The Debt & Vulnerability*: The initial prototype lacked strict schema validation, query timeouts, and multi-tenant isolation, risking expensive Cartesian join queries or schema scraping.
  - *How you addressed it*: Immediately after shipping the MVP and validating customer demand, you scheduled a refactor sprint. You introduced Pydantic schemas, enforced materialized view constraints via SQLAlchemy, and added query sandboxing with strict CPU/memory limits in ClickHouse.
  - *The Takeaway*: Proving that speed matters in 0-to-1, but you never leave unmonitored code bombs in production.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: How did you communicate the trade-off to stakeholders before shipping?]`

---

### Q2.3: Tell me about a time you had to make an urgent architectural or tooling decision with incomplete information (e.g., choosing between LLM serving engines, models, or frameworks).
- **Core Principle**: Bias for Action / Are Right, A Lot
- **Context & Resume Anchor**: Blazeup.ai — Evaluating vLLM vs. SGLang vs. llm-d on GKE GPU node pools.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Dilemma*: The team was scaling agent workloads. vLLM with PagedAttention was great for continuous batching of linear completions, but multi-step agent tool calling required frequent prefix sharing and multi-hop reasoning. SGLang was newer and rapidly evolving, with less documentation.
  - *Your Action*: Rather than getting stuck in analysis paralysis or endless research reading, you set up a 48-hour empirical benchmark on GKE. You deployed both engines against synthetic multi-turn agent traces simulating typical support ticket interactions.
  - *The Finding*: SGLang's RadixAttention delivered significant KV-cache reuse on repeated system prompts and SOP context, saving GPU memory and latency during multi-hop MCP tool execution. You used llm-d for declarative orchestration and zero-downtime rolling updates.
  - *Result*: Shipped an architecture that handled increased multi-agent load without provisioning additional expensive GPU instances.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What specific benchmark numbers convinced you?]`

---

## 3. Multi-Agent Systems, Concurrency & State Management

### Q3.1: In an agentic system, how do you handle concurrent state updates, stale results, or conflicting actions between agents or human users? Give an example from your work.
- **Core Principle**: Dive Deep / Deliver Results / Artisan Core Focus: Multi-Agent Coordination
- **Context & Resume Anchor**: Blazeup.ai — Visual DAG orchestration engine with human-in-the-loop gates, or CQRS write-model separation for ticket updates.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Problem*: When an autonomous agent is executing a multi-step workflow (e.g., gathering ticket info, querying database ER models, and proposing an SOP action), a human support agent or another worker might update the ticket status concurrently, leading to write conflicts or acting on stale data.
  - *Your Solution*:
    - Separated read and write pipelines using CQRS: Agents queried dedicated read projections while state mutations went through a transactional command bus with optimistic concurrency control (version checks/ETags).
    - Introduced idempotent execution keys for MCP tool actions and checkpointed state in the DAG engine before any external API mutation.
    - Added an automatic invalidation check: If state changed between the agent's initial plan and final execution step, the workflow halted and re-prompted or escalated to human review.
  - *Result*: Zero overwrites of human agent actions and reliable execution across distributed workers.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What was the exact concurrency failure that motivated this design?]`

---

### Q3.2: Tell me about a time you evaluated whether to use a complex multi-agent system versus a simpler deterministic baseline, and what trade-offs guided your decision.
- **Core Principle**: Invent and Simplify / Frugality
- **Context & Resume Anchor**: Blazeup.ai or JerseySTEM — Ticket triage / classification vs. full agentic resolution.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Temptation*: The team initially wanted a swarm of specialized agents (a "router agent", a "sentiment analyzer agent", an "SOP retriever agent", and a "response writer agent") passing conversational messages back and forth.
  - *Your Critique*: You observed that running 4 separate LLM inferences introduced compounding latency (3–5x slower), unpredictable failure modes, and high token costs for simple inquiries.
  - *The Simplified Architecture*: You pushed for a hybrid deterministic/agentic architecture:
    - Fast deterministic embedding classification / vector search for initial intent matching.
    - A single well-prompted agent with structured MCP tools for deep reasoning only when a ticket required multi-step tool execution.
    - Hardcoded state machines (FastAPI/LangGraph) for workflow branching rather than letting the LLM decide arbitrary routing steps.
  - *Result*: 60% latency reduction, predictable workflow boundaries, and far easier debugging in production logs.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: How did you convince the team that simpler was better?]`

---

## 4. Evaluation, Rigor & LLM Observability

### Q4.1: How do you know an AI system actually improved when you change a prompt, model, or tool schema? Tell me about an evaluation framework you designed.
- **Core Principle**: Insist on the Highest Standards / Dive Deep / Artisan Core Focus: Evals & Experimentation
- **Context & Resume Anchor**: Blazeup.ai — LLM-as-a-judge scoring pipeline and regression benchmarking before production rollouts.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Challenge*: Early on, engineers changed prompts or tool definitions based on "vibes" or testing 3–5 manual queries on their local machine, often unintentionally breaking edge cases in customer support SOP compliance.
  - *Your Engineering Leadership*:
    - Curated a benchmark dataset of historical ticket trajectories representing golden paths, ambiguous policies, edge-case complaints, and malicious prompt injections.
    - Built an automated evaluation pipeline running before CI/CD deployments using structured LLM-as-a-judge (evaluating tool selection accuracy, parameter correctness, SOP adherence, and tone).
    - Tracked regression deltas across latency, token cost, and accuracy scores.
  - *Impact*: Prevented at least two major regressions where a new open-source model checkpoint hallucinated parameter types on core billing APIs.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What were the rubric dimensions in your LLM-as-a-judge?]`

---

### Q4.2: Tell me about a time when metrics and anecdotes differed. How did you investigate the discrepancy?
- **Core Principle**: Dive Deep / Earn Trust
- **Context & Resume Anchor**: Blazeup.ai — User satisfaction vs. "ticket auto-solve rate" or CDC pipeline sync latency metrics.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Discrepancy*: Dashboard metrics showed a 95% "successful resolution" rate on automated tickets, but customer support leads complained that certain customer tickets were repeatedly reopening or users were frustrated.
  - *The Investigation*:
    - You dug into the raw MongoDB conversation logs and session replays.
    - Discovered that the agent was concluding the ticket when it reached an ambiguous policy state by politely saying *"I've noted this in your account"*, which triggered the automated "Closed" status without actually taking any remedial action.
    - The metric definition was flawed: it measured "clean exit of agent DAG" rather than "customer confirmed issue resolved".
  - *The Fix*: Changed the resolution criteria to require customer confirmation or explicit verification of database action execution. Added a specific "escalated to human" state rather than a silent close.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: How did you share this finding with management without deflecting blame?]`

---

## 5. Collaboration, Mentorship & Startup Velocity

### Q5.1: Artisan values people who move quickly, take responsibility for results, and surface problems early. Tell me about a time you noticed an impending project failure and intervened before it blew up.
- **Core Principle**: Ownership / Bias for Action / Think Big
- **Context & Resume Anchor**: Blazeup.ai / Brani — Debezium/Kafka/Flink CDC pipeline under heavy write loads or holiday traffic spikes.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Risk*: During initial scale testing of the real-time analytics engine, operational write spikes caused MongoDB change streams to choke and Kafka lag to climb exponentially, threatening multi-second stale reads on executive dashboards.
  - *Proactive Ownership*: Instead of waiting for the analytics team or clients to report out-of-sync dashboards, you immediately flagged the bottleneck to engineering leadership.
  - *Action*: Implemented the transactional outbox pattern with consumer idempotency keys and tuned Flink state checkpointing, reducing continuous synchronization latency to a dependable 400–800 ms.
  - *Result*: Shipped on schedule with rock-solid data integrity under production burst traffic.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What early warning metric tipped you off?]`

### Q5.2: Tell me about a time you mentored a junior engineer or helped team members level up on complex AI / distributed systems concepts.
- **Core Principle**: Hire and Develop the Best / Earn Trust
- **Context & Resume Anchor**: Blazeup.ai / JerseySTEM — Onboarding engineers to MCP standards, async event pipelines, or GPU serving basics.
- **Suggested Story Angles & Discourse Hooks**:
  - *The Challenge*: Team members who were strong standard web/API developers struggled with the asynchronous, non-deterministic nature of LLM agent tool calls and state machines.
  - *Your Action*:
    - Created internal RFCs and reusable boilerplate code demonstrating versioned MCP schemas and Pydantic validation decorators.
    - Hosted architecture walk-throughs breaking down how KV-caching, continuous batching, and DAG branching work under the hood.
    - Conducted empathetic, detailed PR reviews explaining *why* a particular prompt or tool schema would cause race conditions or hallucinated parameters.
  - *Impact*: Enabled 2 junior/mid developers to independently build and ship compliant agent tools without needing your continuous oversight.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: Who was the engineer and what specific feature did they successfully deliver?]`

### Q5.3: Tell me about a time you operated with extreme autonomy to take a high-level, ambiguous executive intent and translate it into a production architecture across teams.
- **Core Principle**: Ownership / Bias for Action / Invent and Simplify
- **Context & Resume Anchor**: Blazeup.ai — Agent Harness, Ticket Management API standardization & Dynamic NestJS Reflector for procedural memory.
- **Suggested Story Angles & Discourse Hooks**:
  - *The High-Level Directive*: In a single brief interaction, the CEO/PM expressed the need to expose backend services to our Agent Harness as well-explained Model Context Protocol (MCP) tools, but without bogging down backend engineers or slowing feature delivery.
  - *High Autonomy in Action*: Rather than asking for a multi-page spec or waiting for directions, you took complete ownership: explored all pathway permutations, mapped service dependencies, and proactively communicated the contract requirements needed across teams.
  - *The Solution (Dynamic NestJS Spec Reflector)*:
    - Anchored on the closest module at the time: **Ticket Management**. Audited and documented its API surface.
    - Built a reusable **NestJS Reflector** utilizing TypeScript metadata reflection (`Reflect.getMetadata`) that automatically inspects developer-maintained controller annotations, DTO validations, and docstrings, compiling them into versioned JSON-Schema/OpenAPI specs and registering them in the DB.
    - Rewrote the Agent Harness's MCP tool loader to read dynamically from this DB source.
    - Set up reactive webhooks so that when backend developers evolve endpoints, the tool definitions in the Agent Harness react and evolve automatically.
  - *Result*: Decoupled backend feature development from agent harness maintenance. The Agent Harness's **procedural memory** stayed in lockstep with live backend services without manual developer intervention.
  - *Your Notes / Specific Memories to Fill in*:
    - `[Write your personal reflection here: What was the exact interaction with the CEO/PM and how did you communicate the plan?]`

---

## 💡 Quick Tips for Delivering Answers to Artisan Interviewers
1. **Highlight System Boundaries**: Artisan builds AI employees (Ava, Aaron, Aria) that perform real-world tasks (sales, outreach, CRM). Emphasize how you ensure the agent doesn't send broken emails, leak customer data, or take unauthorized actions.
2. **Be Pragmatic About Models**: Talk about balancing open-source self-hosted models (Qwen 2.5 on SGLang) with commercial frontier models, focusing on latency, cost, and predictability.
3. **Keep the "I" Sharp**: Clarify your role as the Technical Lead who made the architecture choices and wrote the hard core code (the orchestration DAG, KV-cache tuning, guardrails).
