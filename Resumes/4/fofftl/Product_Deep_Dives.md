# Product Deep Dives (CV elaboration)

Supporting notes for interviews and the CV. The resume keeps one line per area; these notes hold the mechanics.

**Source key**
- **[you]**: you stated it in conversation on 2026-10-20.
- **[cv.md]**: already in `career-ops/cv.md`.
- **[confirm]**: you're unsure, or the detail is an assumption. Verify before using it.
- **[proposal]**: a story structure to fill with your real numbers. Not a fact until you fill it.

Mermaid diagrams render on GitHub and in most Markdown viewers.

---

## 1. Expense Reports

**How the task is done [you]:** an employee builds a report of line items. Each item has a value and attachment proof. On approval, the items become payroll lines.

```mermaid
classDiagram
  class ExpenseReport {
    +String id
    +String employeeId
    +Status status
    +Money total()
    +submit()
  }
  class ExpenseItem {
    +String id
    +String category
    +String description
    +Date date
    +Money amount
  }
  class Attachment {
    +String id
    +String type
    +String storageRef
    +String sha256
  }
  class Approval {
    +String approverId
    +Decision decision
    +DateTime decidedAt
    +String comment
  }
  class PayrollRun {
    +String period
    +RunStatus status
  }
  class PayrollLine {
    +String id
    +String employeeId
    +Money amount
    +String sourceItemId
  }
  class Money {
    +Decimal amount
    +String currency
  }
  ExpenseReport "1" *-- "1..*" ExpenseItem : contains
  ExpenseItem "1" *-- "1..*" Attachment : proof required
  ExpenseItem --> Money : value
  ExpenseReport "1" o-- "0..*" Approval : decided by
  Approval ..> PayrollLine : on approval creates
  PayrollRun "1" *-- "0..*" PayrollLine : contains
  PayrollLine --> ExpenseItem : sourced from
```

**Rules the design enforces [confirm]**
- An item can't be submitted without at least one attachment.
- The report total is the sum of its item amounts, in one currency.
- Only approved items produce payroll lines. Each item produces at most one line (`sourceItemId` unique), so nothing is paid twice.

**Story [proposal → fill]:** "Employees had to [pain: e.g., chase reimbursements by email]. I modelled reports as items with mandatory proof, and made approval the only event that creates a payroll line. The unique source-item key stops double payment on retries." Numbers to add: volume of reports per run, cycle time before and after.

**Resume-ready form (4-part), once confirmed:** "Built expense reimbursement where receipt-backed items flow into payroll on approval, with a unique source-item key preventing double payment."

---

## 2. Assets

**How the task is done [you]:** an asset has an identifier, a type, a quantity, a location, a cost, and an optional holder it's tagged to. The type is a recursive classifier. Level 1 is hardware, software, and so on. If a level has nested classifiers, the classification goes one level deeper, to any depth.

```mermaid
classDiagram
  class AssetType {
    +String id
    +String name
    +int level
  }
  class Asset {
    +String identifier
    +int quantity
    +Money cost
  }
  class Location {
    +String id
    +String name
  }
  class Holder {
    +String id
    +String kind
  }
  class Money {
    +Decimal amount
    +String currency
  }
  AssetType "1" *-- "0..*" AssetType : nests (level n+1)
  Asset "0..*" --> "1" AssetType : classified as
  Asset "0..*" --> "1" Location : located at
  Asset "0..*" --> "0..1" Holder : tagged to
  Asset --> Money : cost
```

**Design questions [confirm]**
- Must an asset be classified at a leaf type, or can it sit at any level?
- Is `Holder` an employee, a team, or either? Is `tagged to` optional for unassigned stock?
- Is quantity a unit count for hardware and a seat count for software licences?

**Story [proposal → fill]:** "Reporting needed to roll up by any level of the category tree, so I made the type a recursive classifier rather than a flat enum. Each asset carries identifier, quantity, holder, location, and cost, so finance and IT query the same record." Add: how many levels in practice, and the reporting question it answered.

---

## 3. Evals: LLM-as-judge (learning and story)

**What you did [you]:** LLM-as-a-judge against expected outcomes.

**What the judge does.** It takes the input, the expected outcome (the "golden" answer or the required behaviour), and the run's output or trace. It scores the run against a written rubric and returns pass or fail with a reason.

**Why a reviewer will push on it.** A judge is a model, so it has its own error. Typical failure modes:
- **Position bias:** it prefers the first option in a pairwise comparison. Swap the order and check that the verdict holds.
- **Verbosity bias:** it rewards longer answers.
- **Self-preference:** a judge tends to favour outputs from its own model family.
- **Non-determinism:** the same case can score differently across runs. Run each case several times and report the spread.

**What makes it credible.** Calibrate the judge against human labels on a sample of 50 to 100 cases, then report percent agreement and Cohen's kappa. Without that, "LLM-as-judge against expectation" is a claim, not a measurement.

**Story options [proposal → pick one that's true]**
- **A. Regression gate.** "Before changing [prompt / model / tool], I ran a golden set of [N] agent workflows with expected outcomes through the harness. The judge scored each run on [rubric: right tool, right arguments, policy followed, final state]. It flagged [Y] regressions before [release]."
- **B. Policy adherence.** "The judge checked whether agent answers followed the operating policy for [voice / chat], with the policy quoted in the rubric. It found [Y] answers that broke policy."
- **C. Calibration (the credible upgrade).** "I checked the judge against [M] human labels and reported [X]% agreement, kappa [k]. Where it disagreed, I [tightened the rubric / changed the judge model]." Use this only if it's done. If it isn't, say it's the next step.

**Resume template, only with true numbers:** "Ran a golden set of [N] agent workflows with expected outcomes and an LLM-as-judge rubric; judge agreement with human labels was [X]%, catching [Y] regressions before release."

**What to learn from this area**
- Golden sets come from real traces, not invented examples.
- Write the rubric before you run the judge, so the expectation can't drift to fit the output.
- Keep one metric per failure type. A single "quality score" hides the failure you care about.

---

## 4. CI/CD: GitHub to GKE

**What you did [you]:** the path runs from GitHub to GKE. Images are deployed through a script. Load balancing, an allowlist, a VPC layer, Pub/Sub, and IAM service accounts sit around the cluster. Vault holds PII data, separate from environment secrets. A service-token handshake connects the pipeline to the repos.

**Open points [confirm]**
- **"Allocated resource group":** on Azure a resource group is a container for resources. On GCP the nearest objects are the **project**, the **namespace**, and the **ResourceQuota**. Which one did the script map each service to?
- **Repo token:** a GitHub App installation token (short-lived, scoped) or a personal access token?
- **Allowlist:** a Cloud Armor security policy, load-balancer authorised sources, or something else?
- **Env secrets:** where do they live (GCP Secret Manager, Kubernetes Secrets, something else)?

```mermaid
sequenceDiagram
  participant Dev as Developer
  participant GH as GitHub
  participant CI as CI workflow
  participant AR as Artifact Registry
  participant Dep as "Deploy script (confirm)"
  participant GKE as GKE cluster
  participant LB as "Load balancer and allowlist (confirm)"
  participant V as Vault (PII only)
  participant PS as Pub/Sub
  Dev->>GH: merge to main
  GH->>CI: trigger workflow (repo token, confirm type)
  CI->>CI: build and test
  CI->>AR: push image
  CI->>Dep: deploy service
  Dep->>GKE: apply manifests to its resource unit (confirm: project, namespace, or quota)
  GKE->>GKE: pods run as an IAM service account (Workload Identity)
  GKE->>V: fetch PII with the service identity
  GKE->>PS: publish and subscribe events
  LB->>GKE: allowlisted sources only (confirm mechanism)
```

**Story [proposal → fill]:** "Services shipped to one shared cluster, and each deploy had to land in the right isolation boundary with the right identity. I built the path so that [image build → registry → deploy script → cluster], with a per-service IAM identity, private networking behind an allowlisted load balancer, and PII kept in Vault. Result: [deploy lead time, incidents from misconfiguration, or onboarding time for a new service]."

**Resume template [confirm first]:** "Built the GitHub-to-GKE deploy path with per-service IAM identities, a private VPC cluster behind an allowlisted load balancer, Pub/Sub for async events, and PII kept in Vault, separate from runtime config."

**What to learn from this area**
- **Least privilege:** each workload gets its own identity, with no shared keys in pods.
- **Short-lived credentials:** prefer tokens that expire over static keys.
- **Separate PII from config:** PII gets its own store, access audit, and rotation. Config secrets are a different category.
- **Azure to GCP mapping:** resource group → project or namespace; Azure DevOps service connection → Workload Identity Federation.

---

## 5. Observability

**What you did [you]:** you built uniform logging through a shared library. Logs feed the observability layer. You set up the alarms. Teammates you led tuned them further, so part of the tuning is abstracted away from you.

**Backed by cv.md:** the OpenTelemetry logger and GCP Cloud Monitoring alerts on failed processing.

```mermaid
flowchart LR
  S1[Service A] --> L[Shared logging lib: structured fields and trace_id]
  S2[Service B] --> L
  S3[Agent harness] --> L
  L --> C[Collector and OpenTelemetry export]
  C --> O["Observability layer (confirm product)"]
  O --> A[Alert policies]
  A --> N[Notification channel]
  A -.-> T[Thresholds tuned by the team I led]
```

**Story [proposal → fill]:** "Every service logged differently, so incidents needed manual correlation. I designed the log contract and the shared library, with a trace ID on every line, and set up the alarms. My team tuned the thresholds afterwards. Result: [alert noise down X%, time to detect or time to triage]." Be explicit about the split. You own the design and the leadership. You didn't tune every threshold yourself.

**Log contract (what to learn)**
- Minimum fields: timestamp, severity, service, trace_id, span_id, event name, tenant ID.
- No PII in logs. Redact or keep it out.
- Alert on symptoms (SLO burn rate, failed processing), not on causes (CPU spikes).
- Every alert links to a runbook.

**Resume template [confirm first]:** "Standardized structured logging in a shared library across services, correlated by trace ID into GCP Cloud Monitoring alerting; led the team that tuned thresholds to [outcome]."

---

## 6. Traces: one framework for all

**Current state [you]:** agent traces run in LangSmith. The services use the OpenTelemetry logger.

**What I checked (April 2026 docs)**
- **OpenTelemetry** is a vendor-neutral standard for traces, metrics, and logs. Its GenAI conventions (`gen_ai.*` attributes) are still **experimental**, so pin the SDK version.
- **Langfuse** accepts OTLP traces at `/api/public/otel` over HTTP. It also offers regional endpoints, including a HIPAA region, and can be self-hosted. Its OTLP endpoint doesn't accept gRPC.
- **LangSmith** accepts OTLP traces and has native OpenTelemetry support in its SDK for LangChain and LangGraph (`LANGSMITH_OTEL_ENABLED`).

**Recommendation**
1. **Instrument once with OpenTelemetry.** That covers the NestJS services, the Kafka consumers, the Go and Python components, and the agent harness, with `gen_ai.*` spans for LLM calls and tool calls.
2. **Pick one backend for the agent traces and evals.** I'd choose **Langfuse, self-hosted**. Reasons: the platform handles PII, so you want data control and a HIPAA-capable region. OpenTelemetry gives one instrumentation layer across mixed languages. And because the backend is just an OTLP exporter, swapping it later is configuration, not a rewrite. If you want the tightest LangGraph integration above everything else, LangSmith is the alternative, with a hosted data path.
3. **Keep content capture off by default.** The GenAI conventions make prompt and response content opt-in. Leave it off unless a redaction step is in place.

**Migration plan [proposal]**
1. Add the OpenTelemetry SDK and `gen_ai.*` spans to the agent harness (LLM calls and tool calls), then to the Kafka and HTTP services.
2. Export OTLP to Langfuse in staging.
3. Run LangSmith and Langfuse in parallel for about two weeks, and compare trace completeness.
4. Export the golden sets and judge results from LangSmith, retire LangSmith tracing, and keep evals on the chosen backend.

---

## Open items before these go into the CV

1. Confirm the resource-group unit (project, namespace, or quota).
2. Confirm the repo token type and the allowlist mechanism.
3. Confirm where env secrets live.
4. Confirm the observability product (Cloud Logging, Cloud Monitoring, or other).
5. Pick one eval story (A, B, or C) and fill its numbers. Otherwise the eval line stays out.
6. Confirm the Expense uniqueness rule and the Asset leaf rule.
