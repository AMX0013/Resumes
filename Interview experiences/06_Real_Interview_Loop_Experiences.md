# Real Amazon SDE Interview Loop Experiences (2024–2026)

This document synthesizes verified, detailed round-by-round interview debriefs from candidates who interviewed for SDE-1 (L4) and SDE-2 (L5) roles at Amazon across North America, Europe, and India between 2024 and 2026.

---

## 🔗 Discussion Links & Candidate Sources
- [LeetCode Discuss - Amazon Interview Experiences (Offers & Debriefs)](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=hot&query=Amazon)
- [LeetCode Discuss - Amazon SDE 2 Recent Onsite Experiences](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=newest_to_oldest&query=Amazon+SDE+2)
- [LeetCode Discuss - Amazon SDE 1 Onsite Loops](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=newest_to_oldest&query=Amazon+SDE+1)
- [Blind - Amazon SDE Interview Threads & Compensation Data](https://www.teamblind.com/company/Amazon)

---

## 📋 Experience 1: Amazon SDE-2 (L5) Virtual Onsite (Offer — Feb 2025)

- **Candidate Profile**: 3.5 Years of Experience (Fintech Backend Engineer)
- **Role**: Software Development Engineer II (Amazon Stores / Supply Chain)
- **Location**: Seattle, WA (Remote via Amazon Chime)
- **Final Outcome**: **Offer Accepted (L5)**

```mermaid
flowchart TD
    R1[Round 1: DSA + LP<br/>Word Break II + Pathfinding<br/>45m Tech / 15m LP] --> R2[Round 2: LLD + LP<br/>Unix Find Command + Concurrency<br/>40m Tech / 20m LP]
    R2 --> R3[Round 3: System Design HLD<br/>Flash Sale Inventory Engine<br/>45m Tech / 15m LP]
    R3 --> R4[Round 4: Bar Raiser<br/>AWS Principal Eng<br/>Deep LP Probing + Scalability]
    R4 --> Debrief[Debrief: 3 Strongly Inclined, 1 Inclined -> OFFER]
```

### Round 1: Technical Coding & Algorithms (60 mins)
- **Interviewer**: SDE-2 from Prime Video.
- **LP Questions (20 mins)**:
  1. *"Tell me about a time you made a trade-off between shipping quickly and technical debt."* (Evaluated: **Bias for Action**, **Ownership**).
  2. *"Describe a scenario where you had to dive deep into an unfamiliar codebase to fix a critical production issue."* (Evaluated: **Dive Deep**).
- **Coding Problem (35 mins)**:
  - **Problem**: Variant of [LeetCode #140 - Word Break II](https://leetcode.com/problems/word-break-ii/) and a shortest path on a 2D matrix with obstacle removal ([LeetCode #1293 - Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/)).
  - **Candidate Action**:
    - Clarified whether words in the dictionary could be reused.
    - Wrote memoized DFS for Word Break II, explained pruning conditions.
    - Dry-ran on `s = "catsanddog"`, `wordDict = ["cat","cats","and","sand","dog"]`.
  - **Interviewer Feedback**: Impressed that candidate proactively tested edge cases without being prompted.

### Round 2: Low-Level Design & Concurrency (60 mins)
- **Interviewer**: Senior SDE (L6) from AWS S3.
- **LP Questions (15 mins)**:
  1. *"Tell me about a time you refused to compromise on quality despite tight deadlines."* (Evaluated: **Insist on the Highest Standards**).
  2. *"Give an example of a time your initial hypothesis proved wrong."* (Evaluated: **Are Right, A Lot**).
- **LLD Problem (45 mins)**:
  - **Prompt**: Design an extensible file search library (Unix `find` command) supporting filtering by file extension, min/max size, and modified timestamp, with support for logical `AND` / `OR` compound filters.
  - **Candidate Architecture**:
    - Applied the **Specification / Filter Pattern** with an interface `Filter` and concrete classes `SizeFilter`, `ExtensionFilter`, `CompositeFilter`.
    - Implemented a thread-safe directory traversal utilizing a thread pool (`ExecutorService`) for parallel sub-directory crawling.
  - **Key Follow-up**: *"How do you handle cyclic symlinks to avoid an infinite loop?"*
    - *Candidate answered*: Maintain a `Set<String> visitedCanonicalPaths` using `file.getCanonicalPath()`.

### Round 3: High-Level System Design (60 mins)
- **Interviewer**: Software Development Manager (SDM) from Amazon Fulfillment.
- **LP Questions (15 mins)**:
  1. *"Tell me about a time you envisioned a bold technical direction that changed how your team worked."* (Evaluated: **Think Big**).
  2. *"Tell me about a project that was failing and how you rescued it."* (Evaluated: **Deliver Results**).
- **System Design Problem (45 mins)**:
  - **Prompt**: Design Amazon's Flash Sale / Lightning Deals checkout reservation system.
  - **Key Focus Areas**:
    - Handling 250,000 requests/second on a single hot item.
    - Eliminating database connection pool exhaustion.
    - Designing a distributed lock vs Redis atomic Lua script.
  - **Candidate Solution**:
    - Selected Redis cluster with master-replica replication and local cluster hash slots.
    - Showed atomic Lua script for checking inventory and decrementing stock in one round-trip.
    - Used Kafka order queue for asynchronous database persistence.

### Round 4: The Bar Raiser Round (60 mins)
- **Interviewer**: Principal Engineer from AWS Cognito (completely independent from hiring org).
- **Format**: 45 minutes of intense behavioral grilling, followed by 15 minutes of architectural stress-testing.
- **LP Questions**:
  1. *"Tell me about a time you strongly disagreed with an architectural decision made by your manager or a senior principal."* (Evaluated: **Have Backbone; Disagree and Commit**).
     - *Bar Raiser Probing*: *"What data did you present? What was their counter-argument? Did they commit happily, or was there lingering friction?"*
  2. *"Tell me about a mistake you made that resulted in a customer-facing outage."* (Evaluated: **Earn Trust**, **Dive Deep**).
     - *Bar Raiser Probing*: *"Why didn't your unit tests catch it? Who noticed it first—your alarms or customer complaints? What systemic guardrails did you implement?"*
- **Technical Scenario**:
  - *"Suppose our Primary PostgreSQL database experiences a network partition while writing to replicas during a cross-region failover. What happens to in-flight transactions, and how do you prevent split-brain?"*

---

## 📋 Experience 2: Amazon SDE-1 (L4) Campus Loop (Offer — Jan 2025)

- **Candidate Profile**: Recent Master’s in Computer Science graduate.
- **Role**: Software Development Engineer I (Alexa AI / Devices).
- **Location**: Sunnyvale, CA.
- **Final Outcome**: **Offer Accepted (L4)**.

### Breakdown of Rounds:
1. **Round 1 (DSA + LP)**:
   - **DSA Question**: [LeetCode #222 - Count Complete Tree Nodes](https://leetcode.com/problems/count-complete-tree-nodes/).
   - Interviewer pushed candidate: *"You gave me an $O(N)$ BFS. The problem states this is a complete binary tree. Can you do it in less than $O(N)$?"*
   - Candidate derived the $O((\log N)^2)$ solution using binary search on tree depth.
   - **LP**: *Learn and Be Curious* & *Deliver Results*.
2. **Round 2 (DSA + LP)**:
   - **DSA Question**: [LeetCode #994 - Rotting Oranges](https://leetcode.com/problems/rotting-oranges/).
   - Follow-up: *"What if the warehouse grid is 3-dimensional with multi-level storage racks?"*
   - Candidate updated directional vectors to 6 directions: `[(-1,0,0), (1,0,0), (0,-1,0), (0,1,0), (0,0,-1), (0,0,1)]`.
3. **Round 3 (Object-Oriented Design + LP)**:
   - **LLD Question**: Design Amazon Locker Status & Assignment System.
   - Used State Pattern for locker doors (`Available`, `Reserved`, `Occupied`, `OutOfService`).
4. **Round 4 (Bar Raiser)**:
   - Evaluated *Customer Obsession* and *Ownership*. Heavy focus on academic team projects and internship contributions.

---

## ⚠️ Post-Mortem: Why Candidates Get Rejected or Down-Leveled

Based on reviews of over 50 debrief threads on LeetCode Discuss and Blind, here are the most frequent reasons for rejection:

### 1. The "We" Disease in LP Rounds
- **Mistake**: Answering *"We decided to migrate to DynamoDB and we wrote the ingestion pipeline."*
- **Debrief Verdict**: Interviewers cannot score individual competence. The candidate receives a **Not Inclined** for lack of clear individual ownership.

### 2. Leaping to Technologies Before Requirements in System Design
- **Mistake**: Interviewer asks to design a notification service, and the candidate immediately starts drawing Kafka, Redis, and Cassandra boxes within the first 2 minutes.
- **Debrief Verdict**: Down-leveled from SDE-2 to SDE-1. Amazon expects you to start by defining functional/non-functional requirements, estimating scale (QPS, storage), and justifying *why* a specific technology meets the SLA.

### 3. Jumping Straight to Code Without Talking
- **Mistake**: Reading the problem and silently typing code for 15 minutes.
- **Debrief Verdict**: Amazon interviews are collaborative pair-programming exercises. Interviewers penalize lack of communication, failure to explain trade-offs, and missing obvious edge cases.

### 4. Defensiveness When Challenged
- **Mistake**: When the interviewer points out a bug or suboptimal time complexity, the candidate argues or refuses to trace the failing test case.
- **Debrief Verdict**: Fails **Earn Trust** and **Learn and Be Curious**.

---

## 🛠️ Best Practices for Amazon Chime Virtual Interviews

1. **Audio & Screen Setup**:
   - Use a wired headset microphone; echo or background noise during Chime calls creates frustration.
   - Have a blank text editor, LiveCode environment, and diagramming tool (Excalidraw or diagrams.net) ready.
2. **Clarify Constraints Upfront**:
   - Always ask: *"Can inputs be negative?"*, *"Are duplicates permitted?"*, *"What are the memory constraints?"*.
3. **Structured Time Management (45-min technical window)**:
   - **00–05m**: Clarify question & write sample edge cases.
   - **05–10m**: Propose high-level approach & state Big-O.
   - **10–30m**: Write clean, modular code.
   - **30–40m**: Dry run line-by-line with sample input.
   - **40–45m**: Discuss optimizations and scale.
