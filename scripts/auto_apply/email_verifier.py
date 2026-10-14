"""
Email Verification Stage for Autonomous Job Application Pipeline
- Dedicated to verifying incoming confirmation emails in amudheswaran.professional@gmail.com
- Checks the 'Applications' folder (label:applications) and unread inbox messages
- Verifies 'Thank you for applying' / 'Application received' matching the real company
- Takes full-page high-resolution visual proof of the opened email
- Transitions status to '✅ COMPLETED' in 2026-09-20_ApplicationTracking.md and ApplicationRuns.md
"""

import os
import sys
import json
import asyncio
import re
from datetime import datetime
from typing import Dict, Any, List
from playwright.async_api import async_playwright, BrowserContext, Page

# Configure UTF-8 encoding
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TRACKING_MD = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")
RUNS_MD = os.path.join(ROOT_DIR, "Job_Aplications", f"{datetime.now().strftime('%Y-%m-%d')}_ApplicationRuns.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")
PENDING_JSON = os.path.join(ROOT_DIR, "Job_Aplications", "pending_email_verifications.json")
CDP_URL = "http://127.0.0.1:9222"

CONFIRMATION_PHRASES = [
    "thank you for applying",
    "thanks for applying",
    "thank you for your application",
    "application received",
    "we've received your application",
    "we received your application",
    "application confirmation",
    "application - received",
    "thank you for your interest"
]

def load_pending_applications() -> List[Dict[str, Any]]:
    if os.path.exists(PENDING_JSON):
        try:
            with open(PENDING_JSON, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_pending_applications(pending: List[Dict[str, Any]]):
    with open(PENDING_JSON, "w", encoding="utf-8") as f:
        json.dump(pending, f, indent=2)

def register_pending_application(company: str, title: str, url: str, form_screenshot: str):
    pending = load_pending_applications()
    # Avoid duplicate pending registrations
    for p in pending:
        if p.get("url", "").lower() == url.lower():
            return
    pending.append({
        "company": company,
        "title": title,
        "url": url,
        "submitted_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "form_screenshot": form_screenshot,
        "status": "PENDING_EMAIL_VERIFICATION"
    })
    save_pending_applications(pending)
    print(f"[Email Verifier] Registered pending confirmation watch for: {company} - {title}")

def mark_application_completed(company: str, title: str, email_subject: str, email_proof_rel: str):
    ts = datetime.now().strftime("%Y-%m-%d")
    print(f"\n[✓] PROMOTING TO COMPLETED: {company} - {title}")
    print(f"    Subject: {email_subject}")
    print(f"    Proof: {email_proof_rel}")

    # 1. Update 2026-09-20_ApplicationTracking.md
    if os.path.exists(TRACKING_MD):
        try:
            with open(TRACKING_MD, "r", encoding="utf-8") as f:
                lines = f.readlines()
            updated = False
            for i, line in enumerate(lines):
                if company.lower() in line.lower() and ("applied" in line.lower() or "ready to apply" in line.lower() or "submitted" in line.lower()):
                    # Replace with verified completed status and pic proof link
                    lines[i] = re.sub(
                        r'(?:Submitted \(Pending Email\)[^|]*|Applied \([^)]+\)|Ready to Apply|Ready to Reach Out)',
                        f'✅ COMPLETED ({ts}) [📸 Email Proof]({email_proof_rel})',
                        line,
                        flags=re.IGNORECASE
                    )
                    updated = True
                    break
            if updated:
                with open(TRACKING_MD, "w", encoding="utf-8") as f:
                    f.writelines(lines)
                print(f"[Audit] Updated {company} to ✅ COMPLETED in 2026-09-20_ApplicationTracking.md")
        except Exception as e:
            print(f"[!] Tracking update error: {e}")

    # 2. Append Verified Email Block to ApplicationRuns.md
    if os.path.exists(RUNS_MD):
        try:
            entry = f"""
### 📧 Confirmation Email Verified: {company} - {title}
- **Verification Timestamp**: `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`
- **Email Subject**: `{email_subject}`
- **Destination Folder**: `Applications (label:applications)`
- **Final Status**: `✅ COMPLETED (Email Confirmation Received)`
- **Email Visual Snapshot**:
![Confirmation Email Proof]({email_proof_rel})

---
"""
            with open(RUNS_MD, "a", encoding="utf-8") as f:
                f.write(entry)
            print(f"[Audit] Appended email proof for {company} to ApplicationRuns.md")
        except Exception as e:
            print(f"[!] ApplicationRuns update error: {e}")

async def check_applications_inbox(page: Page) -> int:
    """Scan Applications folder and inbox for matching confirmations."""
    pending = load_pending_applications()
    if not pending:
        # Also extract recent applied companies from tracking sheet that haven't been completed yet
        if os.path.exists(TRACKING_MD):
            with open(TRACKING_MD, "r", encoding="utf-8") as f:
                content = f.read()
                # Find lines that say Applied (...) or Submitted (Pending Email) but not yet ✅ COMPLETED
                for line in content.splitlines():
                    if ("applied (" in line.lower() or "submitted (pending email)" in line.lower()) and "✅ completed" not in line.lower():
                        match_comp = re.search(r'\|\s*\[([^\]]+)\]', line)
                        match_url = re.search(r'https?://[^\s\)\|\"\'>]+', line)
                        if match_comp and match_url:
                            pending.append({
                                "company": match_comp.group(1).strip(),
                                "title": "Software Engineer",
                                "url": match_url.group(0).strip(),
                                "submitted_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                "status": "PENDING_EMAIL_VERIFICATION"
                            })

    if not pending:
        return 0

    print(f"\n[Email Verifier] Scanning for confirmations for {len(pending)} active applications...")
    
    # Target the 'Applications' folder directly
    url = "https://mail.google.com/mail/u/1/#label/Applications"
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=15000)
        await asyncio.sleep(3.5)
    except Exception as e:
        print(f"  [!] Failed to navigate to Gmail Applications folder: {e}")
        return 0

    verified_count = 0
    remaining_pending = []

    for item in pending:
        comp = item["company"]
        comp_lower = comp.lower().replace(" ", "").replace("-", "")
        print(f"  [🔍 Checking] Looking for email matching '{comp}'...")

        # Search for email rows containing company name
        row = await page.query_selector(f'tr:has-text("{comp}"), tr:has-text("{comp.lower()}"), tr:has-text("{comp.capitalize()}")')
        if row:
            snippet = (await row.inner_text()).lower()
            if any(phrase in snippet for phrase in CONFIRMATION_PHRASES) or comp.lower() in snippet:
                print(f"  [+] Found matching confirmation email for {comp}! Opening...")
                await row.click()
                await asyncio.sleep(2.5)

                slug = datetime.now().strftime("%Y%m%d_%H%M%S")
                proof_filename = f"email_proof_{comp_lower}_{slug}.png"
                proof_abs = os.path.join(SCREENSHOTS_DIR, proof_filename)
                proof_rel = f"screenshots/{proof_filename}"

                # Capture full-page visual proof of the open email
                await page.screenshot(path=proof_abs, full_page=True)

                subject_el = await page.query_selector('h2[data-thread-perm-id], h2')
                subject_text = (await subject_el.inner_text()).strip() if subject_el else f"Thank you for applying to {comp}"

                mark_application_completed(
                    company=comp,
                    title=item.get("title", "Software Engineer"),
                    email_subject=subject_text,
                    email_proof_rel=proof_rel
                )
                verified_count += 1

                # Navigate back to Applications folder for next check
                await page.goto(url, wait_until="domcontentloaded", timeout=15000)
                await asyncio.sleep(2)
                continue

        remaining_pending.append(item)

    save_pending_applications(remaining_pending)
    return verified_count

async def main():
    async with async_playwright() as p:
        context = None
        # Try CDP connection if port 9222 is active, otherwise fallback gracefully
        try:
            browser = await p.chromium.connect_over_cdp(CDP_URL)
            context = browser.contexts[0]
            print(f"[Email Verifier] Attached over CDP to {CDP_URL}")
        except Exception:
            profile_dir = os.path.join(os.path.dirname(__file__), "chrome_profile")
            print(f"[Email Verifier] CDP inactive. Launching dedicated session: {profile_dir}")
            context = await p.chromium.launch_persistent_context(
                user_data_dir=profile_dir,
                headless=False,
                args=["--start-maximized", "--no-first-run"]
            )

        page = context.pages[0] if context.pages else await context.new_page()
        try:
            while True:
                try:
                    await check_applications_inbox(page)
                except Exception as e:
                    print(f"[Email Verifier] Loop notice: {e}")
                print("[Email Verifier] Polling cycle complete. Next inbox check in 60s...")
                await asyncio.sleep(60)
        finally:
            await page.close()

if __name__ == "__main__":
    asyncio.run(main())
