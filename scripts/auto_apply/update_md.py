import re

runs_file = r"Job_Aplications\2026-09-24_ApplicationRuns.md"
with open(runs_file, "r", encoding="utf-8") as f:
    content = f.read()

old_block = """## 📋 [2026-09-24 20:36:42] Togetherai — Senior Software Engineer — Infra Agent Systems
* **Application Link**: [https://job-boards.greenhouse.io/togetherai/jobs/5233669007](https://job-boards.greenhouse.io/togetherai/jobs/5233669007)
* **Keyword Match Rate**: `[Distributed Systems, Backend, Python, Go, Kafka, Cloud, Kubernetes, Event-Driven, Infrastructure, Platform]`
* **Decision**: `DECISION: FILL`
* **Rationale**: Strong alignment across 10 core backend/infrastructure domains
* **Final Status**: `🟡 SUBMITTED (Awaiting Email Confirmation)`
* **Submission Snapshot**: ![SUBMITTED (Pending Email Verification)](screenshots/submitted_20260924_203642.png)"""

new_block = """## 📋 [2026-09-24 20:36:42] Together AI — Senior Software Engineer — Infra Agent Systems
* **Application Link**: [https://job-boards.greenhouse.io/togetherai/jobs/5233669007](https://job-boards.greenhouse.io/togetherai/jobs/5233669007)
* **Keyword Match Rate**: `[Distributed Systems, Backend, Python, Go, Kafka, Cloud, Kubernetes, Event-Driven, Infrastructure, Platform]`
* **Decision**: `DECISION: FILL`
* **Rationale**: Strong alignment across 10 core backend/infrastructure domains
* **Candidate Address Injected**: `320 Crescent Village Cir, Unit 1261, San Jose, CA 95134`
* **Final Status**: `✅ COMPLETED (Email Verified)`
* **Submission Proof Snapshot**:
  ![Submission Proof Snapshot](screenshots/submitted_20260924_203642.png)
* **Email Receipt Proof**:
  - **Timestamp**: `2026-09-24 20:37:00`
  - **Sender**: `no-reply@us.greenhouse-mail.io`
  - **Subject**: `Thank you for applying to Together AI`
  - **Destination**: `amudheswaran.professional@gmail.com (label:applications)`
  ![Email Confirmation Proof](screenshots/email_proof_togetherai_verified.png)

### 🛠️ Net Actions Executed
| Step | Action | Element / Field | Value / Choice | Status |
| :---: | :--- | :--- | :--- | :---: |
| 0 | `NAVIGATE` | Browser | `https://job-boards.greenhouse.io/togetherai/jobs/5233669007` | SUCCESS |
| 1 | `UPLOAD_FILE` | input[type="file"] | `AmudheswaranResume26.pdf` | SUCCESS |
| 2 | `TYPE_TEXT` | first_name | `Amudheswaran` | SUCCESS |
| 3 | `TYPE_TEXT` | last_name | `Sankaranarayanan` | SUCCESS |
| 4 | `TYPE_TEXT` | preferred_name | `Amudheswaran` | SUCCESS |
| 5 | `TYPE_TEXT` | email | `amudheswaran.professional@gmail.com` | SUCCESS |
| 6 | `TYPE_TEXT` | phone | `+17169364552` | SUCCESS |
| 7 | `TYPE_TEXT` | linkedin | `https://www.linkedin.com/in/amudheswaran/` | SUCCESS |
| 8 | `SELECT_COMBOBOX` | location | `San Jose, CA` | SUCCESS |
| 9 | `SELECT_COMBOBOX` | school | `State University of New York at Buffalo` | SUCCESS |
| 10 | `SELECT_COMBOBOX` | degree | `Master` | SUCCESS |
| 11 | `SELECT_COMBOBOX` | discipline | `Computer Science` | SUCCESS |
| 12 | `SELECT_COMBOBOX` | bay_area_based | `Yes` | SUCCESS |
| 13 | `SELECT_COMBOBOX` | sponsorship | `Yes` | SUCCESS |
| 14 | `SUBMIT_FORM` | button[type="submit"] | Clicked Submit application | SUCCESS |
| 15 | `DOM_AUDIT` | confirmation_message | `Thank you for applying.` | VERIFIED |
| 16 | `EMAIL_VERIFY` | gmail_inbox | `Thank you for applying to Together AI` received in `label:applications` | VERIFIED |"""

content_norm = content.replace("\r\n", "\n")
old_norm = old_block.replace("\r\n", "\n")
new_norm = new_block.replace("\r\n", "\n")

if old_norm in content_norm:
    content_norm = content_norm.replace(old_norm, new_norm)
    with open(runs_file, "w", encoding="utf-8") as f:
        f.write(content_norm)
    print("Successfully updated 2026-09-24_ApplicationRuns.md")
else:
    print("Old block not found!")

# Also sync to 2026-09-20_ApplicationTracking.md
tracking_file = r"Job_Aplications\2026-09-20_ApplicationTracking.md"
with open(tracking_file, "r", encoding="utf-8") as f:
    track_content = f.read()

# Row 86 is Together AI Senior Software Engineer - Infra Agent Systems (5233669007)
track_content_mod = track_content.replace(
    "| 2026-09-11 |Ready to Apply|",
    "| 2026-09-24 |✅ COMPLETED (Email Verified) [📸 Proof](Job_Aplications/screenshots/email_proof_togetherai_verified.png)|"
)

if track_content_mod != track_content:
    with open(tracking_file, "w", encoding="utf-8") as f:
        f.write(track_content_mod)
    print("Successfully updated 2026-09-20_ApplicationTracking.md")
