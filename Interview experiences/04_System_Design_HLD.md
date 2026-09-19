# Amazon SDE-2 High-Level System Design (HLD)

In Amazon SDE-2 (L5) loops, System Design evaluates your ability to architect scalable, resilient, fault-tolerant distributed systems that adhere to Amazon's principles of **Operational Excellence**, **High Availability**, and **Data Consistency**.

---

## 🔗 Quick Reference Links
- [LeetCode Discuss - Amazon System Design Questions Hub](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Amazon+System+Design)
- [Amazon DynamoDB Original Research Paper (ACM SOSP)](https://www.allthingscw.com/files/amazon-dynamo-sosp2007.pdf)
- [AWS Well-Architected Framework Whitepapers](https://aws.amazon.com/architecture/well-architected/)

---

## 🏛️ The 45-Minute Amazon System Design Template

```mermaid
flowchart TD
    A[Step 1: Clarification & Scope 5m<br/>Functional vs Non-Functional Requirements] --> B[Step 2: Back-of-Envelope Math 5m<br/>QPS, Storage, Read/Write Ratio, Latency SLA]
    B --> C[Step 3: High-Level Architecture 15m<br/>API Gateway, Services, Caching, DBs, Queues]
    C --> D[Step 4: Deep Dive Core Bottlenecks 15m<br/>Concurrency, Data Partitioning, Idempotency, Failover]
    D --> E[Step 5: Operational Excellence & Metrics 5m<br/>Telemetry, Health Checks, Canary Rollouts, Circuit Breakers]
```

---

## 📦 System Design Case 1: Amazon Order Fulfillment & Processing System

- **Frequency**: 🔥🔥🔥🔥🔥 (Amazon signature system design question)
- **Discussion Thread**: [LeetCode Discuss - Design Amazon Order Processing](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Amazon+Order+Processing)

### 1. Real Interviewer Prompt
> "Design the end-to-end order processing backend for Amazon.com. When a customer clicks 'Place Your Order', the system must reserve inventory, charge payment, generate shipping labels, and notify fulfillment centers. It must handle peak traffic (e.g., Prime Day), guarantee exactly-once order placement, and handle partial service outages gracefully."

### 2. Requirements & Scale
- **Functional Requirements**:
  - `createOrder(userId, cartItems, paymentInfo, address)`
  - `getOrderStatus(orderId)`
  - Handle order cancellation before shipment.
- **Non-Functional Requirements**:
  - **Zero Over-selling**: Never confirm an order for an item that is out of stock.
  - **High Availability**: $99.999\%$ availability for placing orders.
  - **Idempotency**: Retried requests (due to network timeout) must never double-charge or create duplicate orders.
  - **Scale**: 50,000 orders/second during Prime Day peak; 100 million active orders/day.

### 3. Architecture Diagram (Mermaid)

```mermaid
flowchart TD
    Client[Mobile / Web Client] -->|HTTPS POST with Idempotency-Key| CDN[CloudFront / API Gateway]
    CDN --> RateLimiter[Distributed Rate Limiter]
    RateLimiter --> OrderService[Order Orchestration Service]
    
    subgraph Order Management Saga
        OrderService -->|Save Order PENDING| OrderDB[(DynamoDB Order Table)]
        OrderService -->|Publish OrderCreated| SQS[Amazon SQS / EventBridge]
        
        SQS --> InventoryWorker[Inventory Reservation Service]
        InventoryWorker -->|Decrement Stock| RedisCache[(Redis Stock Cluster)]
        InventoryWorker -->|Sync| InventoryDB[(PostgreSQL / Aurora)]
        
        SQS --> PaymentWorker[Payment Service]
        PaymentWorker --> ExternalPG[Stripe / Amazon Pay Gateway]
        
        SQS --> FulfillmentWorker[Warehouse Fulfillment Service]
        FulfillmentWorker --> WarehouseQueue[Warehouse Robot Dispatch]
    end
    
    SQS --> NotificationService[SNS / SES Notification Service]
    NotificationService --> EmailPush[Email / Mobile Push]
```

### 4. Deep Dive: Distributed Transaction Pattern (Saga with Outbox)
Because services are split (Order, Inventory, Payment, Fulfillment), a 2-Phase Commit (2PC) is too slow and blocks under high traffic. We use an **Orchestrated Saga**:
1. **Idempotency**:
   - The client generates a unique UUID `Idempotency-Key`.
   - The Order Service uses a DynamoDB conditional put (`attribute_not_exists(order_id)`). If duplicate, returns the existing order immediately.
2. **Transactional Outbox**:
   - In a single local transaction, the Order Service writes the order to `OrderDB` and an event to the `Outbox` table. A CDC (Change Data Capture) process (DynamoDB Streams + Lambda) emits events to SQS/Kafka, ensuring at-least-once message delivery without dual-write race conditions.
3. **Compensating Transactions**:
   - If payment fails, the Saga orchestrator sends `ReleaseInventoryEvent` to unblock reserved items.

---

## ⚡ System Design Case 2: Flash Sale / High-Concurrency Booking Engine

- **Frequency**: 🔥🔥🔥🔥🔥
- **Discussion Thread**: [LeetCode Discuss - Design Flash Sale System](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Flash+Sale+System)

### 1. Real Interviewer Prompt
> "Design an Amazon Flash Sale / Lightning Deal system where 10,000 units of a heavily discounted iPhone are sold out in 3 seconds, while 2 million users spam the 'Buy Now' button simultaneously. Ensure no overselling occurs and the database does not crash."

### 2. High-Concurrency Mitigation Architecture

```mermaid
flowchart LR
    Users[2M Concurrent Users] --> CDN[Edge CDN - Static Cache]
    CDN --> APIGW[API Gateway + Token Bucket Throttling]
    APIGW --> Cache[Redis Cluster with Redis Lua Script]
    Cache -->|Stock > 0: Reserve| Queue[Kafka Order Queue]
    Cache -->|Stock == 0: Immediate Reject| QuickDrop[Return 'Sold Out' in 2ms]
    Queue --> OrderWorkers[Async DB Workers]
    OrderWorkers --> DB[(Aurora MySQL / DynamoDB)]
```

### 3. Preventing Overselling via Atomic Redis Lua Script
To eliminate database row locks at 500,000 RPS, stock is pre-warmed into Redis. We execute a single atomic Lua script:

```lua
-- Redis Lua Script for Atomic Inventory Deduction
local stockKey = KEYS[1]
local userKey = KEYS[2]
local userId = ARGV[1]

-- 1. Check if user already purchased (Prevent duplicate bots)
if redis.call('SISMEMBER', userKey, userId) == 1 then
    return -1 -- Already bought
end

-- 2. Check stock
local currentStock = tonumber(redis.call('GET', stockKey) or "0")
if currentStock <= 0 then
    return 0 -- Sold out
end

-- 3. Atomically decrement and record user
redis.call('DECR', stockKey)
redis.call('SADD', userKey, userId)
return 1 -- Success
```
- If Lua script returns `1`, an event is published to Kafka for asynchronous DB persistence and payment checkout.
- If payment is not completed within 10 minutes, a TTL worker increments stock back and removes the user from the purchased set.

---

## 🔔 System Design Case 3: Distributed Notification Service (Amazon SNS / SES)

- **Frequency**: 🔥🔥🔥🔥
- **Discussion Thread**: [LeetCode Discuss - Design Notification Service](https://leetcode.com/discuss/interview-question?currentPage=1&orderBy=hot&query=Design+Notification+Service)

### 1. Real Interviewer Prompt
> "Design a distributed notification platform that supports sending millions of push notifications, emails, and SMS per minute with user preference filtering, prioritization, rate limiting, and deduplication."

### 2. Key Components:
- **Priority Queues**: Separate queues for High Priority (OTP, fraud alerts) vs Low Priority (marketing emails, promotions).
- **Rate Limiting & Fatigue Control**: Do not send more than 3 marketing messages per user per day.
- **Circuit Breaker**: When downstream telecom gateways (Twilio, APNs, FCM) fail, trip circuit breakers and route messages to a Dead-Letter Queue (DLQ) with exponential backoff and jitter.

---

## 🗄️ System Design Case 4: Distributed Key-Value Store (DynamoDB Architecture)

- **Frequency**: 🔥🔥🔥🔥🔥 (Foundational question for distributed systems at Amazon)
- **Reference**: [Amazon DynamoDB Original Paper](https://www.allthingscw.com/files/amazon-dynamo-sosp2007.pdf)

### 1. Key Distributed Primitives Evaluated:

```mermaid
flowchart TD
    subgraph Consistent Hashing Ring
        N1[Node A - Token 0-100] --> N2[Node B - Token 101-200]
        N2 --> N3[Node C - Token 201-300]
        N3 --> N4[Node D - Token 301-400]
        N4 --> N1
    end
    Client -->|Hash(Key)| Router[Coordinator Node]
    Router -->|Replication Factor N=3| N1
    Router -->|Replicate| N2
    Router -->|Replicate| N3
```

| Technique | Problem Addressed | Amazon Solution |
| :--- | :--- | :--- |
| **Partitioning** | Scaling storage & throughput horizontally | **Consistent Hashing** with virtual nodes to avoid hot spots. |
| **Replication** | High availability & durability | Replicate write to next $N$ physical clockwise nodes on hash ring. |
| **Tunable Consistency** | Balancing latency vs correctness | **Quorum Protocol**: $R + W > N$ (e.g. $N=3, W=2, R=2$). |
| **Conflict Resolution** | Resolving concurrent divergent writes | **Vector Clocks** with client-side or Last-Write-Wins (LWW) resolution. |
| **Temporary Failure** | Node down during write | **Sloppy Quorum** and **Hinted Handoff**. |
| **Permanent Failure** | Replica data sync | Background anti-entropy using **Merkle Trees**. |
