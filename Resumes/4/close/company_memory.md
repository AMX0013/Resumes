# Close (close.com) — Engineering Architecture & Repository Memory

> **Target Role:** Senior / Staff Backend Engineer, Backend Platform  
> **Company Profile:** Bootstrapped & Profitable, ~130 people, 100% Remote (US), AI-Powered CRM  
> **Key Links:**  
> - Website: [close.com](https://close.com)  
> - GitHub: [github.com/closeio](https://github.com/closeio)  
> - Engineering Blog: [making.close.com](https://making.close.com)  
> - Careers / Ashby: [jobs.ashbyhq.com/close/5bf4629b-d2ee-4129-980f-e31b96185c9c](https://jobs.ashbyhq.com/close/5bf4629b-d2ee-4129-980f-e31b96185c9c)  
> - Leadership: Steli Efti (CEO & Co-founder), Thomas Steinacher (CTO & Co-founder), Phil Freo (VP of Product & Engineering)

---

## 1. Company Philosophy & Engineering DNA

Close is an outlier in the tech landscape: **bootstrapped, highly profitable, and fiercely pragmatic**. They have grown intentionally to ~130 people without taking hyper-dilutive VC rounds, cultivating an engineering culture that prizes:

1. **Extreme Engineering Density & Leverage:** Small, autonomous teams delivering massive scale. They build what moves the needle and open-source their infrastructure primitives.
2. **First-Principles Problem Solving:** When off-the-shelf tools fail or introduce bloat, they write focused, surgically optimized solutions (e.g., writing `ciso8601` in C when Python date parsing choked APIs, or building `TaskTiger` when Celery introduced operational opacity).
3. **Paved-Road Platform Engineering:** Platform engineers at Close build developer experiences and backend foundations for fellow engineers: eliminating friction, standardizing observability, and securing migrations.
4. **Pragmatic AI Dogfooding:** Daily coding-agent usage is standard. They built **DevDawg** (cloud dev environments) and **Spice** (an internal agent that already auto-approves safe PRs), aiming to safely expand agentic capabilities across the engineering lifecycle.

---

## 2. Core Open-Source Repositories (Deep Mechanical Analysis)

Close's open-source repositories provide direct visibility into their backend architecture and design philosophy.

```mermaid
flowchart TD
    Client["Client (Web / Mobile App)"]

    subgraph Ingress ["Edge & Transport Layer"]
        SocketShark["SocketShark (asyncio Edge WebSocket Router)"]
        APILayer["API Layer (Flask / FastAPI + ciso8601)"]
    end

    subgraph Backbone ["Redis Coordination Backbone"]
        RedisPubSub["Redis Pub/Sub (Real-time Broadcasts)"]
        RedisQueue["Redis Queues, ZSETs & Locks (TaskTiger)"]
        RedisThrottle["Redis Lua Token Buckets (LimitLion)"]
    end

    subgraph Workers ["Asynchronous Execution Layer"]
        TaskTiger["TaskTiger Workers (Fork-Isolated Subprocesses)"]
    end

    subgraph Persistence ["Data Stores & Event Streams"]
        Postgres[("PostgreSQL (Relational Billing & Core Entities)")]
        MongoDB[("MongoDB (Leads & Activity Logs via MongoMallard)")]
        Kafka[("Apache Kafka (Event Streaming)")]
        Elasticsearch[("Elasticsearch (Search & Filtering)")]
    end

    Client -->|"WebSockets (VoIP / Call State)"| SocketShark
    Client -->|"REST / GraphQL (HTTP)"| APILayer

    SocketShark -->|"HTTP Webhooks (Inbound Client Events)"| APILayer
    APILayer -->|"PUBLISH service.topic"| RedisPubSub
    RedisPubSub -->|"Broadcast Message"| SocketShark
    SocketShark -->|"Push Update"| Client

    APILayer -->|"Atomic Check/Consume"| RedisThrottle
    APILayer -->|"Enqueue Task & Set Lock"| RedisQueue

    RedisQueue -->|"Pop Batch / Scheduled Jobs"| TaskTiger
    TaskTiger -->|"Task Lock SET NX EX"| RedisQueue

    TaskTiger -->|"Bulk Writes"| MongoDB
    TaskTiger -->|"Relational Mutations"| Postgres
    TaskTiger -->|"Domain Events"| Kafka
    TaskTiger -->|"Sync Search Indexes"| Elasticsearch

    APILayer -->|"Document Queries (Lazy Ref)"| MongoDB
    APILayer -->|"Transactional Queries"| Postgres
```

---

### Deep Architectural Breakdown: Core Repositories (STAR Analysis with Engineering Blog Citations)

The following forensic breakdown grounds each repository in Close's published engineering blog posts (*The Making of Close* at `making.close.com`), production post-mortems, and public technical documentation.

---

#### 1. TaskTiger (`closeio/tasktiger`) — Distributed Background Job Engine

* **Citation & References:**
  * Close Engineering Blog: *"How We Built a Robust Webhook System"* ([making.close.com](https://making.close.com))
  * Repository & Specs: [`closeio/tasktiger`](https://github.com/closeio/tasktiger)
* **Situation (The Production Pain & Verified Ground Truth):**
  * *The Webhook & Ingestion Surges:* Close needed to process millions of asynchronous CRM events (email synchronization, Twilio call recordings, inbound webhooks, and customer-triggered automation sequences) without blocking HTTP API request threads.
  * *The Celery & RQ Pitfalls:* Standard task queues in the Python ecosystem introduced severe production failure modes:
    1. **Worker Memory Leaks & Fragmentation:** Long-running Python worker processes executing third-party libraries and C-extensions suffered from slow, progressive memory creep. Over days, worker memory expanded until the Linux OS OOM-killer violently killed worker processes mid-task.
    2. **Unkillable Runaway Tasks:** Because Python threads cannot be preemptively terminated without risking interpreter lock corruption, runaway tasks or frozen socket connections hung worker processes indefinitely.
    3. **Multi-Tenant Monopolization:** When a large enterprise customer initiated a bulk import of 500,000 leads, standard FIFO queues starved all other customers' high-priority interactive tasks (such as password resets or single email dispatches).
    4. **Race Conditions on Shared CRM Entities:** Two asynchronous tasks concurrently modifying the same Lead or Contact record resulted in silent data overwrite bugs without fine-grained distributed locking.
* **Task (Why Re-invent the Wheel?):**
  * Build a lean, Redis-native task queue that guarantees **zero memory bloat** via process isolation, **enforceable hard timeouts**, **multi-tenant fair scheduling (subqueues)**, and **atomic task-level mutual exclusion**.
* **Action (How It Was Engineered):**
  * **Fork-Based Worker Lifecycle:** TaskTiger's supervisor process issues a Unix `fork()` for each task (or batch of tasks). The child executes in an isolated memory space with a `SIGALRM` hard timeout. When finished, the child exits and the OS kernel immediately reclaims 100% of its memory pages.
  * **Atomic Distributed Locking:** Implements mutual exclusion using Redis atomic `SET NX EX` keys tied to task arguments. If locked, TaskTiger reschedules the task with exponential backoff rather than dropping it.
  * **State-Aware Unique Deduplication:** If an identical task is already queued, subsequent enqueues are ignored; however, if the task is *currently executing*, TaskTiger queues the next run to guarantee any state change occurring during execution is captured.
  * **Hierarchical Subqueues (`queue.subqueue`):** Dot-notation partitioning (e.g. `webhooks.tenant_A`, `webhooks.tenant_B`). TaskTiger uses round-robin Redis iteration over subqueues, ensuring no single tenant can starve the worker fleet.
  * **Batch Processing:** Workers can claim $N$ tasks in a single Redis transaction and pass them to one Python invocation, unlocking bulk database operations (`insert_many` / `bulk_update`).

```mermaid
sequenceDiagram
    autonumber
    participant Redis as Redis Broker
    participant Supervisor as TaskTiger Supervisor
    participant Child as Forked Child Worker
    participant DB as MongoDB / Postgres

    Supervisor->>Redis: Pop Task (e.g., sync.tenant_A)
    Supervisor->>Redis: SET lock:lead:123 NX EX 300
    alt Lock Held by Other Worker
        Redis-->>Supervisor: Lock Failed
        Supervisor->>Redis: Re-queue with exponential backoff
    else Lock Acquired
        Redis-->>Supervisor: OK
        Supervisor->>Child: fork() new subprocess
        Note over Child: Isolated memory space<br/>Sets SIGALRM timeout
        Child->>DB: Execute Task / Batch Write
        Child-->>Supervisor: exit(0) (OS reclaims memory)
        Supervisor->>Redis: DEL lock:lead:123 & Mark Complete
    end
```

* **Result & Observed Benefit:**
  * Completely eliminated worker OOM crashes and memory bloat.
  * Protected multi-tenant fairness across hundreds of concurrent background workloads.
  * Powered Close's resilient webhook delivery pipeline with automatic exponential retry backoffs and dead-letter queue isolation.
* **How Close Uses It in Production:**
  * Webhook delivery retry loops, Twilio telephony call log ingest, email drip campaigns, and CRM contact synchronization.

---

#### 2. SocketShark (`closeio/socketshark`) — Edge WebSocket Message Router

* **Citation & References:**
  * Close Engineering Blog: *"How We Improved Reliability Of Our WebSocket Connections"* ([making.close.com](https://making.close.com))
  * Repository & Specs: [`closeio/socketshark`](https://github.com/closeio/socketshark)
* **Situation (The Production Pain & Verified Ground Truth):**
  * *The Ghost Ringing Bug:* In Close's integrated calling and softphone feature, users suffered from an intermittent, infuriating bug: **a phone call would keep ringing in the web UI or play the ringtone indefinitely even after the call was already answered or terminated**.
  * *The Root Cause (Zombie WebSockets):* Network hiccups or sleep/wake cycles on laptops severed TCP connections without sending a TCP `FIN` packet. The client's browser believed the WebSocket was still open, while the server thought the client was gone (or vice versa).
  * *The WSGI Concurrency Bottleneck:* Standard Python WSGI servers (Flask on Gunicorn) use synchronous thread-per-request workers. Holding open tens of thousands of idle client WebSockets directly on the API server exhausted thread pools and file descriptors, while every rolling application deployment severed all active calls and real-time feeds.
* **Task (Why Re-invent the Wheel?):**
  * Decouple connection persistence from business logic:
    1. Keep core API services stateless and deployable without disconnecting user sessions.
    2. Maintain tens of thousands of idle connections asynchronously with minimal memory.
    3. Implement RFC 6455 Ping/Pong heartbeats to aggressively kill zombie connections.
    4. Allow backend services to push updates via simple Redis Pub/Sub commands.
* **Action (How It Was Engineered):**
  * **Asynchronous Edge Routing:** Built with Python `asyncio` and `websockets`. Sits as a dedicated edge service terminating TLS and managing persistent client connections.
  * **Redis Pub/Sub Outbound Broadcasting:** Application services stay completely oblivious to client socket details. When an event occurs, the API fires a simple Redis `PUBLISH service.topic {...}`. SocketShark listens and fans out frames to matching subscribers.
  * **HTTP Webhook Inbound Integration:** Client-originated WebSocket messages are validated and dispatched as asynchronous HTTP POST requests to internal backend APIs.
  * **Ticket-Based Ephemeral Authentication:** Clients obtain a short-lived token from the core API (cached briefly in Redis) and exchange it with SocketShark during the handshake, avoiding passing long-lived credentials over sockets.
  * **RFC 6455 Heartbeat Ping/Pong:** Backend sends periodic Ping control frames and expects Pong responses; if unanswered within a strict threshold, SocketShark terminates the zombie connection, triggering the client's `reconnecting-websocket` logic to establish a clean state.

```mermaid
sequenceDiagram
    autonumber
    participant Client as Browser (WebRTC / UI)
    participant API as Core API (Flask/FastAPI)
    participant Redis as Redis Pub/Sub
    participant Shark as SocketShark (asyncio)

    Client->>API: 1. Request Ephemeral Auth Ticket (HTTP)
    API->>Redis: Store ticket:abc123 (TTL 60s)
    API-->>Client: Return ticket:abc123

    Client->>Shark: 2. WebSocket Handshake (ticket:abc123)
    Shark->>Redis: Validate & Consume ticket:abc123
    Shark-->>Client: WebSocket Connected

    rect rgb(240, 248, 255)
    Note over Client,Shark: Real-Time Event Dispatch (Stateless API)
    API->>Redis: PUBLISH lead.123 {"event": "incoming_call"}
    Redis->>Shark: Fanout Message to Subscribed Channel
    Shark->>Client: Push WebSocket Frame to Connected Rep
    end
```

* **Result & Observed Benefit:**
  * Completely eradicated the "ghost ringing" call bug and dead UI states.
  * Enabled zero-downtime rolling deploys for the core backend API without terminating live user connections or softphone audio calls.
* **How Close Uses It in Production:**
  * Live softphone signaling (WebRTC call ringing, mute/hold/transfer states), team collision detection (notifying an agent if a teammate is currently viewing/dialing a contact), and live shared inbox streams.

---

#### 3. LimitLion (`closeio/limitlion`) — Distributed Microsecond Token-Bucket Throttler

* **Citation & References:**
  * Close Engineering Blog: *"The Governor: A PID Controller for Rate Limiting"* ([making.close.com](https://making.close.com))
  * Conceptual Inspiration: Stripe’s *"Scaling your API with rate limiters"*
  * Repository & Specs: [`closeio/limitlion`](https://github.com/closeio/limitlion)
* **Situation (The Production Pain & Verified Ground Truth):**
  * *Public API Abuse & Boundary Bursts:* Close exposes a high-throughput public REST API for integrations (Zapier, HubSpot, custom scripts). Standard fixed-window limiters (e.g. `INCR` in Redis expiring every 60 seconds) permitted double-rate spikes across window boundaries (e.g., spending full quota at second 59.9 and another full quota at second 60.1), which battered downstream databases.
  * *Server Clock Skew:* Coordinating rate limits across distributed application pods using local server time (`datetime.now()`) resulted in race conditions and inconsistent quota enforcement due to NTP clock drift between AWS EC2 instances.
* **Task (Why Re-invent the Wheel?):**
  * Implement an atomic Token Bucket algorithm in Redis that:
    1. Executes in a single network roundtrip.
    2. Eliminates application-level server clock skew.
    3. Allows dynamic quota and burst tuning without redeploying code.
* **Action (How It Was Engineered):**
  * **Token Bucket in a Single Redis Lua Script:** LimitLion executes the entire token replenishment and consumption math inside an atomic Redis Lua script via `EVALSHA`.
  * **Redis Server `TIME` as Ground Truth:** Rather than relying on the client's clock, the Lua script calls Redis’s internal `TIME` command (available in Redis 3.2+). All token refill math is calculated against the microsecond clock of the Redis server itself, eliminating distributed clock drift.
  * **Dynamic Knobs in Redis Hashes:** Limit parameters (rates, burst factors, window sizes) are stored in Redis hash keys (`throttle:[name]:knobs`), allowing live operational adjustments during traffic surges.

```mermaid
flowchart TD
    Req["Incoming API Request"] --> Check["Call LimitLion via Redis EVALSHA"]
    subgraph RedisLua ["Redis Single-Threaded Lua Engine"]
        TimeCmd["1. Call Redis TIME (Microsecond Resolution)"]
        Replenish["2. Refill Tokens based on Delta Time & Rate"]
        Compare{"3. Available Tokens >= 1?"}
        Consume["4. Decrement Token & Update Timestamp"]
        Reject["5. Return Rate Limit Exceeded (429)"]
    end
    Check --> TimeCmd
    TimeCmd --> Replenish
    Replenish --> Compare
    Compare -- "Yes" --> Consume
    Compare -- "No" --> Reject
    Consume --> Allow["Allow Request to Core API"]
```

* **Result & Observed Benefit:**
  * Atomic rate limiting evaluated in microseconds with zero distributed locking overhead.
  * Perfect traffic smoothing that protects core MongoDB and PostgreSQL instances from traffic spikes.
* **How Close Uses It in Production:**
  * Public REST API rate limiting, webhook outbound delivery throttling, and third-party API quota compliance (Twilio, Mailgun).

---

#### 4. MongoMallard (`closeio/mongomallard`) — High-Performance MongoDB ORM

* **Citation & References:**
  * Close Engineering Blog: *"Introducing MongoMallard: A fast ORM based on MongoEngine"* (Published June 28, 2013 on [making.close.com](https://making.close.com))
  * Repository & Specs: [`closeio/mongomallard`](https://github.com/closeio/mongomallard)
* **Situation (The Production Pain & Verified Ground Truth):**
  * *The MongoEngine CPU Bottleneck:* In 2013, Close’s backend was heavily standardized on MongoEngine and Flask. Profiling with an extended `flask-debugtoolbar` revealed that **MongoEngine was the single largest CPU and response-time bottleneck on their API**.
  * *Eager Dereferencing Tax:* In MongoEngine, accessing an embedded reference (e.g. `contact.lead.id`) inadvertently triggered a full, blocking MongoDB read to fetch the entire `lead` document—even though the `id` was already sitting right inside the `contact` document's BSON!
  * *Constructor Overhead:* Instantiating thousands of complex Python objects with heavy validation and metaclasses burned CPU cycles during standard serialization.
  * *Broken Reference 500s:* If a referenced document was deleted, standard MongoEngine threw unhandled `DoesNotExist` exceptions, crashing list queries.
* **Task (Why Re-invent the Wheel?):**
  * Create a fork/derivative of MongoEngine that was API-compatible with existing models but:
    1. Cut object initialization overhead.
    2. Made document referencing truly lazy.
    3. Safely handled deleted/broken references without 500 crashes.
* **Action (How It Was Engineered):**
  * **Lazy `ReferenceField`:** MongoMallard's `ReferenceField` returns a lazy proxy. When code calls `contact.lead.id`, MongoMallard reads the ID directly from the parent document with **0 database queries**. It only issues a query if a non-ID property (e.g., `contact.lead.name`) is accessed.
  * **`SafeReferenceField`:** Returns `None` instead of throwing unhandled exceptions if the target referenced document is missing.
  * **Optimized Instantiation:** Bypasses redundant validation and metaclass overhead when hydrating documents already stored in MongoDB.

```mermaid
flowchart TD
    Query["Query Lead with Embedded Reference"] --> Fetch["Fetch Lead Doc from MongoDB"]
    Fetch --> Proxy["Wrap Reference in Lazy Proxy"]
    Proxy --> CheckAccess{"Field Accessed on Reference?"}
    CheckAccess -- "ref.id" --> Direct["Read ID from Parent Document<br/>(0 DB Queries)"]
    CheckAccess -- "ref.name or other" --> LazyFetch["Issue Secondary Query to MongoDB<br/>(1 DB Query on Demand)"]
```

* **Result & Observed Benefit:**
  * Cut API response times and CPU usage across document-heavy endpoints by up to 50%.
  * Eliminated thousands of redundant database read roundtrips on list and search endpoints.
* **How Close Uses It in Production:**
  * Powering high-velocity CRM lead timelines, activity rollups, and contact search APIs.

---

## 3. The Backend Platform Mandate & Strategic Initiatives

The newly formed **Backend Platforms** team is charged with modernizing Close's infrastructure and developer experience.

| Initiative | Current State & Technical Tension | Strategic Platform Target |
| :--- | :--- | :--- |
| **Flask $\to$ FastAPI Migration** | Legacy Flask WSGI endpoints with blocking I/O patterns and manual `cleancat` schema parsing. | Async-first FastAPI foundation with native `asyncio`, Pydantic v2 schemas, automated OpenAPI documentation, and dependency injection. |
| **API Architecture** | Hybrid REST + GraphQL serving multi-tenant CRM queries. | Paved-road patterns for auth, RBAC permissions, predictable caching, and consistent error handling across REST and GraphQL. |
| **Database & Migrations** | Dual-datastore persistence: MongoDB (historical lead/activity documents) and PostgreSQL (relational billing, core entities). | Automated, zero-downtime migration frameworks, contract testing, and data consistency across dual datastores. |
| **Production Observability** | Distributed microservices and async workers communicating via Kafka, Redis, and HTTP. | Unified OpenTelemetry tracing, context propagation across TaskTiger/Kafka, structured logging, and golden-signal dashboards. |
| **AI Dev Platform (DevDawg)** | Need for frictionless local/staging testing environments. | Cloud development environments matching the full multi-service stack for fast iteration by engineers and autonomous agents. |
| **AI Agent Layer (Spice)** | Spice currently auto-approves simple, low-risk pull requests. | **Team's biggest project:** Safely expanding Spice's review surface across core backend systems without introducing security or regression risks. |

---

## 4. The "Spice" AI Agent Challenge: Staff Platform Perspective

Expanding **Spice** from auto-approving minor PRs to evaluating complex backend changes requires platform-level rigor:

1. **Deterministic Verification over Pure LLM Judgment:**
   * An LLM cannot simply "read" a diff and decide safety.
   * Spice must execute sandboxed test suites inside **DevDawg** environments, analyzing code coverage deltas, AST mutations, and database migration safety (e.g., locking column additions, index creations).
2. **Dual-Identity RBAC & Execution Boundaries:**
   * Ensuring Spice operates within sandboxed permissions (`bot_actor` scopes) without privilege escalation into production credentials or sensitive customer data.
3. **Observability & Audit Trails:**
   * Structured rationale logging for every automated approval or rejection, allowing platform engineers to monitor drift and false-positive rates.

---

## 5. Referral & Outreach Playbook

When reaching out to Close team members or engineering leadership (such as Phil Freo, Thomas Steinacher, or Backend Platform peers), the message must reflect **their specific culture**: zero fluff, deep respect for their open-source stack, and immediate relevance to their current roadmap.

### Key Conversational Hooks to Strike
* **Pragmatic Architecture:** Mention your appreciation for their open-source tooling (`TaskTiger`'s fork model, `SocketShark`'s Redis pub/sub decoupling, and `ciso8601`'s C-level optimization).
* **The Platform Intersection:** Highlight experience in both **hardened backend systems** (async Python/FastAPI, distributed queue locking, zero-downtime DB migrations) and **pragmatic AI agent development** (guardrails, evaluation harnesses, sandboxed execution).
* **Culture Fit:** Bootstrapped mindset, high ownership, building for other engineers, and having an opinionated POV on coding agents.

### Tailored Outreach Templates

#### Option A: Outreach to Engineering Leadership (VP / CTO / Hiring Manager)
```markdown
Subject: Close's Backend Platforms team & scaling Spice safely

Hi [Name],

I saw Close is spinning up a new Backend Platforms team to pave the road from Flask to FastAPI, level up observability, and expand Spice's review surface.

I've long admired Close's pragmatic engineering ethos—tools like TaskTiger (fork-based worker isolation and Redis task locking) and ciso8601 are masterclasses in solving real systems bottlenecks without adopting bloated vendor stacks.

My background centers on high-throughput Python platform engineering (FastAPI migrations, queue idempotency, and distributed tracing) combined with hands-on agentic development—specifically building deterministic guardrails, AST verification, and sandboxed test runners for autonomous coding agents.

I'd love to learn more about where the Backend Platforms team is focusing over the coming quarters and share how my experience could help accelerate the roadmap. Would you be open to a brief chat this week?

Best regards,
Amudheswaran Kumar
[LinkedIn Profile] | [GitHub Profile]
```

#### Option B: Outreach to a Senior/Staff Peer Engineer (Referral Ask)
```markdown
Subject: Question on Backend Platforms & agentic workflows at Close

Hi [Name],

I noticed Close is hiring for the new Backend Platforms team to build paved roads (Flask→FastAPI, observability) and scale Spice across more of the review surface.

As someone who works heavily with async Python, distributed systems (Redis/Kafka), and daily agentic coding workflows, Close's approach immediately caught my attention—especially the engineering depth behind TaskTiger and SocketShark.

I'm preparing to apply for the Senior/Staff Backend Platform role. I'd love to hear your perspective on the day-to-day engineering culture and what the team needs most from its first platform hires. If you feel my background aligns, I'd be incredibly grateful for a referral.

Happy to share my resume and relevant projects if you're open to it. Thanks so much for your time!

Best,
Amudheswaran Kumar
```

---

## 6. Checklist for Resume Creation (Next Step)

When tailoring the resume for this position:
- [ ] Emphasize **Python depth**: FastAPI, `asyncio`, typing/Pydantic, profiling, memory management, and C-extension / performance awareness.
- [ ] Highlight **Distributed Systems & Queues**: Redis data structures, task locking, idempotency, Kafka streaming, and background worker concurrency.
- [ ] Detail **Database Migrations & Data Stores**: MongoDB and PostgreSQL schema evolutions, query optimization, connection pooling.
- [ ] Showcase **Developer Experience (DX) & Paved Roads**: Internal libraries, standardized auth/RBAC, CI/CD pipelines, containerized local dev environments.
- [ ] Feature **Production LLM / Agentic Systems**: Building coding agents, sandboxed tool execution, automated code review verification, and LLM evaluation guardrails.
- [ ] Enforce **First-Principles Linting**: Strict 150–330 character budgets, evocative engineering analogies, no cynical/blaming tropes, and zero corporate fluff.
