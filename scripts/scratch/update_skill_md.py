import os

target_file = r'c:\Users\Amudh\OneDrive\Documents\Github\Resumes\.agent\skills\first-principles-resume\SKILL.md'

with open(target_file, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Core Philosophy section: Add Tenet 11
old_snippet = """    * **The Golden Rule**: Good engineering is about making complex systems simple—never make straightforward work sound needlessly convoluted."""

new_tenet = """    * **The Golden Rule**: Good engineering is about making complex systems simple—never make straightforward work sound needlessly convoluted.
11. **The Logical Completeness & Baseline Mandate (The "Compared to What?" Test)**:
    * **The Trap**: Claiming an isolated performance improvement or architectural win (e.g. *"Cut serving TTFT by 65%"* or *"reduced latency by 4x"*) without stating the pre-existing baseline or the operational reason for the change. In technical loops, Senior and Staff Engineers immediately ask: *"Compared to what? What was the system running before, and why did you have to change it?"*
    * **The Standard**: Every architectural claim, performance boost, or systems migration must be **logically complete** by explicitly declaring:
      1. **The Pre-Existing Friction / Baseline**: What was the baseline workload or bottleneck (e.g. *heavy background agentic workflow builds running uncached prefill*)?
      2. **The Operational Pivot Reason**: What new product or systems requirement forced the change (e.g. *supporting regular on-the-fly interactive chat sessions that demanded sub-second responsiveness*)?
      3. **The Causal Mechanism**: How did the chosen tool/pattern directly solve the problem (e.g. *routing chat sessions to SGLang and vLLM with RadixAttention prefix caching on GPU pools*)?
      4. **The Grounded Comparison**: Stating the metric relative to that specific baseline (e.g. *cutting TTFT by 65% over uncached baseline serving*)."""

if old_snippet in content:
    content = content.replace(old_snippet, new_tenet, 1)
    print("Added Tenet 11 successfully.")
else:
    print("Warning: old_snippet not found in content!")

# 2. Add Section 5: The Logical Completeness & Baseline Audit in Mechanical Guardrails
guardrail_target = """### 5. Mandatory JD-Citing Change Audit (Forensic Traceability)"""

guardrail_addition = """### 5. The Logical Completeness & Baseline Audit (The "No Unsubstantiated Leaps" Rule)

Every bullet that cites a performance upgrade, architectural pivot, or distributed systems optimization must pass the **Logical Completeness Audit** before it is approved. 

Senior and Staff Engineers during technical screen loops have zero patience for metrics without context. If a candidate claims *"Cut latency by 65%"*, the immediate cross-examination is:
> *"What was your baseline? What was the system doing before? Why did you pick that tool? Why couldn't you keep doing what you were doing?"*

#### The 4-Part Logical Completeness Checklist:
Every systems bullet must answer all four questions in a single, tight breath:
1. **The Explicit Baseline / System Bottleneck:** Name the prior state or competing workload (e.g., *uncached prefill*, *heavy agentic workflow pipelines*, *direct micro-inserts into columnar storage*, *at-least-once webhook retries*).
2. **The Operational Pivot Reason:** State the functional tension or product requirement that made the status quo untenable (e.g., *on-the-fly interactive chat sessions demanding sub-second response*, *ClickHouse small-part table fragmentation*, *duplicate financial ledger transactions*).
3. **The Concrete Mechanical Lever:** State the precise engineering action taken (e.g., *routing to SGLang and vLLM with RadixAttention prefix caching*, *buffering micro-batches in Apache Flink*, *atomic Redis deduplication keys with TTL*).
4. **The Grounded Relative Outcome:** Express the outcome strictly relative to that defined baseline (e.g., *cutting TTFT by 65% over uncached baseline serving*, *stabilizing consumer lag at 400ms without part fragmentation*).

#### Hall-of-Fame Logical Completeness Audit:

| Screener Failure Mode (Incomplete / Unsubstantiated) | Staff Engineer Critique | Logically Complete Work Log (Adopted) |
| :--- | :--- | :--- |
| ❌ *"Cut serving TTFT by 65% on Kubernetes GPU pools by deploying SGLang RadixAttention prefix caching alongside vLLM."* | *"65% compared to what? Why were you running SGLang? What was the workload that suffered high latency?"* | ✅ *"Pivoted on-the-fly chat sessions from heavy agentic workflow pipelines to SGLang and vLLM with RadixAttention prefix caching on GPU pools, cutting TTFT by 65% over uncached baseline serving."* |
| ❌ *"Streamed enterprise telemetry into ClickHouse using Kafka and Flink, cutting latency by 4x."* | *"Writes are detrimental to an OLAP! Anyone can dump messages to ClickHouse. How did you prevent part exhaustion?"* | ✅ *"Engineered a high-throughput data ingestion pipeline using Debezium CDC, Kafka, and Apache Flink to stream telemetry into ClickHouse, buffering micro-batches to prevent small-part table fragmentation."* |
| ❌ *"Used Redis to guarantee idempotency across webhook endpoints."* | *"Why was idempotency an issue? Did you drop events or get duplicates? How did the key structure work?"* | ✅ *"Eliminated duplicate transactions and agent webhook re-executions by engineering an idempotent state ledger with Redis deduplication keys and webhook listeners, ensuring data consistency under network retries."* |
| ❌ *"Built a distributed key-value store in Go with Raft consensus."* | *"What failure modes did Raft handle? What did you do about network partitions or log growth?"* | ✅ *"Architected a distributed, fault-tolerant key-value store in Go implementing Raft consensus, leader election, log compaction, and gRPC routing pipelines to ensure linearizable consistency under network partitions."* |

---

### 6. Mandatory JD-Citing Change Audit (Forensic Traceability)"""

if guardrail_target in content:
    content = content.replace(guardrail_target, guardrail_addition, 1)
    print("Added Section 5 (Logical Completeness Audit) successfully.")
else:
    print("Warning: guardrail_target not found!")

# Also renumber the subsequent section: Verification Commands to 7
content = content.replace("### 6. Verification Commands", "### 7. Verification Commands")

with open(target_file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Updated {target_file} successfully.")
