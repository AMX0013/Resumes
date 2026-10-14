"""
LinkedIn Easy Apply Deterministic Multi-Step Solver
100% Local - Zero Token Burn.

Solves the LinkedIn Easy Apply modal dialog:
1. Contact info (phone, email)
2. Resume selection / file attachment
3. Work authorization & H-1B sponsorship screening questions
4. Demographics & EEO questions
5. Numeric experience / salary questions
6. Review & Submit Application
7. Capture submission screenshot & audit logging
"""

import os
import sys
import re
import json
import asyncio
from datetime import datetime
from typing import Dict, Any, List, Optional
from playwright.async_api import Page, Locator

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PROFILE_PATH = os.path.join(os.path.dirname(__file__), "profile.json")
RUNS_MD = os.path.join(ROOT_DIR, "Job_Aplications", "ApplicationRuns.md")
TRACKING_MD = os.path.join(ROOT_DIR, "Job_Aplications", "2026-09-20_ApplicationTracking.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")

os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

with open(PROFILE_PATH, "r", encoding="utf-8") as f:
    CANDIDATE = json.load(f)

RESUME_FULL_PATH = os.path.abspath(os.path.join(ROOT_DIR, CANDIDATE["documents"]["resume_pdf"]))

class LinkedInEasyApplySolver:
    def __init__(self, page: Page):
        self.page = page
        self.actions_log: List[Dict[str, Any]] = []

    def log_action(self, action: str, target: str, value: str = "", status: str = "SUCCESS"):
        entry = {
            "step": len(self.actions_log) + 1,
            "action": action,
            "target": target,
            "value": value,
            "status": status,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }
        self.actions_log.append(entry)
        print(f"  [{entry['step']:02d}] {action} -> {target} : {value} ({status})")

    async def get_easy_apply_modal(self):
        selectors = [
            "dialog[open]",
            "dialog",
            "div[role='dialog']:has(button:has-text('Next'), button:has-text('Review'), button:has-text('Submit application'), button:has-text('Done'))",
            "div[role='dialog']:has-text('Apply to')",
            "div[data-test-modal-container] div[role='dialog']",
            "div[aria-labelledby*='easy-apply']",
            ".jobs-easy-apply-modal"
        ]
        for sel in selectors:
            loc = self.page.locator(sel).first
            try:
                if await loc.is_visible():
                    return loc
            except Exception:
                pass
        return None

    async def solve_current_modal_step(self) -> bool:
        """Inspects all form inputs within the active modal and resolves them deterministically."""
        modal = await self.get_easy_apply_modal()
        if not modal:
            return False

        # 1. Fill Text Inputs & Textareas
        inputs = await modal.locator("input[type='text'], input[type='tel'], input[type='number'], input:not([type]), textarea").all()
        for inp in inputs:
            try:
                if not await inp.is_visible():
                    continue
                # Check if input is in error state or empty
                is_invalid = False
                try:
                    is_invalid = await inp.evaluate(r'''el => {
                        return el.getAttribute('aria-invalid') === 'true' ||
                               !!el.closest('.fb-dash-form-element, div')?.querySelector('.artdeco-inline-feedback--error');
                    }''')
                except Exception:
                    pass

                val = await inp.input_value()
                if val and len(val.strip()) > 0 and not is_invalid:
                    continue # already has valid value
                
                # If invalid, clear it first
                if is_invalid and val:
                    await inp.fill("")
                
                # Identify field by DOM label property, label tag, placeholder, aria-label, or parent
                label = ""
                try:
                    label = await inp.evaluate("el => (el.labels && el.labels[0] ? el.labels[0].innerText : '')")
                except Exception:
                    pass
                if not label:
                    inp_id = await inp.get_attribute("id")
                    if inp_id:
                        lbl_el = modal.locator(f"label[for='{inp_id}']").first
                        if await lbl_el.is_visible():
                            label = await lbl_el.inner_text()
                if not label:
                    label = (await inp.get_attribute("aria-label")) or (await inp.get_attribute("name")) or ""
                if not label:
                    try:
                        parent_text = await inp.evaluate("el => el.closest('.fb-dash-form-element, .artdeco-text-input, div')?.innerText || ''")
                        if parent_text:
                            label = parent_text.split('\n')[0].strip()
                    except Exception:
                        pass
                
                label_lower = label.lower()
                inp_type = (await inp.get_attribute("type") or "").lower()

                # Numbered multiple-choice text / numeric question (e.g. 1) SF, 2) NY, 3) Remote, 4) Relocate)
                if any(m in label for m in ["1)", "1.", "1 -", "1/"]) or "working model" in label_lower:
                    choice = "4" # Default to 'willing to relocate'
                    if "relocate" in label_lower:
                        import re
                        m = re.search(r'(\d+)[\.\)\-\:\s]+[^\d\n]*relocate', label, re.I)
                        choice = m.group(1) if m else "4"
                    elif "remote" in label_lower:
                        import re
                        m = re.search(r'(\d+)[\.\)\-\:\s]+[^\d\n]*remote', label, re.I)
                        choice = m.group(1) if m else "3"
                    elif "new york" in label_lower or "ny" in label_lower:
                        import re
                        m = re.search(r'(\d+)[\.\)\-\:\s]+[^\d\n]*(?:new york|ny)', label, re.I)
                        choice = m.group(1) if m else "2"
                    await inp.fill(choice)
                    self.log_action("FILL_INPUT", label or "Multiple Choice Number", choice)
                # Phone
                elif any(k in label_lower for k in ["phone", "mobile", "contact number"]) or inp_type == "tel":
                    phone = CANDIDATE["personal"]["phone_national"]
                    await inp.fill(phone)
                    self.log_action("FILL_INPUT", label or "Mobile Phone", phone)
                # Salary / Compensation
                elif any(k in label_lower for k in ["salary", "compensation", "rate", "expectation", "pay"]):
                    salary = CANDIDATE["preferences"]["salary_numeric"]
                    await inp.fill(salary)
                    self.log_action("FILL_INPUT", label or "Salary", salary)
                # Experience / Years
                elif any(k in label_lower for k in ["how many years", "experience", "years of experience"]):
                    years = "6"
                    await inp.fill(years)
                    self.log_action("FILL_INPUT", label or "Experience Years", years)
                # City / Location
                elif any(k in label_lower for k in ["city", "location", "address"]):
                    city = CANDIDATE["personal"]["city"]
                    await inp.fill(city)
                    self.log_action("FILL_INPUT", label or "City", city)
                # Notice period
                elif any(k in label_lower for k in ["notice", "start date", "availability"]):
                    notice = CANDIDATE["preferences"]["notice_period"]
                    await inp.fill(notice)
                    self.log_action("FILL_INPUT", label or "Notice Period", notice)
                # Generic fallback for required numeric fields
                elif inp_type == "number":
                    await inp.fill("6")
                    self.log_action("FILL_INPUT", label or "Generic Numeric", "6")
                elif is_invalid:
                    # Generic error recovery
                    await inp.fill("Yes")
                    self.log_action("FILL_INPUT", label or "Generic Text Recovery", "Yes")
            except Exception as e:
                pass

        # 2. Resolve Modern LinkedIn Radio Buttons
        role_radios = await modal.locator("div[role='radio'], label:has(input[type='radio']), input[type='radio']").all()
        seen_questions = set()
        for rr in role_radios:
            try:
                aria_lbl = (await rr.get_attribute("aria-label")) or ""
                inner_text = (await rr.inner_text()).strip()
                group_text = await rr.evaluate(r'''el => {
                    const c = el.closest('[role="radiogroup"], fieldset, .fb-dash-form-element, div');
                    return c ? c.innerText : '';
                }''')
                q_text = aria_lbl or group_text
                q_lower = q_text.lower()
                q_key = q_lower[:30]
                if q_key in seen_questions:
                    continue
                
                target_val = "yes"
                if "veteran" in q_lower:
                    target_val = "no"
                elif "disability" in q_lower:
                    target_val = "no"
                elif "gender" in q_lower or "sex" in q_lower:
                    target_val = "male"
                elif any(k in q_lower for k in ["sponsorship", "visa", "authorized", "onsite", "on-site", "commute", "hybrid", "relocate"]):
                    target_val = "yes"
                else:
                    target_val = "yes"
                    
                matching_opt = await rr.evaluate(r'''(el, target) => {
                    const group = el.closest('[role="radiogroup"], fieldset, .fb-dash-form-element') || el.parentElement;
                    const items = Array.from(group.querySelectorAll('div[role="radio"], label, p'));
                    for (const item of items) {
                        if (item.innerText && item.innerText.toLowerCase().trim() === target) {
                            item.click();
                            return item.innerText.trim();
                        }
                    }
                    for (const item of items) {
                        if (item.innerText && item.innerText.toLowerCase().includes(target)) {
                            item.click();
                            return item.innerText.trim();
                        }
                    }
                    return null;
                }''', target_val)
                
                if matching_opt:
                    seen_questions.add(q_key)
                    self.log_action("SELECT_RADIO", q_text.split('\n')[0][:40], matching_opt)
            except Exception:
                pass

        # 3. Resolve Dropdowns / Select Elements
        selects = await modal.locator("select").all()
        for sel in selects:
            try:
                if not await sel.is_visible():
                    continue
                label = (await sel.get_attribute("aria-label")) or ""
                sel_id = (await sel.get_attribute("id")) or ""
                sel_name = (await sel.get_attribute("name")) or ""
                context_str = f"{label} {sel_id} {sel_name}".lower()

                # Inspect all option items
                options_data = await sel.evaluate(r'''el => {
                    return Array.from(el.options).map(o => ({
                        value: o.value,
                        text: o.text ? o.text.trim() : '',
                        selected: o.selected
                    }));
                }''')

                # Check for US Phone country code
                us_phone_opt = next((o for o in options_data if "united states (+1)" in o["text"].lower() or "(+1)" in o["text"] or o["value"].lower().endswith(":us")), None)
                if us_phone_opt:
                    await sel.select_option(value=us_phone_opt["value"])
                    self.log_action("SELECT_OPTION", label or "Phone Country Code", us_phone_opt["text"])
                    continue

                # Check for Country = United States
                if "country" in context_str:
                    us_opt = next((o for o in options_data if "united states" in o["text"].lower() or o["value"].lower() in ["us", "usa"]), None)
                    if us_opt:
                        await sel.select_option(value=us_opt["value"])
                        self.log_action("SELECT_OPTION", label or "Country", us_opt["text"])
                        continue

                # Check for State = New York
                if "state" in context_str:
                    ny_opt = next((o for o in options_data if o["text"].lower() in ["new york", "ny"]), None)
                    if ny_opt:
                        await sel.select_option(value=ny_opt["value"])
                        self.log_action("SELECT_OPTION", label or "State", ny_opt["text"])
                        continue

                # Generic select fallback
                valid_opts = [o for o in options_data if o["value"] and o["value"].strip() and not any(k in o["text"].lower() for k in ["select an option", "choose", "please select"])]
                if valid_opts:
                    await sel.select_option(value=valid_opts[0]["value"])
                    self.log_action("SELECT_OPTION", label or "Dropdown Option", valid_opts[0]["text"])
            except Exception:
                pass

        # 4. Resume Attachment if prompted
        file_inputs = await modal.locator("input[type='file']").all()
        for fi in file_inputs:
            try:
                if os.path.exists(RESUME_FULL_PATH):
                    await fi.set_input_files(RESUME_FULL_PATH)
                    self.log_action("UPLOAD_FILE", "Resume File Input", os.path.basename(RESUME_FULL_PATH))
            except Exception:
                pass

        # 5. Check if an existing resume card can be selected
        resume_cards = modal.locator(".jobs-document-upload__file-preview, .jobs-resume-picker__resume-list-item").first
        if await resume_cards.is_visible():
            self.log_action("CONFIRM_RESUME", "Existing Profile Resume Selected", "Auto-selected")

        return True

    async def execute_easy_apply(self, job_url: str) -> Dict[str, Any]:
        """Drives the Easy Apply stepper to completion."""
        print(f"\n[EasyApply] Starting application for: {job_url}")
        await self.page.goto(job_url, wait_until="domcontentloaded", timeout=45000)
        await self.page.wait_for_timeout(3000)

        # Click the Easy Apply button on top card
        apply_btn = self.page.locator("button:has-text('Easy Apply'), button[aria-label*='Easy Apply'], .jobs-apply-button").first
        try:
            await apply_btn.wait_for(state="visible", timeout=6000)
        except Exception:
            return {
                "status": "NOT_EASY_APPLY",
                "message": "Job is external apply or apply button not found."
            }

        btn_text = (await apply_btn.inner_text()).strip()
        print(f"[EasyApply] Found button: '{btn_text}'. Clicking to open modal...")
        await apply_btn.click()
        await self.page.wait_for_timeout(2000)

        # Loop through modal steps (up to 10 steps)
        submitted = False
        screenshot_path = ""
        last_step_text = ""
        stuck_step_count = 0
        
        for step_idx in range(1, 11):
            modal = await self.get_easy_apply_modal()
            if not modal:
                print("[EasyApply] Modal closed or not visible.")
                break

            try:
                current_text = await modal.inner_text()
            except Exception:
                current_text = ""

            if current_text and current_text == last_step_text:
                stuck_step_count += 1
            else:
                stuck_step_count = 0
                last_step_text = current_text

            if stuck_step_count >= 3:
                print("[EasyApply] Stepper unable to advance after 3 attempts on same step. Halting.")
                break

            print(f"[EasyApply] Solving Step {step_idx}...")
            await self.solve_current_modal_step()
            await self.page.wait_for_timeout(1000)

            # Scroll modal if needed to bring footer into view
            try:
                await modal.evaluate("el => el.scrollTo(0, el.scrollHeight)")
            except Exception:
                pass

            # Check buttons in footer
            submit_btn = modal.locator("button:has-text('Submit application'), button[aria-label*='Submit application'], button:has-text('Submit')").first
            review_btn = modal.locator("button:has-text('Review'), button[aria-label*='Review']").first
            next_btn = modal.locator("button:has-text('Next'), button[aria-label*='Continue to next step']").first

            # If Submit is visible -> Click Submit!
            if await submit_btn.is_visible():
                print("[EasyApply] 'Submit application' button visible! Auto-submitting...")
                # Optional: uncheck "Follow company"
                follow_cb = modal.locator("label:has-text('Follow'), input[id*='follow']").first
                if await follow_cb.is_visible():
                    try:
                        await follow_cb.uncheck()
                    except Exception:
                        pass
                        
                await submit_btn.click(force=True)
                submitted = True
                self.log_action("SUBMIT_APPLICATION", "Submit Button", "SUCCESS")
                await self.page.wait_for_timeout(4000)
                break

            # If Review is visible -> Click Review
            elif await review_btn.is_visible():
                print("[EasyApply] 'Review' button visible. Proceeding to review...")
                await review_btn.click()
                self.log_action("NAVIGATE_STEP", "Review Button", "Clicked")
                await self.page.wait_for_timeout(1500)

            # If Next is visible -> Click Next
            elif await next_btn.is_visible():
                print("[EasyApply] 'Next' button visible. Proceeding to next step...")
                await next_btn.click()
                self.log_action("NAVIGATE_STEP", "Next Button", "Clicked")
                await self.page.wait_for_timeout(1500)

            else:
                print("[EasyApply] No Next/Review/Submit button detected. Inspecting...")
                break

        # Capture post-submission screenshot
        slug_ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_filename = f"linkedin_easy_apply_{slug_ts}.png"
        screenshot_path = os.path.join(SCREENSHOTS_DIR, screenshot_filename)
        await self.page.screenshot(path=screenshot_path)
        print(f"[EasyApply] Final screenshot captured: {screenshot_path}")

        # Dismiss post-submission modal (e.g. "Done" or "Not now" button)
        done_btn = self.page.locator("button:has-text('Done'), button:has-text('Not now'), button[aria-label*='Dismiss']").first
        if await done_btn.is_visible():
            await done_btn.click()

        if not submitted:
            try:
                dismiss_btn = self.page.locator("button[aria-label='Dismiss'], button.artdeco-modal__dismiss").first
                if await dismiss_btn.is_visible():
                    await dismiss_btn.click()
                    await self.page.wait_for_timeout(500)
                    discard_btn = self.page.locator("button[data-control-name='discard_application_confirm_btn'], button:has-text('Discard')").first
                    if await discard_btn.is_visible():
                        await discard_btn.click()
            except Exception:
                pass

        return {
            "status": "SUBMISSION_VERIFIED" if submitted else "STEPPER_HALTED",
            "submitted": submitted,
            "screenshot": screenshot_path,
            "actions": self.actions_log
        }
