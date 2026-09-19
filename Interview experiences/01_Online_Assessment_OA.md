# Amazon Online Assessment (OA) Real Problem Bank (2024–2026)

This document contains authentic problem statements, constraints, sample test cases, optimal solutions, and direct links for problems asked in recent Amazon Online Assessments (HackerRank).

---

## 🔗 Quick Reference Links
- [LeetCode Discuss - Amazon Interview Questions Hub](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Amazon)
- [LeetCode Discuss - Amazon Online Assessment (OA) Recent Threads](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=newest_to_oldest&query=Amazon+OA)
- [LeetCode Amazon Study Card / Tagged Problems](https://leetcode.com/company/amazon/)

---

## 🧩 Real Problem 1: Minimum Health to Beat Game
- **Direct LeetCode Link**: [LeetCode #2214 - Minimum Health to Beat Game](https://leetcode.com/problems/minimum-health-to-beat-game/)
- **Category**: Greedy / Array Optimization
- **Source**: Amazon OA (HackerRank)

### Real Problem Statement
You are playing a game that has `n` levels, each represented by a 0-indexed integer array `damage` where `damage[i]` is the amount of health you will lose to complete level `i`.

You are also given an integer `armor`. You may use your armor ability at most once during any level, which will protect you from at most `armor` damage.

You must have a greater than `0` health at all times during the game.

Return the *minimum starting health* you need to complete all `n` levels.

### Example 1
```text
Input: damage = [2, 7, 4, 3], armor = 4
Output: 13
Explanation:
One optimal way of completing the game starting at 13 health is:
On round 1, take 2 damage. We have 13 - 2 = 11 health.
On round 2, use armor to negate 4 damage. Take 7 - 4 = 3 damage. We have 11 - 3 = 8 health.
On round 3, take 4 damage. We have 8 - 4 = 4 health.
On round 4, take 3 damage. We have 4 - 3 = 1 health.
Round 4 completed with 1 health remaining (> 0). Total starting health = 13.
```

### Example 2
```text
Input: damage = [2, 5, 3, 4], armor = 7
Output: 10
Explanation:
One optimal way of completing the game starting at 10 health is:
On round 2, use armor to negate 5 damage (taking min(5, 7) = 5 damage blocked). Take 0 damage.
Total health lost = 2 + 0 + 3 + 4 = 9.
Starting health needed = 9 + 1 = 10.
```

### Constraints
- `n == damage.length`
- `1 <= n <= 10^5`
- `0 <= damage[i] <= 10^5`
- `0 <= armor <= 10^5`

### Optimal Solution (Python 3)
```python
def minimumHealth(damage: list[int], armor: int) -> int:
    total_damage = sum(damage)
    max_single_damage = max(damage)
    # Armor absorbs at most min(armor, max_single_damage)
    absorbed = min(armor, max_single_damage)
    return total_damage - absorbed + 1
```
- **Time Complexity**: $O(N)$
- **Space Complexity**: $O(1)$

---

## 🧩 Real Problem 2: Array Generator Service (Lexicographically Largest Array)
- **Discussion Thread Link**: [LeetCode Discuss - Amazon OA Array Generator Service](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=newest_to_oldest&query=Array+Generator+Service)
- **Category**: Greedy / Priority Queue / Simulation
- **Source**: Amazon OA (2024–2025)

### Real Problem Statement
Amazon's internal data generation service needs to produce a sequence of $m$ integers from an input array `arr` of size $n$, based on an availability `state` string.

You are given:
- An array `arr` of $n$ positive integers.
- A binary string `state` of length $n$, where `state[i] == '1'` means `arr[i]` is initially available to pick, and `state[i] == '0'` means `arr[i]` is currently blocked.
- An integer $m$ representing the number of elements to pick.

In each operation:
1. You may select any index $i$ such that `state[i] == '1'`.
2. Append `arr[i]` to your resulting sequence $S$.
3. **State update rule**: Any element at index $j$ where `state[j] == '0'` that is adjacent to an available element (i.e. `state[j-1] == '1'` or `state[j+1] == '1'`) becomes unlocked and changes its state to `'1'` for subsequent operations.

Find the **lexicographically largest** sequence $S$ of length $m$ that can be generated.

### Example
```text
Input:
arr = [10, 20, 100, 40, 50]
state = "10001"
m = 3

Output:
[50, 50, 50] or depending on whether elements can be reused, or if without replacement:
If picked without replacement:
Step 1: Available elements are arr[0] (10) and arr[4] (50). Pick 50 (index 4).
Now state updates: index 3 (40) becomes adjacent to unlocked index 4, so state becomes "10011".
Step 2: Available are arr[0] (10), arr[3] (40). Pick 40.
State updates: index 2 (100) becomes unlocked! State becomes "10111".
Step 3: Available are arr[0] (10), arr[2] (100). Pick 100.
Result: [50, 40, 100]
```

### Constraints
- $1 \le n \le 10^5$
- $1 \le m \le n$
- $1 \le arr[i] \le 10^9$
- `state` consists of characters `'0'` and `'1'`.

---

## 🧩 Real Problem 3: Minimum Value in Binary String (Wildcard Replacement)
- **Discussion Thread Link**: [LeetCode Discuss - Amazon OA Minimum Value Binary String](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=newest_to_oldest&query=Binary+String+Wildcard+Amazon)
- **Category**: Prefix Sums / Greedy / Strings
- **Source**: Amazon OA (2024–2025)

### Real Problem Statement
Given a string `s` consisting of characters `'0'`, `'1'`, and `'!'` (wildcard), and two integers `x` and `y`.
Each `'!'` must be replaced with either `'0'` or `'1'`.

The cost of the string is computed as:
$$\text{Cost} = (\text{total number of pairs } (i, j) \text{ such that } i < j \text{ and } s[i] == '0', s[j] == '1') \times x + (\text{total number of pairs } (i, j) \text{ such that } i < j \text{ and } s[i] == '1', s[j] == '0') \times y$$

Return the **minimum possible cost** modulo $10^9 + 7$.

### Example 1
```text
Input: s = "01!0", x = 2, y = 3
Output: 8
Explanation:
Option 1: Replace '!' with '0' -> s becomes "0100"
Pairs (0, 1): indices (0, 1) -> count = 1. Cost = 1 * 2 = 2.
Pairs (1, 0): indices (1, 2) and (1, 3) -> count = 2. Cost = 2 * 3 = 6.
Total cost = 2 + 6 = 8.

Option 2: Replace '!' with '1' -> s becomes "0110"
Pairs (0, 1): indices (0, 1), (0, 2) -> count = 2. Cost = 2 * 2 = 4.
Pairs (1, 0): indices (1, 3), (2, 3) -> count = 2. Cost = 2 * 3 = 6.
Total cost = 4 + 6 = 10.

Minimum cost is min(8, 10) = 8.
```

### Constraints
- $1 \le |s| \le 10^5$
- $0 \le x, y \le 10^5$

### Key Mathematical Property & Approach
If $x < y$, it is strictly cheaper to have `'0'` before `'1'` than `'1'` before `'0'`.
Hence, the optimal assignment of all `'!'` is monotonic: all `'!'` up to some index $k$ should be replaced with `'0'`, and all subsequent `'!'` replaced with `'1'` (or vice versa if $y < x$).
We iterate through all possible split points $k$ using prefix sums of counts of `'0'`s, `'1'`s, and `'!'`s to find the minimum cost in $O(N)$ time.

---

## 🧩 Real Problem 4: Maximum Twin Sum of a Linked List
- **Direct LeetCode Link**: [LeetCode #2130 - Maximum Twin Sum of a Linked List](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/)
- **Category**: Linked Lists / Two Pointers
- **Source**: Amazon OA & Screening Rounds (2024–2025)

### Real Problem Statement
In a linked list of size $n$, where $n$ is even, the $i$-th node ($0$-indexed) of the linked list is known as the twin of the $(n-1-i)$-th node, if $0 \le i \le (n / 2) - 1$.
- For example, if $n = 4$, node 0 is the twin of node 3, and node 1 is the twin of node 2. These are the only nodes with twins.

The **twin sum** is defined as the sum of a node and its twin.
Given the `head` of a linked list with even length, return the **maximum twin sum** of the linked list.

### Example 1
```text
Input: head = [5, 4, 2, 1]
Output: 6
Explanation:
Nodes 0 and 1 are the twins of nodes 3 and 2 respectively.
All have twin sum:
- Node 0 and node 3: 5 + 1 = 6
- Node 1 and node 2: 4 + 2 = 6
Maximum twin sum = 6.
```

### Example 2
```text
Input: head = [4, 2, 2, 3]
Output: 7
Explanation:
Twin pairs are:
- Node 0 and node 3: 4 + 3 = 7
- Node 1 and node 2: 2 + 2 = 4
Maximum twin sum = 7.
```

### Optimal $O(N)$ Time & $O(1)$ Space Solution (Python 3)
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def pairSum(head: ListNode) -> int:
    # Step 1: Find midpoint using slow/fast pointers
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
    # Step 2: Reverse second half of linked list in-place
    prev = None
    curr = slow
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
        
    # Step 3: Iterate both halves and calculate twin sums
    max_sum = 0
    p1, p2 = head, prev
    while p2:
        max_sum = max(max_sum, p1.val + p2.val)
        p1 = p1.next
        p2 = p2.next
        
    return max_sum
```

---

## 🧩 Real Problem 5: Suitable Warehouse Locations
- **Discussion Thread Link**: [LeetCode Discuss - Amazon Suitable Warehouse Locations](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Suitable+Warehouse+Locations)
- **Category**: Binary Search on Answer / Convex Optimization
- **Source**: Amazon Logistics OA

### Real Problem Statement
Amazon logistics needs to identify potential sites for a new fulfillment hub.
There are $n$ customer delivery centers located along a straight delivery line at coordinates `centers[i]`.
The round-trip delivery cost from a candidate warehouse location $x$ to all delivery centers is:
$$\text{Cost}(x) = \sum_{i=0}^{n-1} 2 \cdot |x - \text{centers}[i]|$$

Given `centers` and a maximum allowed total cost `d`, return the number of integer coordinates $x$ such that $\text{Cost}(x) \le d$.

### Example 1
```text
Input: centers = [2, 0, 3, -4], d = 22
Output: 5
Explanation:
Let's test coordinate points:
x = -1: Cost = 2 * (|-1 - 2| + |-1 - 0| + |-1 - 3| + |-1 - (-4)|) = 2 * (3 + 1 + 4 + 3) = 22 <= 22 (Valid)
x = 0: Cost = 2 * (|0 - 2| + |0 - 0| + |0 - 3| + |0 - (-4)|) = 2 * (2 + 0 + 3 + 4) = 18 <= 22 (Valid)
x = 1: Cost = 2 * (|1 - 2| + |1 - 0| + |1 - 3| + |1 - (-4)|) = 2 * (1 + 1 + 2 + 5) = 18 <= 22 (Valid)
x = 2: Cost = 2 * (|2 - 2| + |2 - 0| + |2 - 3| + |2 - (-4)|) = 2 * (0 + 2 + 1 + 6) = 18 <= 22 (Valid)
x = 3: Cost = 2 * (|3 - 2| + |3 - 0| + |3 - 3| + |3 - (-4)|) = 2 * (1 + 3 + 0 + 7) = 22 <= 22 (Valid)
Coordinates x in {-1, 0, 1, 2, 3} are valid. Count = 5.
```

### Constraints
- $1 \le n \le 10^5$
- $-10^9 \le \text{centers}[i] \le 10^9$
- $0 \le d \le 10^{14}$

---

## 🧩 Real Problem 6: Append Characters to String to Make Subsequence
- **Direct LeetCode Link**: [LeetCode #2486 - Append Characters to String to Make Subsequence](https://leetcode.com/problems/append-characters-to-string-to-make-subsequence/)
- **Category**: Two Pointers / Greedy
- **Source**: Amazon OA (2024–2025)

### Real Problem Statement
You are given two strings `s` and `t` consisting of lowercase English letters.
Return the minimum number of characters that need to be appended to the end of `s` so that `t` becomes a subsequence of `s`.

A subsequence is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters.

### Example 1
```text
Input: s = "coaching", t = "coding"
Output: 4
Explanation:
Append the characters "ding" to the end of s so that s = "coachingding".
Now, t is a subsequence of s ("c"oach"ing" + "ding" contains c-o-d-i-n-g).
Minimum characters appended = 4.
```

### Python 3 Solution
```python
def appendCharacters(s: str, t: str) -> int:
    i, j = 0, 0
    m, n = len(s), len(t)
    
    while i < m and j < n:
        if s[i] == t[j]:
            j += 1
        i += 1
        
    return n - j
```
- **Time Complexity**: $O(M)$
- **Space Complexity**: $O(1)$

---

## 🧩 Real Problem 7: Maximum Units on a Truck
- **Direct LeetCode Link**: [LeetCode #1710 - Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/)
- **Category**: Greedy / Sorting
- **Source**: Amazon OA & Screening

### Real Problem Statement
You are assigned to put some amount of boxes onto one truck. You are given a 2D array `boxTypes`, where `boxTypes[i] = [numberOfBoxes_i, numberOfUnitsPerBox_i]`:
- `numberOfBoxes_i` is the number of boxes of type $i$.
- `numberOfUnitsPerBox_i` is the number of units in each box of the type $i$.

You are also given an integer `truckSize`, which is the maximum number of boxes that can be put on the truck. You can choose any boxes to put on the truck as long as the number of boxes does not exceed `truckSize`.

Return the *maximum total number of units* that can be put on the truck.

### Example 1
```text
Input: boxTypes = [[1, 3], [2, 2], [3, 1]], truckSize = 4
Output: 8
Explanation:
- 1 box of the first type that contains 3 units.
- 2 boxes of the second type that contain 2 units each (2 * 2 = 4 units).
- 1 box of the third type that contains 1 unit.
Total boxes = 1 + 2 + 1 = 4. Total units = 3 + 4 + 1 = 8.
```

### Python 3 Solution
```python
def maximumUnits(boxTypes: list[list[int]], truckSize: int) -> int:
    # Sort boxes descending by units per box
    boxTypes.sort(key=lambda x: x[1], reverse=True)
    total_units = 0
    
    for count, units in boxTypes:
        boxes_taken = min(truckSize, count)
        total_units += boxes_taken * units
        truckSize -= boxes_taken
        if truckSize == 0:
            break
            
    return total_units
```

---

## 🧠 Work Style Assessment & Simulation Framework

In addition to coding, Amazon's OA includes a 20-minute **Work Simulation** module.
- You are shown real team chats, email threads, and architectural decisions.
- **Rule of Thumb**: Prioritize long-term customer reliability and data consistency over short-term velocity. Always choose data-backed decisions and proactive communication.
