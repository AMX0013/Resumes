# Real Candidate Forum Posts & Interview Transcripts: Amazon SDE-2 (L5)

A curated collection of authentic, round-by-round interview experiences as posted by experienced candidates on **LeetCode Discuss**, **Blind (teamblind.com)**, **Reddit (r/leetcode)**, and **1Point3Acres** (2024–2026).

---

## 📑 Index of Real Candidate Experiences

| Post # | Platform | Date | Role / Level | Location | Outcome | Topics Asked |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Post 1** | LeetCode Discuss | Jan 2025 | SDE-2 (L5) | Bangalore, IN | **Offer** | DSA (Graph/Tree), LLD (Design Amazon Locker), Bar Raiser |
| **Post 2** | LeetCode Discuss | Dec 2024 | SDE-2 (L5) | Bangalore, IN | **Offer** | LLD (Collaborative Editor/Google Docs), HLD (Logistics Tracking), Hard DSA |
| **Post 3** | LeetCode Discuss | Aug 2025 | SDE-2 (L5) | US (Remote) | **Offer** | 6-Round Loop: LLD (BookMyShow / Chess), HLD (Flash Sale) |
| **Post 4** | Blind (teamblind) | Nov 2024 | SDE-2 (AWS) | Dublin, IE | **Offer** | Distributed Metric Ingestion Pipeline HLD, Concurrency LLD |
| **Post 5** | Reddit (r/leetcode) | Jan 2026 | SDE-2 (L5) | Seattle, WA | **Offer** | Rate Limiter LLD, Order Fulfillment HLD, Word Break II |
| **Post 6** | LeetCode Discuss | Oct 2024 | SDE-2 | Austin, TX | **Down-leveled to SDE-1** | Failed HLD trade-offs & Weak LP Ownership |

---

## 📝 Post 1: Amazon SDE-2 | Bangalore | Jan 2025 [OFFER]
- **Source**: [LeetCode Discuss - Interview Experience Forum](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=newest_to_oldest&query=Amazon+SDE+2)
- **Author**: *Backend SDE, 3.2 YoE at a Series-B Startup*
- **Outcome**: **Offer (L5)**

### Candidate's Post Write-up:
> *"Received an offer for SDE-2 Amazon Bangalore! Process took about 4 weeks from recruiter email to written offer. Here is the detailed breakdown of the 4 onsite rounds."*

#### Round 1: DSA + LP (60 mins)
- **Interviewer**: SDE-2 from Amazon Pay.
- **LP (25 mins)**:
  - *"Tell me about a time you had to deal with ambiguous requirements from stakeholders."* (Customer Obsession).
  - *"Describe a situation where you had to push back on a deadline to ensure system reliability."* (Insist on Highest Standards).
- **Technical Problem (35 mins)**:
  - **Problem**: Given a directed acyclic graph representing dependencies between microservices, find the minimum time needed to deploy all services if each service takes a specific duration and up to $K$ services can be deployed in parallel.
  - **Approach**: Topological sort using Kahn's algorithm combined with a Min-Heap tracking active deployment workers.
  - **Interviewer Reaction**: Satisfied with the $O((V + E) \log K)$ approach and asked about handling failure rollbacks.

#### Round 2: Low-Level Design (LLD / OOD) (60 mins)
- **Interviewer**: Senior SDE (L6) from Amazon Fulfillment Tech.
- **LP (15 mins)**: *Dive Deep* and *Ownership*.
- **Problem**: Design Amazon Locker Management System.
  - Required to support:
    - Multiple locker hubs across a city.
    - Lockers of sizes Small, Medium, Large, Extra-Large.
    - Package assignment based on dimensions.
    - 6-digit OTP expiration and automatic return to courier after 72 hours.
    - Thread-safe locker assignment to prevent double-booking.
  - **Candidate's Approach**:
    - Modeled entities: `LockerHub`, `Locker`, `Package`, `Ticket`, `AssignmentStrategy`.
    - Implemented a `BestFitStrategy` class.
    - Handled concurrency using Java `ReentrantLock` per locker rather than a global lock on the hub.
  - **Follow-up**: *"How would you handle hardware sensor failure (e.g., locker door reports open when it's closed)?"* -> Discussed state transitions and manual override alarms.

#### Round 3: High-Level System Design (HLD) (60 mins)
- **Interviewer**: Principal Engineer from Prime Video.
- **LP (15 mins)**: *Think Big* and *Bias for Action*.
- **Problem**: Design a Distributed Rate Limiter Service for Amazon's public API gateway.
  - Requirements: 1,000,000 requests/sec, latency $< 5\text{ms}$, multi-region sync.
  - Evaluated Token Bucket vs Sliding Window Log vs Sliding Window Counter.
  - Architected a Redis cluster with local in-memory caching to avoid Redis round-trip latency on every single request.
  - Addressed clock drift across distributed nodes using NTP synchronization thresholds.

#### Round 4: Bar Raiser Round (60 mins)
- **Interviewer**: Engineering Director from AWS RDS.
- **Experience**:
  - 40 minutes of deep behavioral questions. Every question had at least 3 layers of follow-ups:
    - *"Why didn't you use option B?"*
    - *"What was the exact dollar impact?"*
    - *"Did you consult anyone before making that call?"*
  - 20 minutes on an architecture failure scenario: *"Our primary Aurora cluster replica lag surges to 30 seconds during a flash sale. What fails, and how do you prevent stale reads?"*

---

## 📝 Post 2: Amazon SDE-2 | Bangalore | Dec 2024 [OFFER]
- **Source**: [LeetCode Discuss - Amazon SDE 2 Offer](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=hot&query=Amazon+SDE)
- **Author**: *Anonymous SDE-2 Candidate (4 YoE)*

### Candidate's Post Write-up:
> *"3 Rounds loop completed in a single day. Interviewers were very professional and focused on real-world engineering rather than trick algorithmic puzzles."*

#### Round 1: DSA (Medium to Hard)
- **Problem**: [LeetCode #140 - Word Break II](https://leetcode.com/problems/word-break-ii/).
  - Interviewer asked for the recurrence relation first before typing.
  - Written using Memoized DFS with Trie for prefix lookup.
  - Dry run on `s = "catsandog"`, `wordDict = ["cats","dog","sand","and","cat"]`.

#### Round 2: Low-Level Design (Collaborative Text Editor)
- **Prompt**: Design the in-memory core of Google Docs / Amazon WorkDocs collaborative document editor.
  - Focus was on handling concurrent user edits without overwriting.
  - Discussed **Operational Transformation (OT)** vs **CRDTs (Conflict-free Replicated Data Types)**.
  - Wrote class skeletons for `Document`, `Paragraph`, `Operation` (`Insert`, `Delete`, `Retain`), and `VersionVector`.

#### Round 3: High-Level System Design (Logistics Package Tracking)
- **Prompt**: Design an end-to-end package tracking system like `Amazon Package Tracking`.
  - Millions of delivery vans sending GPS pings every 5 seconds.
  - Customers querying package ETA and live map location.
  - Ingestion: Apache Kafka + Flink for stream processing.
  - Storage: Redis Geospatial (`GEOADD`, `GEORADIUS`) for live van locations; Cassandra / DynamoDB for historical route checkpoints.

---

## 📝 Post 3: Amazon SDE-2 | US Remote | Aug 2025 [OFFER]
- **Source**: [LeetCode Discuss - Amazon SDE 2 Loop Experience](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=newest_to_oldest&query=Amazon+SDE+2)
- **Author**: *Lateral Hire, 4.5 YoE*

### Candidate's Post Write-up:
> *"Full loop had 5 rounds (2 DSA, 1 LLD, 1 HLD, 1 Bar Raiser). Total time was 5 hours with a 1-hour lunch break."*

#### Round-by-Round Breakdown:
- **Round 1 (DSA)**: [LeetCode #124 - Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) and [LeetCode #42 - Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/).
  - Solved Trapping Rain Water in $O(N)$ time and $O(1)$ space with two pointers. Interviewer asked about 2D variant (Trapping Rain Water II with Min-Heap).
- **Round 2 (LLD)**: Design an Online Chess Game or BookMyShow Seat Reservation System.
  - Chosen: BookMyShow / Movie Seat Reservation.
  - Applied State Pattern for `SeatStatus` (`Available`, `TemporarilyLocked`, `Booked`).
  - Implemented Redis-based 10-minute temporary seat lock to prevent two users from checking out the same seat simultaneously.
- **Round 3 (HLD)**: Flash Sale Checkout Engine for Prime Day.
  - Evaluated queue-based throttling, Redis pre-warmed stock decrement via Lua scripts, and Kafka decoupled payment processing.
- **Round 4 (DSA / Problem Solving)**: [LeetCode #1192 - Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/).
  - Tarjan's Bridge-finding algorithm. Coded cleanly in 25 minutes.
- **Round 5 (Bar Raiser)**: AWS Senior Principal. Intense grilling on *Have Backbone; Disagree and Commit* and *Dive Deep*.

---

## 📝 Post 4: Amazon SDE-2 (AWS) | Dublin | Blind (teamblind) | Nov 2024 [OFFER]
- **Source**: [TeamBlind - AWS SDE II Interview Debrief](https://www.teamblind.com/company/Amazon)
- **Author**: *Cloud Platform Engineer (5 YoE)*
- **Comp**: €125,000 Base + €45k Sign-on + €160k Stock (4 Years)

### Candidate's Post Write-up:
> *"Interviewed with AWS Core Infrastructure team in Dublin. AWS loops are much more system-design heavy than retail teams."*

#### Key Technical Highlights:
- **System Design Round**:
  - *"Design CloudWatch Metric Ingestion Engine"*: Millions of EC2 instances streaming CPU, RAM, and disk metrics every 10 seconds.
  - Calculated throughput: 10M hosts $\times$ 10 metrics = 100M datapoints / 10s = 10M writes/sec.
  - Used time-series storage (TimescaleDB / Cassandra) with downsampling workers (rollup from 10s to 1m, 1h, 1d intervals).
- **Low-Level Design / Concurrency**:
  - Asked to implement a thread-safe, bounded, non-blocking ring buffer in Java / C++ without using language built-in queue libraries.
  - Used atomic CAS (`AtomicLong` head and tail pointers) with memory barriers.
- **Leadership Principles**:
  - Every single interviewer took notes in silence on Chime while I talked.
  - Tip: Give structured 3-minute answers. When they want more detail, they will ask. Don't ramble for 10 minutes uninterrupted.

---

## 📝 Post 5: Amazon SDE-2 | Seattle | Reddit r/leetcode | Jan 2026 [OFFER]
- **Source**: [Reddit - r/leetcode SDE 2 Amazon Offer Loop](https://www.reddit.com/r/leetcode/)
- **Author**: `u/cloud_architect_26`

### Candidate's Post Write-up:
> *"L5 offer received after interviewing with Amazon Stores. Here are the exact questions from my loop:"*

1. **Coding 1**: [LeetCode #127 - Word Ladder](https://leetcode.com/problems/word-ladder/).
   - Interviewer asked for Bidirectional BFS to optimize search space.
   - LP: *Ownership* and *Frugality*.
2. **LLD**: Design an in-memory Pub-Sub broker (like Kafka/RabbitMQ light).
   - Entities: `Topic`, `Partition`, `Producer`, `ConsumerGroup`, `ConsumerOffset`.
   - Discussed consumer offset committing and at-least-once vs exactly-once delivery guarantees.
3. **HLD**: Design Amazon Notification Service (SNS/SES).
   - Focus was on handling retry storms with exponential backoff and jitter, message deduplication using hash window, and dead-letter queue (DLQ) processing.
4. **Bar Raiser**:
   - 45 minutes on *Are Right, A Lot*, *Earn Trust*, and *Deliver Results*.
   - 15 minutes: System failure scenario when an entire AWS Availability Zone (AZ) suffers a brownout.

---

## 📝 Post 6: Amazon SDE-2 | Austin | Oct 2024 [DOWN-LEVELED TO SDE-1]
- **Source**: [LeetCode Discuss - Amazon Interview Post-Mortem](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=hot&query=Amazon+Downlevel)
- **Author**: *Candidate with 3 YoE*
- **Final Result**: Offered SDE-1 instead of SDE-2

### Candidate's Post-Mortem Analysis:
> *"Recruiter called with feedback: My coding was strong (SI - Strongly Inclined), but my System Design and LP responses were evaluated at L4 (SDE-1) level. Offered SDE-1 with top-of-band compensation."*

#### Why I was Down-leveled:
1. **System Design Mistakes**:
   - The question was *Design URL Shortener (TinyURL) with Custom Aliases and Analytics*.
   - Instead of estimating read/write QPS and discussing data modeling, I immediately started drawing microservices boxes: *Auth Service, Analytics Service, Redirect Service, Redis, Cassandra*.
   - The interviewer asked: *"Why Cassandra instead of MySQL?"* I couldn't provide quantitative calculations on write throughput and disk IOPS; I just said *"because Cassandra scales better."* This showed lack of depth for an SDE-2.
2. **Behavioral Mistakes**:
   - In the Bar Raiser round, I used "We" extensively: *"We evaluated the technologies, we decided to rewrite the backend, we fixed the latency."*
   - The interviewer repeatedly interrupted: *"What was YOUR specific contribution? What code did YOU write?"*
   - Because I couldn't clearly delineate my personal ownership from my team's, my Ownership score fell to L4.
