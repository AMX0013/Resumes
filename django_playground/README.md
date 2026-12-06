# 🎮 IncidentDesk: Senior Backend Mock Interview Challenge

Welcome to the **IncidentDesk Lifecycle Engine** playground! This mock interview challenge replicates a real-world Staff/Senior Backend Engineering pairing interview.

You are stepping into an active engineering codebase where an initial prototype MVP was shipped under high pressure with loose CRUD constraints. As enterprise adoption scaled, the system started experiencing severe data integrity bugs, security leaks, rogue state mutations, and compliance failures.

Your mission is to harden the Django REST Framework (DRF) backend so that all **10 automated integration tests pass**.

---

## 🏢 Business Context & Problem Background

`IncidentDesk` is an enterprise B2B service management platform (modeled after Zendesk, ServiceNow, and Jira Service Management). It connects **Customers**, **Departmental Support Agents**, and **System Admins**.

### What Broke in Production?
The team initially built a barebones `ModelViewSet` that mapped HTTP verbs directly to database fields with zero guardrails. This triggered a cascade of operational crises:

1. **Pager Fatigue & Priority Inflation**: Free-tier customers discovered they could submit tickets with `priority="CRITICAL"`. This triggered automated on-call pager escalations and burned out engineers over minor questions.
2. **Missing SLA Calculation**: Support Level Agreements (SLAs) were either null or spoofed by client payloads. Enterprise customers were furious because contractual resolution timers were missing.
3. **Cross-Tenant Privacy Leak**: A customer realized they could send a `PATCH /api/tickets/{id}/` to any ticket ID in the database and silently overwrite title and description fields belonging to other companies.
4. **Mismatched Department Routing**: High-severity `SECURITY` vulnerability tickets were accidentally assigned to `BILLING` agents who lacked security clearance.
5. **Agent Workload Exhaustion**: Senior agents were inadvertently assigned 10+ tickets simultaneously, blowing out SLA response times while junior agents sat idle.
6. **Phantom State Transitions**: Tickets jumped randomly from `OPEN` directly to `RESOLVED` with zero assigned agent or context.
7. **Empty Resolution Logs**: Agents marked tickets `RESOLVED` with empty descriptions or trivial 2-letter notes (`"ok"`), leaving customers confused and triggering duplicate tickets.
8. **Premature Ticket Closure**: Agents unilaterally marked disputes `CLOSED` before the customer had verified the refund or fix.
9. **Zombie Tickets & SLA Corruption**: Automated bots reopened historically `CLOSED` tickets months later, corrupting quarterly compliance and SLA metrics.
10. **Compliance & Audit Blind Spots**: During a SOC 2 audit, the compliance officer asked for a log showing who escalated ticket #402 from Low to Critical. The database had zero audit logs, resulting in an audit non-conformance flag.

---

## 🏛️ System Architecture & Finite State Machine (FSM)

The ticket lifecycle must strictly follow a **Finite State Machine (FSM)**:

```mermaid
stateDiagram-v2
    [*] --> OPEN: Created by Customer (LOW/MEDIUM) or Admin (ANY)
    
    OPEN --> IN_PROGRESS: Assigned to Agent in matching Department\n(Agent active count < 3)
    
    IN_PROGRESS --> RESOLVED: Agent provides resolution_summary\n(>= 20 characters)
    
    RESOLVED --> IN_PROGRESS: Re-opened if customer rejects resolution
    
    RESOLVED --> CLOSED: Verified & Closed by Ticket Creator or Admin ONLY
    
    CLOSED --> [*]: Terminal State (IMMUTABLE)
```

### Prohibited / Illegal Transitions (Must return HTTP 400 Bad Request):
- `OPEN` $\rightarrow$ `RESOLVED` (Cannot resolve without being worked on)
- `OPEN` $\rightarrow$ `CLOSED` (Cannot close without a resolution)
- `OPEN` $\rightarrow$ `IN_PROGRESS` without an assigned agent
- `CLOSED` $\rightarrow$ Any Status (Closed tickets are immutable)

---

## 👥 Roles & Department Access Matrix

Users have a **Role** and a **Department**:

| Role | Allowed Category / Priority at Creation | Allowed Ticket Edits | Close Authority? |
| :--- | :--- | :--- | :--- |
| **`CUSTOMER`** | `LOW` or `MEDIUM` only. (Never `HIGH` or `CRITICAL`). | Can only view/edit **their own** tickets. Cannot re-assign agents. | **YES** (Only for tickets they created). |
| **`SUPPORT_AGENT`** | Can be assigned tickets matching their `department`. | Can transition `IN_PROGRESS` $\rightarrow$ `RESOLVED`. | **NO** (Cannot unilaterally close tickets). |
| **`ADMIN`** | Any priority (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`). | Full access across all departments and states. | **YES** (Can close any resolved ticket). |

### Department Rules:
- `Category` choices on Tickets: `GENERAL`, `BILLING`, `TECHNICAL`, `SECURITY`.
- `Department` choices on Users: `GENERAL`, `BILLING`, `TECHNICAL`, `SECURITY`.
- **Invariant**: A ticket can **only** be assigned to an agent whose `department` matches the ticket's `category`.
- **Workload Cap**: An agent cannot have more than **3** active (`status="IN_PROGRESS"`) tickets assigned simultaneously.

---

## 🧪 Forensic Breakdown of the 10 Test Cases

When you run the test suite, you will be solving these 10 explicit invariants:

| # | Test Name | Expected Behavior (Clue) | HTTP Status |
|---|:---|:---|:---:|
| **1** | `test_01_customer_cannot_create_high_or_critical_priority_ticket` | If a `CUSTOMER` attempts to POST with `HIGH` or `CRITICAL`, reject request. | `400 Bad Request` |
| **2** | `test_02_sla_due_at_calculated_automatically_on_creation` | Calculate `sla_due_at` automatically on creation based on priority: <br>• `LOW`: +72h<br>• `MEDIUM`: +24h<br>• `HIGH`: +8h<br>• `CRITICAL`: +2h | `201 Created` |
| **3** | `test_03_customer_cannot_modify_another_customers_ticket` | Customer Bob cannot `PATCH` or modify Customer Alice's ticket. | `403 Forbidden` |
| **4** | `test_04_agent_assignment_department_mismatch_rejected` | Assigning a `SECURITY` ticket to a `BILLING` agent must fail. | `400 Bad Request` |
| **5** | `test_05_agent_workload_capacity_cap` | If an agent already has 3 `IN_PROGRESS` tickets, assigning a 4th must fail. | `400 Bad Request` |
| **6** | `test_06_transition_to_in_progress_requires_assigned_agent` | Cannot transition status to `IN_PROGRESS` if `assigned_to` is `None`. | `400 Bad Request` |
| **7** | `test_07_transition_to_resolved_requires_resolution_summary` | Cannot transition to `RESOLVED` unless `resolution_summary` is provided and has $\ge 20$ characters. | `400 Bad Request` |
| **8** | `test_08_only_ticket_creator_or_admin_can_close_ticket` | An agent cannot mark a ticket `CLOSED`. Only the original `created_by` customer or an `ADMIN` can close it. | `403 Forbidden` |
| **9** | `test_09_closed_ticket_is_terminal_and_immutable` | Any attempt to update status or reopen a `CLOSED` ticket must fail. | `400 Bad Request` |
| **10** | `test_10_audit_log_created_on_status_and_assignment_changes` | Every change to `status` or `assigned_to` must create a `TicketAuditLog` record (`field_name`, `old_value`, `new_value`, `actor`). | `200 OK` |

---

## 🛠️ Codebase Layout & Where to Implement Fixes

The challenge is self-contained in `c:\Users\Amudh\OneDrive\Documents\Github\Resumes\django_playground\`:

```
django_playground/
├── test_runner.py                  # Single-command runner
├── manage.py                       # Standard Django manage.py
├── playground_project/
│   ├── settings.py                 # In-memory SQLite, Auth, REST Framework
│   └── urls.py                     # Root URL routing (/api/tickets/)
└── tickets/
    ├── models.py                   # User, Ticket, TicketAuditLog models
    ├── serializers.py              # Serializers (WHERE TO PUT FIELD & OBJECT VALIDATIONS)
    ├── views.py                    # ViewSets & Actions (WHERE TO PUT PERMISSION CHECKS & LOGIC)
    ├── permissions.py              # (Optional: create custom DRF BasePermission classes here)
    └── tests/
        └── test_ticket_api.py      # THE SPECIFICATION (DO NOT MODIFY)
```

### Strategic Architectural Tips:
1. **DRF Object Permissions**:
   - In [`tickets/views.py`](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/django_playground/tickets/views.py), implement `get_object()` or a custom `BasePermission` (`has_object_permission`) to prevent Customer B from modifying Customer Alice's ticket.
2. **Serializer Validation (`validate()`)**:
   - In [`tickets/serializers.py`](file:///c:/Users/Amudh/OneDrive/Documents/Github/Resumes/django_playground/tickets/serializers.py), use `validate()` to inspect both `instance` (the current database row) and `attrs` (the incoming PATCH payload).
   - This is the cleanest place to check:
     - Is the ticket already `CLOSED`?
     - Is it moving to `IN_PROGRESS` without an assigned agent?
     - Is it moving to `RESOLVED` without a valid `resolution_summary`?
     - Is a customer attempting to create `HIGH`/`CRITICAL` priority?
3. **SLA Calculation in `create()`**:
   - In `TicketSerializer.create(validated_data)`, compute `sla_due_at = timezone.now() + timedelta(...)` before calling `super().create()`.
4. **Assignment Endpoint**:
   - In `TicketViewSet.assign()`, validate that `agent.role == 'SUPPORT_AGENT'`, `agent.department == ticket.category`, and count how many `IN_PROGRESS` tickets that agent currently holds before saving.
5. **Transactional Audit Logging**:
   - In `perform_update` or inside the serializer/viewset, compare old vs new values for `status` and `assigned_to`, then create `TicketAuditLog` records with `actor=request.user`.

---

## 🚀 Running the Challenge

Open PowerShell in the workspace:

```powershell
cd c:\Users\Amudh\OneDrive\Documents\Github\Resumes\django_playground
.\.venv\Scripts\python test_runner.py
```

### Run a Single Test (TDD Loop):
```powershell
.\.venv\Scripts\python manage.py test tickets.tests.test_ticket_api.TicketAPILifecycleTests.test_01_customer_cannot_create_high_or_critical_priority_ticket
```

Inspect the assertion error, make your edits, and re-run until all 10 tests turn **GREEN**!
