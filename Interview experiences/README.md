# Amazon SDE Interview Preparation Guide & Question Bank

Comprehensive, battle-tested interview preparation repository compiled from real candidate experiences across LeetCode Discuss, Blind, GeeksforGeeks, and hiring debriefs (2024–2026).

---

## 📑 Repository Structure

| File | Focus Area | Target Audience | Key Contents |
| :--- | :--- | :--- | :--- |
| **[Real_Candidate_Forum_Posts_SDE1.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/Real_Candidate_Forum_Posts_SDE1.md)** | Real SDE-1 Loop Transcripts | SDE-1 / New Grad | Authentic candidate posts from LeetCode Discuss, Reddit, 1Point3Acres, and GFG (2024–2026) |
| **[Real_Candidate_Forum_Posts_SDE2.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/Real_Candidate_Forum_Posts_SDE2.md)** | Real SDE-2 Loop Transcripts | SDE-2 / Lateral | Authentic candidate posts from LeetCode Discuss, Blind, Reddit, and 1Point3Acres (2024–2026) |
| **[01_Online_Assessment_OA.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/01_Online_Assessment_OA.md)** | Online Assessment (OA2) | SDE 1, SDE 2, Interns | Recent 2024–2026 HackerRank problems, algorithm breakdowns, Work Style Assessment guide |
| **[02_Coding_DSA_Question_Bank.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/02_Coding_DSA_Question_Bank.md)** | Data Structures & Algorithms | SDE 1 & SDE 2 | High-frequency LeetCode questions, Amazon twists, optimal complexities, clean code implementations |
| **[03_Low_Level_Design_LLD_OOD.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/03_Low_Level_Design_LLD_OOD.md)** | Object-Oriented & Low-Level Design | SDE 1 & SDE 2 | Locker System, Parking Lot, Unix Find, LRU/LFU, Rate Limiter, Mermaid UML diagrams, SOLID principles |
| **[04_System_Design_HLD.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/04_System_Design_HLD.md)** | High-Level Distributed Systems | SDE 2 & Senior SDE | Order Processing, Flash Sale Inventory, Notification Service, DynamoDB/KV Store, scaling patterns |
| **[05_Leadership_Principles_and_Behavioral.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/05_Leadership_Principles_and_Behavioral.md)** | Behavioral & Bar Raiser | All Levels | All 16 Leadership Principles, authentic question bank, Bar Raiser probing questions, STAR answer templates |
| **[06_Real_Interview_Loop_Experiences.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/06_Real_Interview_Loop_Experiences.md)** | Candidate Debriefs & Loop Walkthroughs | All Levels | Detailed round-by-round experiences (2024–2026), offer/rejection insights, Amazon Chime tips |
| **[07_Behavioral_Artisan_TechLead_Question_Bank.md](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/Interview%20experiences/07_Behavioral_Artisan_TechLead_Question_Bank.md)** | Artisan Applied AI Tech Lead Behavioral | Tech Lead / Senior AI | Tailored questions for Artisan JD, agent failure recovery, team discourse, alignment, suggestive narrative hooks |

---

## 🏛️ The Amazon Hiring Process

```mermaid
flowchart LR
    A[Application / Recruiter Reachout] --> B[Online Assessment - OA]
    B --> C{Phone Screen?}
    C -->|If Required| D[Technical Phone Screen 45-60m]
    C -->|Direct| E[Onsite Loop 4-5 Rounds]
    D --> E
    E --> F[Hiring Committee Debrief]
    F --> G{Decision}
    G -->|Inclined| H[Offer & Team Placement]
    G -->|Not Inclined| I[Cool-off Period 6-12 mos]
```

### 1. Online Assessment (OA)
- **Duration**: 70 to 90 minutes.
- **Components**:
  - **Part 1: Coding (HackerRank)**: 2 algorithmic problems (typically LeetCode Medium to Medium-Hard).
  - **Part 2: Work Simulation / Work Style Assessment**: 15–20 minutes of situational judgment questions testing Amazon Leadership Principles in day-to-day engineering trade-offs.

### 2. Technical Phone Screen (Optional / Level-Dependent)
- 45–60 minutes on Amazon Chime + Live Code Editor.
- Structure:
  - 15–20 mins: Behavioral questions (2 Leadership Principles).
  - 25–30 mins: 1 Coding problem (Trees, Graphs, Sliding Window, or Priority Queue).
  - 5 mins: Q&A.

### 3. The Onsite "Loop" (4 to 5 Rounds)
- **SDE-1 (L4)**:
  - 3 Coding / DSA rounds (Trees, Graphs, DP, Heaps, Arrays).
  - 1 Low-Level Design (LLD / OOD) or Problem Solving round.
  - 1 Bar Raiser round (Heavy behavioral / deep probing).
  - *Every single round contains 15–25 minutes of Leadership Principle questions!*
- **SDE-2 (L5)**:
  - 1–2 Coding / DSA rounds.
  - 1 Low-Level Design (LLD) / Concurrency & Object-Oriented Design round.
  - 1 High-Level System Design (HLD) round.
  - 1 Bar Raiser round (cross-functional senior interviewer assessing culture & standards).

---

## ⚖️ Leveling Expectations: SDE 1 (L4) vs SDE 2 (L5)

| Dimension | SDE 1 (L4) | SDE 2 (L5) |
| :--- | :--- | :--- |
| **Scope of Work** | Task & feature level, clear requirements, well-defined components. | Component and service level, ambiguous problems, end-to-end architecture. |
| **Technical Bar** | Strong algorithmic fundamentals, clean code, handling edge cases, basic OOP. | System scalability, concurrency, distributed primitives, operational excellence, high modularity. |
| **Design Expectation** | Low-Level Design (LLD), class relationships, SOLID principles, simple data schemas. | High-Level Design (HLD), microservices, caching, data consistency, fault tolerance, trade-offs. |
| **Leadership Principles** | Focus on *Ownership*, *Deliver Results*, *Learn and Be Curious*, *Customer Obsession*. | Focus on *Dive Deep*, *Think Big*, *Have Backbone; Disagree and Commit*, *Bias for Action*, *Invent and Simplify*. |
| **Autonomy** | Works with mentorship, seeks guidance on roadblocks. | Independent, mentors junior engineers, drives technical decisions across teams. |

---

## 🎯 Scoring & The Bar Raiser Mechanism

1. **The Bar Raiser**:
   - An independent interviewer outside the hiring team's chain of command.
   - Evaluates whether the candidate is better than **50% of current Amazonians at that level** across both technical capabilities and Leadership Principles.
   - Has veto power over hiring decisions.
2. **Debrief Votes**:
   - `Strongly Inclined` (SI)
   - `Inclined` (I)
   - `Not Inclined` (NI)
   - `Strongly Not Inclined` (SNI)
3. **Crucial Rule**: Technical perfection cannot compensate for failing the Leadership Principles. Amazon rejects technically flawless candidates who fail behavioral rounds.

---

## 🚀 Recommended Preparation Timeline

```mermaid
gantt
    title 8-Week Amazon SDE Preparation Plan
    dateFormat  YYYY-MM-DD
    section Coding & DSA
    Master High-Frequency Amazon Patterns (Graphs, Trees, Heaps) :2026-01-01, 21d
    Timed HackerRank / OA Mock Practice                         :2026-01-22, 14d
    Advanced DSA & Edge Cases (DP, Hard Graphs)                :2026-02-05, 14d
    section System Design
    OOP & Low-Level Design (SOLID, Concurrency, Patterns)       :2026-01-15, 21d
    Distributed System Design (HLD for SDE 2)                  :2026-02-01, 21d
    section Leadership Principles
    Draft 10-12 STAR Stories Mapped to 16 LPs                  :2026-01-08, 14d
    Mock LP Interviews & Bar Raiser Probing Preparation         :2026-01-25, 21d
    Final Polish & Story Rehearsal                             :2026-02-15, 14d
```

---

*Navigate to the specific topic guides above to begin your preparation.*
