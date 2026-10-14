"""
Sequential Match-Decide-Apply-Verify Application Engine
- Evaluates live job postings from Greenhouse API / tracking lists
- Computes Keyword Match Rate (strictly as a list of matched keywords, zero percentages)
- Decision Gate: Makes deterministic 'FILL' or 'SKIP' decision and logs to 2026-09-24_ApplicationRuns.md FIRST
- Execution:
    * Uses candidate address: 320 Crescent Village Cir, Unit 1261, San Jose 95134
    * Injects professional summary into any mandatory/required custom prompt
    * Fills application form and clicks submit
    * Audits post-submission DOM state (confirmation message/URL)
    * Connects to Gmail (amudheswaran.professional@gmail.com) in label:applications
    * Polls for company confirmation receipt email and captures full-page visual proof
    * Marks application ✅ COMPLETED only upon verified email receipt
    * Strictly executes sequentially: ONLY proceeds to next job after verification completes
"""

import os
import sys
import json
import asyncio
import re
import html
import urllib.request
from datetime import datetime
from typing import Dict, Any, List, Optional
from playwright.async_api import async_playwright, Page, BrowserContext

# Configure stdout encoding for Windows console
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROFILE_PATH = os.path.join(os.path.dirname(__file__), "profile.json")
RUNS_MD = os.path.join(ROOT_DIR, "Job_Aplications", f"{datetime.now().strftime('%Y-%m-%d')}_ApplicationRuns.md")
TRACKING_MD = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")
CDP_URL = "http://127.0.0.1:9222"
BRAVE_EXE = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

with open(PROFILE_PATH, "r", encoding="utf-8") as f:
    PROFILE = json.load(f)

# Core candidate engineering keywords for match rate evaluation
CANDIDATE_CORE_KEYWORDS = [
    "distributed systems", "backend", "microservices", "java", "spring boot",
    "python", "go", "golang", "postgresql", "mysql", "kafka", "redis",
    "cloud", "aws", "gcp", "kubernetes", "docker", "rest apis", "grpc",
    "high concurrency", "event-driven", "data pipelines", "systems engineering",
    "infrastructure", "platform", "scalability", "low latency", "throughput"
]

NEGATIVE_FILTERS = [
    "intern", "internship", "director", "vp", "vice president", "head of", "chief",
    "sales", "marketing", "recruiter", "recruiting", "talent", "accountant", "accounting",
    "counsel", "legal", "attorney", "lawyer", "operations", "strategy", "account executive",
    "people", "hr", "human resources", "finance", "billing", "tax", "payroll",
    "technical writer", "office manager", "hardware", "ios", "android", "flutter",
    "designer", "art", "animator", "video editor", "growth", "business development", "bdr", "sdr"
]

def ensure_brave_running():
    """Ensure Brave is running with remote debugging port 9222 without terminating any windows."""
    try:
        req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
        if req.getcode() == 200:
            return True
    except Exception:
        pass

    import subprocess
    print("[+] Launching Brave with CDP port 9222...")
    ps_cmd = f'Start-Process "{BRAVE_EXE}" -ArgumentList @("--remote-debugging-port=9222", "--restore-last-session")'
    subprocess.run(["powershell", "-Command", ps_cmd], check=True)
    import time
    for _ in range(20):
        time.sleep(0.5)
        try:
            req = urllib.request.urlopen(f"{CDP_URL}/json/version", timeout=1)
            if req.getcode() == 200:
                print("[+] Brave CDP is ready on 9222.")
                return True
        except Exception:
            pass
    return False

def evaluate_job(company: str, title: str, job_id: Optional[str], raw_text: str = "") -> Dict[str, Any]:
    """Deconstructs job details and computes Keyword Match Rate (zero percentages, pure keyword list)."""
    t_lower = title.lower()

    # 1. Negative Filter Check
    matched_negatives = [n for n in NEGATIVE_FILTERS if n in t_lower]
    if matched_negatives:
        return {
            "title": title,
            "company": company,
            "match_keywords": [],
            "decision": "SKIP",
            "reason": f"Filtered role category: {', '.join(matched_negatives)}"
        }

    # 2. Extract description content if empty and job_id available
    full_text = f"{title} {raw_text}".lower()
    if len(raw_text) < 100 and job_id:
        try:
            api_url = f"https://boards-api.greenhouse.io/v1/boards/{company.lower()}/jobs/{job_id}?content=true"
            req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=5) as r:
                data = json.loads(r.read().decode("utf-8"))
                content = html.unescape(data.get("content", ""))
                clean_content = re.sub(r'<[^>]+>', ' ', content)
                full_text = f"{title} {clean_content}".lower()
        except Exception:
            pass

    # 3. Compute Keyword Match Rate (list of intersection keywords)
    matched_keywords = []
    for kw in CANDIDATE_CORE_KEYWORDS:
        if kw in full_text:
            matched_keywords.append(kw.title())

    # 4. Deterministic Fill vs Skip Decision
    is_backend = any(b in full_text for b in ["backend", "distributed systems", "infrastructure", "platform", "microservices", "systems"])
    if is_backend and len(matched_keywords) >= 3:
        decision = "FILL"
        reason = f"Strong alignment across {len(matched_keywords)} core backend/infrastructure domains"
    elif "software engineer" in t_lower and len(matched_keywords) >= 2:
        decision = "FILL"
        reason = f"General software engineering role matching {len(matched_keywords)} backend competencies"
    else:
        decision = "SKIP"
        reason = "Insufficient backend/distributed systems keyword alignment"

    return {
        "title": title,
        "company": company,
        "match_keywords": matched_keywords,
        "decision": decision,
        "reason": reason
    }

def record_evaluation_to_markdown(
    eval_result: Dict[str, Any],
    job_url: str
):
    """Logs the keyword match breakdown and decision to 2026-09-24_ApplicationRuns.md FIRST."""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    comp = eval_result["company"]
    title = eval_result["title"]
    keywords_str = ", ".join(eval_result["match_keywords"]) if eval_result["match_keywords"] else "None (Non-technical / Non-backend)"
    decision = eval_result["decision"]
    reason = eval_result["reason"]

    entry = f"""
## 📋 [{ts}] {comp} — {title}
* **Application Link**: [{job_url}]({job_url})
* **Keyword Match Rate**: `[{keywords_str}]`
* **Decision**: `DECISION: {decision}`
* **Rationale**: {reason}
"""
    if decision == "SKIP":
        entry += f"* **Final Status**: `SKIPPED (Domain Mismatch)`\n\n---\n"

    with open(RUNS_MD, "a", encoding="utf-8") as f:
        f.write(entry)
    print(f"[Audit] Recorded job evaluation for {comp} - {title} to {os.path.basename(RUNS_MD)}: DECISION={decision}")

def update_run_success_in_markdown(
    comp: str,
    title: str,
    job_url: str,
    submission_proof_rel: str,
    email_proof_rel: str,
    actions: List[Dict[str, Any]]
):
    """Updates the run entry with submission confirmation and verified email receipt."""
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    actions_table = "\n".join([
        f"| {a.get('step', i+1)} | `{a.get('action', 'N/A')}` | {a.get('element', 'N/A')} | `{a.get('value', '')}` | {a.get('status', 'OK')} |"
        for i, a in enumerate(actions)
    ])

    completed_block = f"""* **Candidate Address Injected**: `320 Crescent Village Cir, Unit 1261, San Jose, CA 95134`
* **Final Status**: `✅ COMPLETED (Email Verified)`
* **Submission Proof Snapshot**:
  ![Submission Confirmation Proof]({submission_proof_rel})
* **Email Receipt Proof**:
  - **Timestamp**: `{ts}`
  - **Destination**: `amudheswaran.professional@gmail.com (label:applications)`
  - **Email Proof Snapshot**:
  ![Email Confirmation Proof]({email_proof_rel})

### 🛠️ Net Actions Executed
| Step | Action | Element / Field | Value / Choice | Status |
| :---: | :--- | :--- | :--- | :---: |
{actions_table}

---
"""
    with open(RUNS_MD, "a", encoding="utf-8") as f:
        f.write(completed_block)
    print(f"[Audit] Appended completed verification block for {comp} to {os.path.basename(RUNS_MD)}")

    # Also update 2026-09-20_ApplicationTracking.md
    if os.path.exists(TRACKING_MD):
        try:
            with open(TRACKING_MD, "r", encoding="utf-8") as f:
                content = f.read()
            date_today = datetime.now().strftime("%Y-%m-%d")
            pattern = re.compile(rf'(\|\s*\[{re.escape(comp)}\][^|]*\|[^|]*\|[^|]*\|)\s*([^|]+)(\|)', re.IGNORECASE)
            if pattern.search(content):
                content = pattern.sub(rf'\1 ✅ COMPLETED ({date_today}) [📸 Email Proof]({email_proof_rel}) \3', content)
                with open(TRACKING_MD, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"[Audit] Synced {comp} to ✅ COMPLETED in 2026-09-20_ApplicationTracking.md")
        except Exception as e:
            print(f"[!] Tracking sync warning: {e}")

async def verify_confirmation_email_inbox(page: Page, company: str, max_wait_seconds: int = 75) -> Optional[str]:
    """Navigates to Gmail label:applications, searches for company confirmation, and returns relative proof path."""
    comp_query = company.lower().strip()
    
    # Strip "ai" from end and format variations
    comp_base = comp_query
    if comp_base.endswith("ai") and len(comp_base) > 2:
        comp_base = comp_base[:-2].strip()
    
    search_terms = [
        company,
        company.lower(),
        company.capitalize(),
        comp_base,
        comp_base.capitalize(),
        f"{comp_base.capitalize()} AI",
        "no-reply@us.greenhouse-mail.io"
    ]
    
    target_url = "https://mail.google.com/mail/u/1/#label/Applications"
    print(f"\n[Email Verifier] Checking Gmail Applications folder for '{company}' confirmation...")

    start_wait = datetime.now()
    while (datetime.now() - start_wait).total_seconds() < max_wait_seconds:
        try:
            await page.goto(target_url, wait_until="domcontentloaded", timeout=15000)
            
            # Gmail is an SPA, ensure rows are rendered
            await page.wait_for_selector('tr', timeout=15000)
            await asyncio.sleep(4.0)

            # Look for an email row mentioning company name
            selectors = [f'tr:has-text("{term}")' for term in search_terms]
            row = await page.query_selector(', '.join(selectors))
            if row:
                row_text = (await row.inner_text()).lower()
                print(f"  [+] Found potential email row: {row_text.replace(chr(10), ' ')[:90]}")
                if any(p in row_text for p in ["thank", "application", "received", "interest", "confirmation"]) or comp_query in row_text:
                    print(f"  [✓] Verified confirmation email for {company}! Opening email...")
                    await row.click()
                    await asyncio.sleep(3.0)

                    slug = datetime.now().strftime("%Y%m%d_%H%M%S")
                    proof_name = f"email_proof_{comp_query}_{slug}.png"
                    proof_abs = os.path.join(SCREENSHOTS_DIR, proof_name)
                    proof_rel = f"screenshots/{proof_name}"

                    await page.screenshot(path=proof_abs, full_page=True)
                    print(f"  [✓] Saved visual email proof to: {proof_abs}")
                    return proof_rel

        except Exception as e:
            print(f"  [!] Email inbox check notice: {e}")

        print(f"  [⏳] Awaiting email arrival from {company}... ({int((datetime.now() - start_wait).total_seconds())}s elapsed)")
        await asyncio.sleep(8)

    print(f"  [-] Timeout waiting for confirmation email from {company}.")
    return None

async def execute_sequential_loop():
    """Runs the sequential evaluation, fill, submit, and email verification loop."""
    print("=" * 75)
    print(" 🚀 STARTING SEQUENTIAL AUTONOMOUS APPLICATION ENGINE")
    print(" Candidate Address: 320 Crescent Village Cir, Unit 1261, San Jose 95134")
    print(f" Active Tracking Log: {RUNS_MD}")
    print("=" * 75)

    ensure_brave_running()

    # Target queue of curated live roles
    candidate_jobs = [
        {
            "company": "Scaleai",
            "id": "4665557005",
            "title": "Infrastructure Software Engineer, Enterprise GenAI",
            "url": "https://job-boards.greenhouse.io/scaleai/jobs/4665557005"
        },
        {
            "company": "Togetherai",
            "id": "5233669007",
            "title": "Senior Software Engineer — Infra Agent Systems",
            "url": "https://job-boards.greenhouse.io/togetherai/jobs/5233669007"
        },
        {
            "company": "Togetherai",
            "id": "4835763007",
            "title": "Senior Backend Engineer, Inference Platform",
            "url": "https://job-boards.greenhouse.io/togetherai/jobs/4835763007"
        },
        {
            "company": "Togetherai",
            "id": "5152193007",
            "title": "Associate, Infrastructure Strategy & Operations",
            "url": "https://job-boards.greenhouse.io/togetherai/jobs/5152193007"
        },
        {
            "company": "Launchdarkly",
            "id": "6039575",
            "title": "Software Engineer, Core Platform",
            "url": "https://job-boards.greenhouse.io/launchdarkly/jobs/6039575"
        }
    ]

    sys.path.append(os.path.dirname(__file__))
    from auto_applier import DeterministicJobApplier

    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(CDP_URL)
        context = browser.contexts[0]
        # Keep an active page for email checks
        email_page = await context.new_page()

        for idx, job in enumerate(candidate_jobs, 1):
            comp = job["company"]
            title = job["title"]
            url = job["url"]
            job_id = job.get("id")

            print("\n" + "=" * 70)
            print(f"[{idx}/{len(candidate_jobs)}] EVALUATING: {comp} — {title}")
            print(f"URL: {url}")
            print("=" * 70)

            # Step 1: Evaluate keyword match rate
            eval_res = evaluate_job(company=comp, title=title, job_id=job_id)
            print(f"[+] Match Keywords: {eval_res['match_keywords']}")
            print(f"[+] Decision: DECISION: {eval_res['decision']} ({eval_res['reason']})")

            # Step 2: Log evaluation to 2026-09-24_ApplicationRuns.md FIRST
            record_evaluation_to_markdown(eval_result=eval_res, job_url=url)

            # Step 3: Branch on Decision
            if eval_res["decision"] == "SKIP":
                print(f"[>] Skipping {comp} — {title} as commanded by decision engine.")
                continue

            print(f"\n[+] Executing Form Fill for {comp} — {title}...")
            # Step 4: Fill and submit application
            applier = DeterministicJobApplier(
                profile_path=PROFILE_PATH,
                headless=False,
                cdp_url=CDP_URL
            )
            # Use applier to process form with auto_submit=True without redundant markdown record
            apply_res = await applier.apply_to_link(url=url, auto_submit=True, record_markdown=False)
            await applier.close()

            sub_status = apply_res.get("status", "")
            screenshot_path = apply_res.get("screenshot_path", "")
            sub_proof_rel = os.path.relpath(screenshot_path, os.path.dirname(RUNS_MD)).replace("\\", "/") if screenshot_path else ""

            if not apply_res.get("success"):
                print(f"[!] Submission blocked or unverified: {sub_status}")
                # Record the failure detail in markdown
                with open(RUNS_MD, "a", encoding="utf-8") as f:
                    f.write(f"* **Final Status**: `{sub_status}`\n* **Snapshot**: ![{sub_status}]({sub_proof_rel})\n\n---\n")
                # Do not check email if submission did not succeed
                continue

            print(f"\n[✓] Form successfully submitted! DOM Confirmation verified.")
            print(f"    Submission proof: {sub_proof_rel}")

            # Step 5: Check Email Receipt
            email_proof_rel = await verify_confirmation_email_inbox(page=email_page, company=comp, max_wait_seconds=75)

            if email_proof_rel:
                # Step 6: Mark completed and update markdown
                update_run_success_in_markdown(
                    comp=comp,
                    title=title,
                    job_url=url,
                    submission_proof_rel=sub_proof_rel,
                    email_proof_rel=email_proof_rel,
                    actions=apply_res.get("actions", [])
                )
                print(f"[✓✓] COMPLETED & VERIFIED: {comp} — {title}")
            else:
                # Log submission pending email delivery
                with open(RUNS_MD, "a", encoding="utf-8") as f:
                    f.write(f"* **Final Status**: `🟡 SUBMITTED (Awaiting Email Confirmation)`\n* **Submission Snapshot**: ![{sub_status}]({sub_proof_rel})\n\n---\n")
                print(f"[!] Email did not arrive within window for {comp}. Logged as pending.")

            print(f"\n[>>] Gating cycle finished for {comp}. Proceeding to next job in sequence...\n")
            await asyncio.sleep(3)

        await email_page.close()

    print("\n" + "=" * 75)
    print(" [✓] SEQUENTIAL APPLICATION LOOP FINISHED")
    print(f" View consolidated results in: {RUNS_MD}")
    print("=" * 75)

if __name__ == "__main__":
    asyncio.run(execute_sequential_loop())
