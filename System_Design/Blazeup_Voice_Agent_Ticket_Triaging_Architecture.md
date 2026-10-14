# Blazeup.ai System Design: Voice AI Agent for SOP-Driven Ticket Triaging & Service Desk Dispatch
### Real-Time Full-Duplex Call Ingestion, Multi-Tenant SOP RAG, and Autonomous Support Routing

> **System Overview**:  
> In enterprise B2B SaaS platforms (such as Blazeup's unified HR, Payroll, Benefits, and Shift Scheduling platform), customer support receives thousands of complex inbound phone calls daily from employees and HR admins.  
> 
> Rather than subjecting users to rigid, frustrating IVR phone trees (*"Press 1 for Payroll, Press 2 for Benefits"*), **Blazey** is a real-time conversational voice agent that:
> 1. Ingests full-duplex phone audio with sub-500ms turnaround latency.
> 2. Resolves caller identity, tenant organization, and RBAC permissions in real time.
> 3. Utilizes **Hierarchical RAG over Standard Operating Procedures (SOPs)** partitioned across specialized support team domains.
> 4. Executes conversational diagnostic workflows according to SOP decision trees to fill required ticket metadata slots.
> 5. Either resolves the issue immediately in-call via automated self-service APIs or creates a structured, prioritized ticket dispatched directly to the correct team queue with automated SLA countdowns.

---

## 1. End-to-End System Architecture Diagrams

### Figure 1: Real-Time Phone Call Ingestion, SOP RAG & Ticket Triaging Loop

```mermaid
flowchart TD
    %% 1. CALLER
    Caller["Enterprise Caller / Employee (Inbound Phone Call)"]

    %% 2. STAGE 1: TELEPHONY & INGRESS
    subgraph STAGE1["Stage 1: Voice Gateway & Acoustic Ingress (WebRTC / SIP)"]
        LiveKit["LiveKit SIP Gateway (Go Service)"]
        JitterBuffer["UDP Jitter Buffer & RTP Depacketizer"]
        VAD["Silero VAD & Dynamic Barge-In Detector"]
        ASR["Streaming ASR: Faster-Whisper (TensorRT)"]
    end

    %% 3. STAGE 2: IDENTITY RESOLUTION
    subgraph STAGE2["Stage 2: Caller Identity & Multi-Tenant Context Resolver"]
        ANIResolver["Caller ID / ANI Resolver"]
        TenantDB[("Multi-Tenant MongoDB & In-House CRM<br/>(User Org, RBAC, Active Services, Past Tickets)")]
    end

    %% 4. STAGE 3: BLAZEY AGENT & SOP RAG
    subgraph STAGE3["Stage 3: Blazey Agentic Runtime (FastAPI / LangGraph)"]
        DomainRouter["Intent Classifier & Support Domain Router"]
        SOPMemory[("MongoDB Vector Memory<br/>(Domain SOPs, Decision Trees, Escalation Rules)")]
        HybridRerank["BM25 + Dense Hybrid Reranker & Token Budgeter"]
        ActiveSOP["Active Standard Operating Procedure (SOP)"]
        DialogueNode["Diagnostic Slot-Filling & Multi-turn Dialogue"]
        DecisionNode{"Can Resolve In-Call?"}
        FulfillNode["Autonomous Action / FAQ Self-Service Resolution"]
        TicketGenNode["Structured Ticket Generator (Pydantic JSON Schema)"]
    end

    %% 5. STAGE 4: VOICE PLAYBACK & EGRESS
    subgraph STAGE4["Stage 4: Low-Latency Speech Synthesis & Audio Egress"]
        TTS["Streaming TTS (Kokoro / StyleTTS2 via ONNX)"]
        AudioOut["LiveKit Outbound Audio Streamer"]
        CallerEar["Caller Phone Earpiece"]
    end

    %% 6. STAGE 5: TICKET ROUTING & QUEUES
    subgraph STAGE5["Stage 5: In-House Service Desk & Queue Dispatcher"]
        QueueDispatcher["SLA Escalation Matrix & Team Queue Dispatcher"]
        QueuePayroll["Payroll & Tax Ops Queue (SLA: 2h)"]
        QueueBenefits["Benefits & Insurance Queue (SLA: 4h)"]
        QueueIT["IT, Access & Auth Queue (SLA: 1h)"]
        QueueGeneral["Tier-1 General Ops Queue (SLA: 8h)"]
        SlackAlerts["Slack & Email Notification Bridge (MCP Tools)"]
    end

    %% --- SEQUENTIAL FORWARD FLOW ---
    Caller -->|"1. SIP Inbound Stream"| LiveKit
    LiveKit -->|"2. Packet Stream"| JitterBuffer
    JitterBuffer -->|"3. 40ms PCM Chunks"| VAD
    VAD -->|"4. Speech Activity Confirmed"| ASR
    ASR -->|"5. Streaming Transcripts"| ANIResolver

    ANIResolver <-->|"6. Query User Org, Role & Active Products"| TenantDB
    ANIResolver -->|"7. Enriched Context State"| DomainRouter

    DomainRouter -->|"8. Route to Domain Collection"| SOPMemory
    SOPMemory -->|"9. Domain SOP Vectors"| HybridRerank
    HybridRerank -->|"10. Injected Step-by-Step SOP"| ActiveSOP
    ActiveSOP -->|"11. Constrained Diagnostic Prompt"| DialogueNode

    DialogueNode -->|"12. Conversational Questions (5-8 tokens)"| TTS
    TTS -->|"13. Synthesized Audio Packets (60ms)"| AudioOut
    AudioOut -->|"14. Real-time Audio Stream"| CallerEar

    DialogueNode <-->|"15. Evaluate State & Slot Completeness"| DecisionNode
    
    DecisionNode -- "Yes (FAQ / Self-Service Action)" --> FulfillNode
    FulfillNode -->|"16. Voice Confirmation"| TTS

    DecisionNode -- "No (Escalate / Assign to Team)" --> TicketGenNode
    TicketGenNode -->|"17. Emits Validated Ticket Schema"| QueueDispatcher

    QueueDispatcher -->|"Domain: W-4, Direct Deposit, Paystub"| QueuePayroll
    QueueDispatcher -->|"Domain: Health, 401k, Open Enrollment"| QueueBenefits
    QueueDispatcher -->|"Domain: SSO, MFA, Permissions"| QueueIT
    QueueDispatcher -->|"Domain: General Questions"| QueueGeneral
    QueueDispatcher -.->|"Async Webhooks / SLA Pager"| SlackAlerts
```

---

### Figure 2: Multi-Tenant SOP Knowledge Ingestion, Hybrid RAG & Token Budgeting Flywheel

```mermaid
flowchart TD
    %% 1. KNOWLEDGE SOURCES
    subgraph SOURCES["1. Enterprise SOP Knowledge Sources"]
        DocSOPs["Standard Operating Procedures (SOPs)<br/>(Notion / Confluence / Markdown)"]
        SLAMatrix["SLA Escalation Matrix & Team Ownership Rules"]
        TicketHistory["Resolved Ticket Gold Examples & Transcripts"]
    end

    %% 2. ETL & HIERARCHICAL CHUNKING
    subgraph ETL_PIPELINE["2. Intelligent Document Processing & Hierarchical Chunking"]
        Parser["Structural Markdown & Decision-Tree Parser"]
        Tagging["Metadata Tagger (Domain, Team, Severity, Required Slots)"]
        HierarchicalChunker["Hierarchical Chunker (Domain -> Category -> Action Step)"]
    end

    %% 3. MULTI-TENANT VECTOR INDEXING
    subgraph VECTOR_INFRA["3. Multi-Tenant Vector Indexing & Memory Layer"]
        Embedder["Dense Embedding Model (Text-Embedding-3 / BGE-Large)"]
        MongoVector[("Multi-Tenant MongoDB Atlas Vector Search<br/>(Partitioned by Tenant Org ID & RBAC Roles)")]
        BM25Index[("BM25 Keyword Index (Exact SKU / Error Code Match)")]
    end

    %% 4. INFERENCE QUERY ENGINE (BLAZEY AGENT)
    subgraph RUNTIME_RETRIEVAL["4. Runtime Query & Token Budgeting Engine (Blazey)"]
        CallerTranscript["Real-time Caller Utterance / Transcript"]
        HybridSearch["Hybrid Reciprocal Rank Fusion (Dense + BM25)"]
        CrossEncoder["Cross-Encoder Reranker (Top 10 -> Top 2 Essential Steps)"]
        TokenBudgeter["Token Budgeter & Prompt Compressor (Cuts Tokens by 25%)"]
        LangGraphNode["LangGraph Action State Machine"]
    end

    %% --- PIPELINE FLOW ---
    DocSOPs --> Parser
    SLAMatrix --> Parser
    TicketHistory --> Parser

    Parser --> Tagging
    Tagging --> HierarchicalChunker
    
    HierarchicalChunker -->|"Generate Dense Embeddings"| Embedder
    HierarchicalChunker -->|"Build Lexical Inverted Index"| BM25Index
    Embedder -->|"Store Vectors with RBAC Metadata"| MongoVector

    %% RUNTIME FLOW
    CallerTranscript --> HybridSearch
    MongoVector -->|"Semantic Candidate Vectors"| HybridSearch
    BM25Index -->|"Lexical Keyword Matches"| HybridSearch

    HybridSearch -->|"Top 10 Candidate Chunks"| CrossEncoder
    CrossEncoder -->|"Top 2 Ranked SOP Steps"| TokenBudgeter
    TokenBudgeter -->|"Compressed Context (Under 600 Tokens)"| LangGraphNode
```

---

## 2. Real-Time Telephony & Audio Ingress Layer

In an enterprise customer service setting, users call from cellular devices with background office or street noise.

### 1. WebRTC & SIP Inbound Streaming (Go Service)
* Built on **LiveKit** with custom Go transport workers.
* Manages concurrent SIP/RTP audio streams with zero-copy UDP packet buffers.
* Converts inbound audio streams (G.711 / Opus) into normalized 16 kHz 16-bit PCM chunks delivered in 40 ms windows.

### 2. Silero VAD & Dynamic Barge-In Detection
* **The Interruption Challenge**: In customer support, users frequently interrupt explanations (*"Wait, I already checked my bank account, it's not there"*).
* Silero Voice Activity Detection (VAD) runs with a 50 ms sliding window.
* When human speech is detected while the bot's TTS is streaming audio:
  1. An immediate `ABORT_PLAYBACK` signal cancels the outbound WebRTC audio buffer.
  2. The LangGraph agent runtime terminates any active downstream completion tasks.
  3. The conversational state smoothly transitions to ingest the new user clarification.

### 3. Streaming ASR (Faster-Whisper on TensorRT)
* Deployed in a GPU Docker container running **TensorRT** with FP16 precision.
* Injects contextual hotwords (e.g., *"W-4"*, *"1099-NEC"*, *"CheckHQ"*, *"ACH Direct Deposit"*) into the beam search decoder to ensure near-zero phonetic errors on domain-specific payroll and tax terminology.

---

## 3. Caller Identity & Multi-Tenant Security Boundaries

Unlike generic B2C bots, an enterprise agent **must know who is calling and what data they are permitted to see**.

### 1. Automatic Number Identification (ANI) Resolver
* When the call arrives, the caller's phone number (ANI) is queried against **MongoDB**:
  ```json
  {
    "user_id": "usr_99812",
    "organization_id": "org_blazeup_acme_corp",
    "role": "HR_ADMIN",
    "active_modules": ["PAYROLL", "EXPENSES", "SHIFTS"],
    "recent_tickets": ["TICK-4412", "TICK-4390"]
  }
  ```
* If the phone number matches multiple profiles (or is withheld), the agent smoothly opens with a short verbal verification step (*"Can you verify the last 4 digits of your work email?"*).

### 2. Dual-Identity RBAC Execution
* **Interactive Mode**: Actions querying or modifying employee records execute under the caller's delegated JWT permissions.
* **Service Principal Sandbox**: Background ticket creation and queue assignment execute under an audited, restricted service principal. An ordinary employee cannot ask the agent to triage a ticket that reveals salary data of other employees.

---

## 4. Blazey Agentic Runtime: The LangGraph State Machine

### Why the Pivot from Microsoft Semantic Kernel to LangGraph?
* In earlier iterations using linear agent frameworks (like Semantic Kernel), the workflow broke when users gave non-linear responses:
  * An employee says: *"I need to change my direct deposit, but wait, first tell me when this Friday's payroll will hit."*
* A linear pipeline crashes or loses state. **LangGraph** models the conversation as a **Cyclic State Machine** with persistent memory checkpoints.

```mermaid
stateDiagram-v2
    [*] --> IngestAudio
    IngestAudio --> ClassifyDomain
    ClassifyDomain --> RetrieveSOP
    RetrieveSOP --> DiagnoseAndFillSlots
    
    state DiagnoseAndFillSlots {
        [*] --> CheckMissingFields
        CheckMissingFields --> AskQuestion: Missing Fields > 0
        AskQuestion --> IngestAudio: Wait for Caller Response
        CheckMissingFields --> ReadyToDecide: All Fields Collected
    }

    DiagnoseAndFillSlots --> CanResolveInCall
    CanResolveInCall --> SelfServiceFulfill: Yes (API FAQ Action)
    CanResolveInCall --> GenerateTicket: No (Complex / Requires Team)
    
    SelfServiceFulfill --> SpeakConfirmation
    GenerateTicket --> DispatchToQueue
    DispatchToQueue --> SpeakConfirmation
    SpeakConfirmation --> [*]
```

### The Typed State Schema
```python
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class SupportDialogueState(BaseModel):
    caller_id: str
    organization_id: str
    caller_role: str
    detected_domain: str                       # e.g., "PAYROLL_DIRECT_DEPOSIT"
    active_sop_id: str                         # e.g., "SOP_PAY_04"
    extracted_slots: Dict[str, Any] = Field(default_factory=dict)
    missing_mandatory_slots: List[str] = Field(default_factory=list)
    can_resolve_self_service: bool = False
    in_call_action_result: Optional[str] = None
    ticket_payload: Optional[Dict[str, Any]] = None
    assigned_queue: Optional[str] = None
    sla_hours: int = 4
```

---

## 5. Hierarchical SOP RAG Subsystem

Support teams are partitioned by domain expertise:
* **Payroll & Tax Operations**: W-4 withholding errors, CheckHQ payroll discrepancies, direct deposit ACH failure, bonus taxation.
* **Benefits & Insurance**: Health insurance eligibility, 401(k) deduction match, open enrollment deadlines, COBRA.
* **IT, Access & Authentication**: SSO/SAML integration, MFA resets, role-based permission lockouts.
* **Tier-1 General Operations**: Office attendance, shift clock-in disputes, expense reimbursements.

### 1. Hierarchical Document Partitioning
Each SOP document is parsed and indexed hierarchically:
```
[Domain: Payroll] ──► [Category: Direct Deposit] ──► [SOP: ACH Return Code Handling]
  ├── Diagnostic Steps (Step 1: Check Return Code R01 vs R03)
  ├── Mandatory Slots (Bank Name, Last 4 digits, Return Code, Pay Date)
  ├── In-Call Resolution Threshold (Can employee re-enter in portal?)
  └── Escalation Queue (Payroll Ops Tier 2) + Target SLA (2 Hours)
```

### 2. Hybrid RAG Search (Dense Vector + BM25 Lexical)
* **Dense Semantic Embeddings (MongoDB Atlas Vector Search)**: Captures natural conversational phrasing (*"My money didn't show up in Chase this morning"* $\rightarrow$ maps to *Direct Deposit ACH Failures*).
* **Sparse Lexical Search (BM25)**: Matches exact financial/legal acronyms (*"ACH R01"*, *"W-4 Section 2(c)"*, *"IRS Notice 972CG"*).
* **Reciprocal Rank Fusion (RRF)**: Merges dense and sparse result lists to pick the exact matching SOP.

### 3. Dynamic Token Budgeting & Reflection Loops
* In long multi-turn support calls, feeding full transcripts and 10-page SOP documents blows the LLM context window, balloons costs, and increases Time to First Token (TTFT) from 100 ms to 1,200 ms.
* **What Blazeup Built**:
  * **Top-2 Cross-Encoder Reranking**: Strips out 80% of irrelevant policy clauses, keeping only the exact active diagnostic step.
  * **Dynamic Token Budgeter**: Compresses dialogue history into structured state slots. The raw prompt sent to the LLM is capped at **under 600 tokens**, reducing runtime inference costs by **25%** and preserving sub-120ms token generation latency.

---

## 6. In-Call Resolution vs Structured Ticket Dispatching

### Path A: Autonomous In-Call Resolution (Self-Service)
* If the SOP specifies an automated resolution (e.g., resending a direct deposit verification link, unlocking an employee shift clock-in lock, or providing payroll processing deadlines):
  1. The agent executes the corresponding backend API through a secured microservice connector.
  2. Confirms execution to the caller: *"I've just sent an encrypted verification link to your registered phone number. You can update your bank routing number directly there before the 5 PM cutoff."*
  3. Closes the ticket automatically as `Resolved - Self Service`.

### Path B: Specialized Human Escalation (Deterministic Ticket Generation)
* If human intervention is required (e.g., manual tax recalculation or wire trace):
  * The agent uses **Grammar-Constrained Decoding (Outlines / Pydantic JSON)** to guarantee that every required field defined by the SOP is populated:

```json
{
  "ticket_id": "TCK-2026-90412",
  "organization_id": "org_blazeup_acme_corp",
  "created_via": "VOICE_AGENT_BLAZEY",
  "caller": {
    "name": "Jane Doe",
    "phone": "+1-415-555-0199",
    "role": "EMPLOYEE"
  },
  "triage": {
    "domain": "PAYROLL",
    "category": "DIRECT_DEPOSIT_RETURN",
    "priority": "P2_HIGH",
    "root_cause_hypothesis": "ACH Return Code R01 - Insufficient account funds reported by receiving depository financial institution.",
    "mandatory_slots": {
      "pay_period_id": "PP-2026-W38",
      "disputed_amount": "$2,450.00",
      "bank_routing_last4": "4401"
    }
  },
  "routing": {
    "target_queue": "PAYROLL_TAX_OPS",
    "target_sla_hours": 2,
    "escalation_contact": "payroll-oncall@blazeup.ai"
  },
  "call_metadata": {
    "duration_seconds": 142,
    "confidence_score": 0.94,
    "audio_recording_s3": "s3://blazeup-voice-lake/2026/09/29/call_90412.wav"
  }
}
```

---

## 7. Service Desk Queue Dispatcher & SLA Escalation Matrix

Once generated, the ticket is injected directly into **Blazeup's In-House Service Desk Engine**:

| Support Team Queue | Query Domain Types | Default SLA | Automated Escalation Trigger |
| :--- | :--- | :--- | :--- |
| **IT, Access & Auth** | SSO failure, MFA lockout, Admin access loss | **1 Hour** | PagerDuty page to Security On-Call if SLA reaches 45m |
| **Payroll & Tax Ops** | Pay run missing, W-4 tax withholding, ACH return, CheckHQ | **2 Hours** | High-priority Slack webhook to `#ops-payroll-urgent` |
| **Benefits & Insurance** | 401(k) deduction mismatch, health claim dispute, open enrollment | **4 Hours** | Automated ticket reassignment to Senior Benefits Specialist at 3h |
| **Tier-1 General Ops** | Attendance clock-in dispute, expense report status, company calendar | **8 Hours** | Auto-digest email to HR team supervisor |

---

## 8. Analytics & Telemetry with ClickHouse

Every call transcript, extracted slot, triaging latency, and routing accuracy score is streamed via **Apache Kafka** into **ClickHouse** (leveraging the OLTP $\rightarrow$ OLAP sync pipeline):
* **Real-Time Service Desk Dashboards**: Built with sub-45ms P99 query latency to monitor ticket volume spikes across domains.
* **Natural Language Analytics Agent**: Managers can type natural language questions (*"Which customer organization had the highest volume of payroll tickets this week and why?"*), which the SQL agent compiles directly into ClickHouse queries against call and ticket tables.
