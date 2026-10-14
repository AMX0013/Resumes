# Cover Letter: Senior/Staff Backend Engineer (Applied AI & Platform) — Close

**Candidate:** Amudheswaran Sankaranarayanan  
**Email:** amudheswaran.professional@gmail.com | **Phone:** +1 (716) 936-4552  
**Portfolio / GitHub:** [github.com/amudheswaran](https://github.com/amudheswaran) | **LinkedIn:** [linkedin.com/in/amudheswaran](https://linkedin.com/in/amudheswaran)  
**Target Team:** Applied AI, Communications & CRM Platform | **Company:** Close ([close.com](https://close.com))

---

Dear Close Engineering Team,

When I read your mandate for expanding applied AI, real-time communications, and agent infrastructure, it felt immediately close to home. 

Over the past two years at Blazeup, I lived directly inside this problem space. As a core contributor, I built our multi-tenant SaaS backend primarily in **TypeScript (NestJS)**—including an in-house CRM module with customizable sales pipeline stages, lead tracking, and automated outreach cadences that secured our first enterprise customer. Alongside the core platform, I built **Blazey**, our production agent harness written in **Python (FastAPI, Pydantic, LangGraph)**. 

To bridge our core data models with autonomous agents, I designed our workflow engine and connector library (spanning Stripe, Slack, Jira, QuickBooks, and Google Workspace), drawing direct architectural inspiration from **n8n's modular node execution model**. Instead of treating integrations as static, one-off webhook listeners, I structured each integration into declarative, bi-directional adapters and exposed them as **Model Context Protocol (MCP)** tools. This allowed Blazey to inspect schema definitions, traverse relational entities, and execute multi-step workflows while enforcing strict dual-identity RBAC—delegating user JWTs for interactive clicks while confining autonomous background loops to sandboxed service credentials.

Close feels like the natural next step because your three core pillars—**Communications** (WebSockets, Twilio, WebRTC, real-time call AI), **CRM** (an agent-ready structured context layer across MongoDB and Elasticsearch via MCP), and **Growth** (Stripe metered billing, AI credit top-ups, and agentic onboarding)—mirror the exact technical challenges I have been solving, but operating at a scale of billions of documents.

### Where Close's Engineering Blog Served as Our Blueprint

I have long followed *The Making of Close* (`making.close.com`). Close's first-principles, no-BS engineering culture has repeatedly provided concrete solutions to real production failure modes we encountered while scaling Blazeup:

1. **Combating MongoEngine Overhead (*"Introducing MongoMallard"*):**  
   When building our customer document store in MongoDB, we faced the exact bottleneck your team documented in 2013: standard MongoEngine was thrashing CPU cycles during serialization and issuing redundant queries. The specific flaw you identified—where reading an embedded reference like `contact.lead.id` triggered a blocking database read for the entire `lead` document despite the ObjectId already existing in parent BSON—mirrored our own profiler findings. We adopted the same engineering philosophy MongoMallard pioneered: strict lazy dereferencing, defensive handling of orphaned references (`SafeReferenceField`), and keeping transactional document models lean while decoupling heavy analytics to an OLAP store.

2. **Eradicating Zombie WebSockets (*"How We Improved Reliability Of Our WebSocket Connections"*):**  
   In our real-time messaging and softphone signaling layers, we encountered the identical "ghost ringing" failure mode your team diagnosed: client laptops sleeping or dropping Wi-Fi without emitting a TCP `FIN` packet, leaving the client believing the socket was healthy while the server lost the session. Your breakdown of RFC 6455 Ping/Pong control frames, heartbeat timeouts, and edge connection decoupling directly informed how we stabilized real-time event delivery and prevented WSGI thread exhaustion.

3. **Multi-Tenant Fair Scheduling & Process Isolation (*TaskTiger*):**  
   We experienced the exact failure modes of traditional Celery fleets: gradual memory fragmentation from C-extensions requiring periodic worker recycling, and unkillable rogue tasks hanging threads. TaskTiger's architecture—using an OS `fork()` per task batch to guarantee 100% memory reclamation upon exit, paired with dot-notation hierarchical subqueues (`queue.subqueue`) to prevent an enterprise bulk-import from starving interactive tenant jobs—is a masterclass in solving multi-tenant fairness from first principles.

4. **Distributed Clock-Drift Elimination (*LimitLion* & *"The Governor"*):**  
   When rate-limiting public APIs, traditional fixed-window counters allow devastating 2x burst spikes across window boundaries. LimitLion's implementation—executing the Token Bucket entirely in an atomic Redis Lua script while anchoring all time deltas to Redis's native `TIME` command rather than EC2 application clocks—eliminated distributed clock skew across our container fleet.

### Applied AI: A Builder's POV on Production Readiness

I share your philosophy on applied AI: I am a builder first who values shipping an iteration to fifty real customers over bikeshedding in code reviews. Working daily with coding agents (Claude Code, cursor) and shipping user-facing LLM systems has given me a concrete, battle-tested point of view on where agents fall over:

* **Context Drift & Hallucinated Traversals:** LLMs fail when given unbounded context or rigid linear chains. We cut inference costs by 25% and eliminated reasoning drift in Blazey by moving away from linear execution pipelines to cyclical LangGraph reflection loops, hybrid reranking, and dynamic token budgeting.
* **Deterministic Guardrails:** An agent cannot be trusted to blindly mutate billing state or CRM records without deterministic invariant checks. Every autonomous MCP action must run through schema validation, idempotency ledgers, and automated rollback boundaries.
* **The "Build a House You Want to Live In" Ethos:** In an applied AI CRM, developer experience and data model hygiene are synonymous. Clean Pydantic schemas, observable execution trajectories via telemetry, and reproducible cloud dev sandboxes are what separate reliable agentic software from fragile demos.

Whether it is optimizing the MongoDB context layer for agentic retrieval, hardening WebSocket streams for voice AI, or engineering Stripe metered billing for AI credit top-ups, I would be thrilled to bring my experience to Close.

Thank you for your time, consideration, and the open-source tooling you have shared with the engineering community.

Sincerely,  
**Amudheswaran Sankaranarayanan**  
amudheswaran.professional@gmail.com | +1 (716) 936-4552  
Buffalo, NY (Open to 100% Remote US)
