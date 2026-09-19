# Real Candidate Forum Posts & Interview Transcripts: Amazon SDE-1 (L4)

A curated collection of authentic, round-by-round interview experiences as posted by candidates on **LeetCode Discuss**, **Reddit (r/leetcode, r/cscareerquestions)**, **GeeksforGeeks**, and **1Point3Acres** (2024–2026).

---

## 📑 Index of Real Candidate Experiences

| Post # | Platform | Date | Role / Level | Location | Outcome | Topics Asked |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Post 1** | LeetCode Discuss | Feb 2025 | SDE-1 | Seattle, WA | **Offer** | Keys and Rooms, Grid Max Path Sum, Bar Raiser |
| **Post 2** | LeetCode Discuss | Dec 2024 | SDE-1 | Bangalore, IN | **Offer** | Decode Ways, Even-Odd Tree, Binary Search |
| **Post 3** | Reddit (r/leetcode) | Jan 2026 | SDE-1 (New Grad) | USA (Remote) | **Offer** | Course Schedule II, Two Sum variant, Monotonic Stack |
| **Post 4** | 1Point3Acres | Fall 2024 | SDE-1 | Bay Area, CA | **Offer** | Rotten Oranges 3D, K Closest Points, GenAI failure LP |
| **Post 5** | GeeksforGeeks | Oct 2025 | SDE-1 (Campus) | Hyderabad, IN | **Offer** | Count Complete Tree Nodes, LRU Cache, Subarray Sum |
| **Post 6** | Reddit (r/leetcode) | Feb 2025 | SDE-1 | Austin, TX | **Waitlisted / Down-leveled** | Rotting Oranges, Sliding Window, LP Failure |

---

## 📝 Post 1: Amazon SDE-1 | Seattle | Feb 2025 [OFFER]
- **Source**: [LeetCode Discuss - Interview Experience Forum](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=newest_to_oldest&query=Amazon+SDE+1)
- **Author**: *Anonymous Candidate* (Master's in CS, 0 YoE full-time)
- **Status**: Offer Accepted (Base: $138k, Sign-on: $35k/year, RSUs: $110k over 4 yrs)

### Candidate's Post Write-up:
> *"Had my 3-round virtual onsite for SDE-1 after passing the HackerRank OA (passed 15/15 test cases on both questions 3 weeks ago). Here is the full breakdown of my loop on Amazon Chime."*

#### Round 1: Technical Coding (60 mins)
- **Interviewer**: SDE-2 from AWS S3.
- **LP Questions (20 mins)**:
  - *"Tell me about a time you had to learn a technology from scratch to finish a project."* (I talked about learning GraphQL and Apollo Client in 4 days during an internship).
  - Follow-up: *"What was the hardest bug you encountered with it?"*
- **Coding Problem (35 mins)**:
  - **Problem**: [LeetCode #841 - Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/).
  - **Interviewer Twist**: The interviewer added a modification: *"Some rooms require 2 distinct keys to open, and keys can be single-use (consumed upon entering)."*
  - **Candidate's Approach**: *"I used a BFS with an available key multiset and a waiting queue of locked rooms. Coded it in Python, walked through test cases. Interviewer seemed very happy with the clean variable naming."*

#### Round 2: Technical Coding & Algorithms (60 mins)
- **Interviewer**: SDE-2 from Amazon Retail.
- **LP Questions (20 mins)**:
  - *"Describe a time when you had to make a tough decision without consulting your manager."* (Bias for Action).
  - *"Tell me about a time you noticed an error in someone else's work. How did you handle it?"* (Earn Trust / Insist on Highest Standards).
- **Coding Problem (35 mins)**:
  - **Problem**: [LeetCode #64 - Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) variant, followed by [LeetCode #124 - Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/).
  - **Candidate's Approach**: *"For the tree problem, I explained why we need to return `node.val + max(left, right)` to parent but update `max_sum` with `node.val + left + right`. Handled all-negative tree nodes without issues."*

#### Round 3: Bar Raiser (60 mins)
- **Interviewer**: Software Development Manager (SDM) from Kindle Devices.
- **Behavioral (45 mins)**:
  - Non-stop behavioral questions with intense follow-ups.
  - *"Tell me about a time you failed to deliver a project on time."*
  - Follow-up: *"Why didn't you escalate earlier? What was the exact dollar/customer impact? If you could restart the project, what would you change on Day 1?"*
  - *"Tell me about a time you had a disagreement with a team member."*
- **Quick Technical (15 mins)**:
  - Architectural discussion on how to design an in-memory queue that guarantees ordering with retries.

---

## 📝 Post 2: Amazon SDE-1 | Bangalore | Dec 2024 [OFFER]
- **Source**: [LeetCode Discuss - Interview Experience](https://leetcode.com/discuss/interview-experience?currentPage=1&orderBy=hot&query=Amazon+SDE)
- **Author**: *Campus Recruit, Tier-1 College*

### Candidate's Post Write-up:
> *"Got an off-campus offer from Amazon for SDE-1 Bangalore. Total 3 technical rounds on Chime."*

#### Round 1: DSA (Trees & Strings)
- **LP (15 mins)**: *Customer Obsession* & *Ownership*.
- **Question 1**: [LeetCode #91 - Decode Ways](https://leetcode.com/problems/decode-ways/).
  - Standard DP. Interviewer asked for $O(1)$ space optimization after I wrote the $O(N)$ array.
- **Question 2**: [LeetCode #1609 - Even-Odd Tree](https://leetcode.com/problems/even-odd-tree/).
  - Level-order traversal checking strictly increasing/decreasing conditions.

#### Round 2: Data Structures & Problem Solving
- **LP (15 mins)**: *Learn & Be Curious* & *Deliver Results*.
- **Question**: Given a stream of integers, find the top $K$ most frequent elements dynamically ([LeetCode #347 / #692](https://leetcode.com/problems/top-k-frequent-elements/)).
  - Interviewer pushed on concurrency: *"What if multiple threads call `record(element)` simultaneously?"*
  - I explained using `ConcurrentHashMap` with read-write locks (`ReentrantReadWriteLock`) and a synchronized min-heap.

#### Round 3: Bar Raiser Round
- Deep probe into my final year project (Distributed File Sharing).
- Interviewer drew a network topology on LiveCode and asked what happens when a node drops offline mid-chunk download.
- 4 behavioral questions centered on *Frugality* and *Bias for Action*.

---

## 📝 Post 3: Amazon SDE-1 | Reddit r/leetcode | Jan 2026 [OFFER]
- **Source**: [Reddit - r/leetcode Amazon SDE-1 4-Round Loop](https://www.reddit.com/r/leetcode/)
- **Author**: `u/leetcode_grinder_2026`

### Candidate's Post Write-up:
> *"Just signed my Amazon offer! LeetCode count was ~320 (100 Easy, 180 Medium, 40 Hard). Here is exactly what I was asked:"*

#### The Loop Breakdown:
1. **Round 1 (DSA)**:
   - LP: *Bias for Action* & *Dive Deep*.
   - Problem: [LeetCode #210 - Course Schedule II](https://leetcode.com/problems/course-schedule-ii/).
   - Interviewer asked what happens if there are multiple valid topological orders and asked me to return the lexicographically smallest one. I swapped the standard queue for a Min-Heap (Priority Queue).
2. **Round 2 (DSA + Object Model)**:
   - LP: *Have Backbone; Disagree and Commit*.
   - Problem: Design a simplified Unix file permission evaluator given user groups and file access bitmasks.
   - Asked to structure clean classes: `User`, `Group`, `File`, `Permission`.
3. **Round 3 (DSA)**:
   - Problem: [LeetCode #739 - Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) followed by [LeetCode #84 - Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/).
   - Used Monotonic Stack for both.
4. **Round 4 (Bar Raiser)**:
   - Only 1 quick coding question: [LeetCode #1 - Two Sum](https://leetcode.com/problems/two-sum/) variation on 2D matrix.
   - 40 minutes of deep LP questions where the interviewer took verbatim notes of every sentence I spoke.

---

## 📝 Post 4: Amazon SDE-1 | 1Point3Acres | Fall 2024 [OFFER]
- **Source**: [1Point3Acres - 一亩三分地 Amazon SDE Full-Time](https://www.1point3acres.com)
- **Author**: *Overseas Student, 2024 Grad*

### Candidate's Post Write-up:
> *"亚麻VO刚刚面完，一周后收到Offer通知。分享一下具体题目给地里的伙伴攒人品。"*

#### Round 1:
- **BQ (Behavioral)**: 问了一个非常新的问题：*"Share an example where you used Generative AI or LLMs in your project and it failed or gave misleading results. How did you diagnose it?"*
- **Coding**: [LeetCode #994 - Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) 3D版本。
  - 矩阵变成 $X \times Y \times Z$，6个扩散方向。写完后问了时间复杂度和空间复杂度。

#### Round 2:
- **BQ**: *Customer Obsession* & *Ownership*.
- **Coding**: [LeetCode #973 - K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/).
  - 先用 Max-Heap 写出了 $O(N \log K)$。
  - 面试官问：*"Can you do it in $O(N)$ average time?"* -> 现场推导并手写了 QuickSelect 算法。

#### Round 3 (Bar Raiser):
- 全程追问实习项目中的系统指标：QPS是多少？DB是什么？索引怎么建的？为什么不用Redis？
- 问了一个 *Are Right, A Lot* 的经典问题：*"Tell me about a time you made a decision based on incomplete data."*

---

## 📝 Post 5: Amazon SDE-1 | GeeksforGeeks | Oct 2025 [OFFER]
- **Source**: [GeeksforGeeks Amazon Interview Corner](https://www.geeksforgeeks.org/)
- **Author**: *Nikhil S., On-Campus SDE-1*

### Candidate's Post Write-up:
> *"Amazon visited our campus for SDE-1 roles in October 2025. 1 Online Round + 3 Technical Rounds."*

#### Online Assessment:
- 2 Coding Questions:
  - 1. Longest Palindromic Substring ([LeetCode #5](https://leetcode.com/problems/longest-palindromic-substring/))
  - 2. Warehouse package weight grouping using greedy priority queue.

#### Technical Round 1:
- Asked to find the number of nodes in a complete binary tree in under $O(N)$ ([LeetCode #222](https://leetcode.com/problems/count-complete-tree-nodes/)).
- Explained binary search on leaf nodes. Coded it and passed dry-run on skew tree edge case.

#### Technical Round 2:
- Implement [LRU Cache (#146)](https://leetcode.com/problems/lru-cache/) from scratch using Doubly Linked List and Hash Map.
- Interviewer checked whether `head` and `tail` dummy nodes were used to eliminate null pointer checks.

#### Technical Round 3 (Managerial & Bar Raiser):
- Discussed Amazon Leadership Principles: *Frugality*, *Dive Deep*, *Customer Obsession*.
- Asked about CS fundamentals: Virtual Memory, Inode structures in Linux, ACID properties, and Database Indexing (B+ Trees vs Hash Index).

---

## 📝 Post 6: Amazon SDE-1 | Reddit r/leetcode | Feb 2025 [WAITLIST / REJECT]
- **Source**: [Reddit - r/leetcode Amazon Interview Rejection Debrief](https://www.reddit.com/r/leetcode/)
- **Author**: `u/dev_seeker_99`

### Candidate's Post Write-up (Post-Mortem):
> *"Rejected after Amazon SDE-1 final loop. I want to share my mistakes so others don't repeat them."*

#### What Went Wrong:
1. **Coding Round 1**: Got [LeetCode #3 - Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/). Solved it in 20 minutes with Sliding Window. But when the interviewer asked for time complexity, I said $O(N^2)$ because of the internal `set.contains()` check, when it's actually $O(N)$ with a two-pointer sliding window. Showed lack of confidence.
2. **Coding Round 2**: Got [LeetCode #200 - Number of Islands](https://leetcode.com/problems/number-of-islands/). Coded BFS, but forgot boundary checks for `c - 1 < 0`, causing an `IndexOutOfBounds` error during dry run.
3. **The Fatal Mistake (Bar Raiser)**:
   - When asked: *"Tell me about a time you had a conflict with a teammate"*, I spent 4 minutes explaining why my teammate was lazy and didn't test their code.
   - The interviewer pushed: *"How did you resolve it?"* and I answered: *"I just redid their work myself because it was faster."*
   - **Major Red Flag**: This violated **Earn Trust**, **Have Backbone**, and team collaboration principles.
