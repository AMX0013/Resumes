"""
Playwright Browser Automation Agent driven by Laya Decision Head.
Performs end-to-end job application filling:
- Navigation & portal detection (Workable, Greenhouse, Lever, Ashby, Workday)
- Account login/registration
- Resume PDF injection (via set_input_files)
- Form field populating (Name, Phone, Address, Links, Questions, Radio choices)
- Captures confirmation snapshot in Job_Aplications/screenshots/
- Persists full execution run history and net actions to Job_Aplications/ApplicationRuns.md
"""

import os
import sys
import asyncio
from datetime import datetime
from typing import Dict, Any, List, Optional
from playwright.async_api import async_playwright, Page, Browser, BrowserContext

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from laya_decision_engine import LayaDecisionEngine

class LayaJobApplicationAgent:
    def __init__(self, headless: bool = False, laya_endpoint: Optional[str] = None):
        self.headless = headless
        self.decision_engine = LayaDecisionEngine(endpoint_url=laya_endpoint) if laya_endpoint else LayaDecisionEngine()
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.actions_log: List[str] = []
        self.detailed_actions: List[Dict[str, Any]] = []

    async def initialize(self):
        """Start Playwright and launch Chromium."""
        if not self.playwright:
            self.playwright = await async_playwright().start()
            self.browser = await self.playwright.chromium.launch(
                headless=self.headless,
                args=["--start-maximized", "--disable-blink-features=AutomationControlled"]
            )
            self.context = await self.browser.new_context(
                no_viewport=True,
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36"
            )
            self.page = await self.context.new_page()

    async def close(self):
        """Clean up browser resources."""
        if self.context:
            await self.context.close()
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    async def extract_interactive_elements(self) -> List[Dict[str, Any]]:
        """
        Scan page DOM for interactive elements and assign deterministic data-laya-id tags.
        """
        assert self.page is not None
        
        js_code = """
        () => {
            const items = [];
            const roots = [document];
            for(let i=0; i<roots.length; i++) {
                for(const e of roots[i].querySelectorAll('*')) {
                    if(e.shadowRoot) roots.push(e.shadowRoot);
                }
            }
            
            const labelText = e => {
                const copy = e.cloneNode(true);
                copy.querySelectorAll('input,textarea,select,button,[aria-hidden="true"]').forEach(n=>n.remove());
                return copy.textContent || '';
            };
            
            const getName = e => {
                const root = e.getRootNode();
                const ids = (e.getAttribute('aria-labelledby') || '').split(/\\s+/).filter(Boolean);
                return (ids.map(id=>(root.getElementById?.(id)||document.getElementById(id))?.textContent||'').join(' ') 
                    || e.getAttribute('aria-label') 
                    || [...(e.labels||[])].map(labelText).join(' ') 
                    || e.getAttribute('alt') 
                    || e.getAttribute('placeholder') 
                    || e.innerText 
                    || e.getAttribute('title') 
                    || '').replace(/\\s+/g,' ').trim().substring(0, 150);
            };

            const candidates = [];
            for (const root of roots) {
                const els = root.querySelectorAll('a[href],button,input,textarea,select,summary,[contenteditable="true"],[role="button"],[role="link"],[role="option"],[role="tab"],[role="checkbox"],[role="radio"],[role="combobox"],[role="textbox"],[role="searchbox"],[role="menuitem"]');
                for (const el of els) candidates.push(el);
            }

            let idx = 0;
            for (const el of candidates) {
                const rect = el.getBoundingClientRect();
                const style = window.getComputedStyle(el);
                const isHidden = style.display === 'none' || style.visibility === 'hidden' || (rect.height === 0 && rect.width === 0);
                
                // Allow hidden input[type=file]
                const isFileInput = el.tagName.toLowerCase() === 'input' && el.type === 'file';
                const isRadio = el.tagName.toLowerCase() === 'input' && el.type === 'radio';
                if (isHidden && !isFileInput && !isRadio) continue;

                el.setAttribute('data-laya-id', String(idx));
                
                const accessibleName = getName(el);

                items.push({
                    index: idx++,
                    tag: el.tagName.toLowerCase(),
                    type: el.type || '',
                    name: el.name || '',
                    id: el.id || '',
                    text: accessibleName,
                    placeholder: el.placeholder || '',
                    aria_label: el.getAttribute('aria-label') || '',
                    value: typeof el.value === 'string' ? el.value.substring(0,100) : '',
                    is_file_input: isFileInput,
                    is_visible: !isHidden
                });
            }
            return items;
        }
        """
        try:
            elements = await self.page.evaluate(js_code)
            return elements
        except Exception as e:
            self.actions_log.append(f"DOM evaluation error: {str(e)}")
            return []

    async def apply_for_job(
        self,
        careers_url: str,
        resume_pdf_path: str = "",
        email: str = "",
        password: str = "",
        first_name: str = "",
        last_name: str = "",
        full_name: str = "",
        phone: str = "",
        address: str = "",
        city: str = "",
        postcode: str = "",
        country: str = "United States",
        summary: str = "",
        cover_letter: str = "",
        expected_salary: str = "",
        available_start_date: str = "",
        linkedin_url: str = "",
        github_url: str = "",
        custom_answers: Optional[Dict[str, Any]] = None,
        auto_submit: bool = False,
        history_md_path: Optional[str] = None,
        max_steps: int = 30
    ) -> Dict[str, Any]:
        """
        Execute autonomous fire-and-forget job application loop.
        Auto-populates missing arguments from candidate_profile.json checklist.
        """
        profile = self.decision_engine.profile
        personal = profile.get("personal", {})
        prefs = profile.get("preferences", {})
        docs = profile.get("default_documents", {})

        email = email or personal.get("email", "")
        first_name = first_name or personal.get("first_name", "")
        last_name = last_name or personal.get("last_name", "")
        full_name = full_name or personal.get("full_name", f"{first_name} {last_name}".strip())
        phone = phone or personal.get("phone", "")
        address = address or personal.get("address", "")
        city = city or personal.get("city", "")
        postcode = postcode or personal.get("postcode", "")
        country = country or personal.get("country", "United States")
        summary = summary or docs.get("summary", "")
        cover_letter = cover_letter or docs.get("cover_letter", "")
        expected_salary = expected_salary or prefs.get("expected_salary", "$165,000 - $185,000")
        available_start_date = available_start_date or prefs.get("available_start_date", "15/10/2026")
        linkedin_url = linkedin_url or personal.get("linkedin_url", "")
        github_url = github_url or personal.get("github_url", "")

        if not resume_pdf_path:
            resume_pdf_path = docs.get("resume_pdf_path", "")
        if resume_pdf_path and not os.path.isabs(resume_pdf_path):
            repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
            resume_pdf_path = os.path.normpath(os.path.join(repo_root, resume_pdf_path))

        if not resume_pdf_path or not os.path.exists(resume_pdf_path):
            return {
                "success": False,
                "error": f"Resume PDF file does not exist at: {resume_pdf_path}",
                "actions": self.actions_log
            }

        await self.initialize()
        assert self.page is not None

        start_time = datetime.now()
        timestamp_str = start_time.strftime("%Y-%m-%d %H:%M:%S")
        slug_ts = start_time.strftime("%Y%m%d_%H%M%S")

        self.actions_log.append(f"Navigating to: {careers_url}")
        self.detailed_actions.append({
            "step": 0,
            "action": "NAVIGATE",
            "element": "browser",
            "value": careers_url,
            "confidence": 1.0,
            "status": "SUCCESS"
        })

        try:
            await self.page.goto(careers_url, wait_until="networkidle", timeout=45000)
            await asyncio.sleep(1.5)
        except Exception:
            try:
                await self.page.goto(careers_url, wait_until="domcontentloaded", timeout=30000)
            except Exception as e:
                return {
                    "success": False,
                    "error": f"Failed to load careers page: {str(e)}",
                    "actions": self.actions_log
                }

        page_title = await self.page.title()

        # Dismiss cookie banners and remove backdrop if present
        try:
            cookie_btn = await self.page.query_selector('button:has-text("Accept all"), button:has-text("Accept Cookies"), button:has-text("I Agree")')
            if cookie_btn:
                await cookie_btn.click()
                await asyncio.sleep(0.5)
            await self.page.evaluate('''() => {
                const b = document.querySelector('[data-ui="backdrop"]'); if (b) b.remove();
                const c = document.querySelector('[data-ui="cookie-consent"]'); if (c) c.remove();
            }''')
            await asyncio.sleep(0.3)
        except Exception:
            pass

        context_state = {
            "resume_path": os.path.abspath(resume_pdf_path),
            "resume_uploaded": False,
            "email": email,
            "password": password,
            "first_name": first_name,
            "last_name": last_name,
            "full_name": full_name,
            "phone": phone,
            "address": address,
            "city": city,
            "postcode": postcode,
            "country": country,
            "summary": summary,
            "cover_letter": cover_letter,
            "expected_salary": expected_salary,
            "available_start_date": available_start_date,
            "linkedin_url": linkedin_url,
            "github_url": github_url,
            "custom_answers": custom_answers or {},
            "clicked_radios": set(),
            "filled_names": set(),
            "filled_indices": set()
        }

        # Step loop
        for step in range(max_steps):
            await asyncio.sleep(0.5)
            elements = await self.extract_interactive_elements()
            
            # Filter out already filled fields
            unfilled_elements = [
                el for el in elements 
                if el["index"] not in context_state["filled_indices"] 
                and el.get("name") not in context_state["filled_names"]
                and el.get("id") not in context_state["filled_names"]
            ]

            if not unfilled_elements:
                self.actions_log.append(f"Step {step+1}: All detected interactive fields handled.")
                break

            decision = self.decision_engine.predict_action(
                task="Apply for job, fill all personal details, questions, and upload resume",
                page_url=self.page.url,
                elements=unfilled_elements,
                context=context_state
            )

            action = decision.get("action")
            target_idx = decision.get("target_index")
            val = decision.get("value")
            source = decision.get("source", "laya")
            conf = decision.get("confidence", 0.9)

            if action == "DONE":
                self.actions_log.append("Laya determined all form actions are completed.")
                self.detailed_actions.append({
                    "step": step + 1,
                    "action": "DONE",
                    "element": "Form complete",
                    "value": "All inputs filled",
                    "confidence": conf,
                    "status": "COMPLETED"
                })
                break

            if action == "UPLOAD_FILE":
                try:
                    file_input = await self.page.query_selector('input[type="file"]')
                    if file_input:
                        await file_input.set_input_files(context_state["resume_path"])
                        context_state["resume_uploaded"] = True
                        if target_idx is not None:
                            context_state["filled_indices"].add(target_idx)
                        msg = f"Attached resume: {os.path.basename(context_state['resume_path'])}"
                        self.actions_log.append(msg)
                        self.detailed_actions.append({
                            "step": step + 1,
                            "action": "UPLOAD_FILE",
                            "element": 'input[type="file"]',
                            "value": os.path.basename(context_state["resume_path"]),
                            "confidence": conf,
                            "status": "SUCCESS"
                        })
                        await asyncio.sleep(1.5)
                except Exception as e:
                    self.actions_log.append(f"Upload error: {str(e)}")

            elif action == "TYPE_TEXT" and target_idx is not None:
                try:
                    target_el = await self.page.query_selector(f'[data-laya-id="{target_idx}"]')
                    if target_el:
                        el_name = (await target_el.get_attribute("name")) or ""
                        el_id = (await target_el.get_attribute("id")) or ""
                        el_placeholder = (await target_el.get_attribute("placeholder") or "").lower()
                        ident = el_name or el_id or f"#{target_idx}"
                        
                        context_state["filled_indices"].add(target_idx)
                        if el_name: context_state["filled_names"].add(el_name)
                        if el_id: context_state["filled_names"].add(el_id)

                        await target_el.scroll_into_view_if_needed()

                        # Dropdown option select handler (e.g. Workable custom rating questions)
                        if "select an option" in el_placeholder:
                            await target_el.click()
                            await asyncio.sleep(0.5)
                            opt = await self.page.query_selector(f'[role="option"]:has-text("{str(val)}")')
                            if not opt:
                                opt = await self.page.query_selector(f'li:has-text("{str(val)}")')
                            if opt:
                                await opt.click()
                            else:
                                await target_el.fill(str(val))
                                await target_el.press("Enter")
                        else:
                            await target_el.fill(str(val))

                        display_val = "••••••••" if "password" in ident.lower() else str(val)
                        self.actions_log.append(f"Filled '{ident}' with '{display_val[:30]}'")
                        self.detailed_actions.append({
                            "step": step + 1,
                            "action": "TYPE_TEXT",
                            "element": f"<{ident}>",
                            "value": display_val[:50],
                            "confidence": conf,
                            "status": "SUCCESS"
                        })
                        await asyncio.sleep(0.2)
                except Exception as e:
                    self.actions_log.append(f"Fill error at index {target_idx}: {str(e)}")

            elif action == "CLICK" and target_idx is not None:
                try:
                    target_el = await self.page.query_selector(f'[data-laya-id="{target_idx}"]')
                    if target_el:
                        el_text = (await target_el.inner_text()).strip()
                        el_name = (await target_el.get_attribute("name")) or ""
                        el_id = (await target_el.get_attribute("id")) or ""
                        
                        # Radio choice handling
                        if (await target_el.get_attribute("type")) == "radio":
                            context_state["clicked_radios"].add(el_name)
                            if el_name: context_state["filled_names"].add(el_name)
                            context_state["filled_indices"].add(target_idx)
                            
                            click_target = await target_el.evaluate_handle('e => e.closest("[role=radio]") || e.closest("label") || e')
                            await click_target.click()
                            
                            self.actions_log.append(f"Checked radio '{el_name}'")
                            self.detailed_actions.append({
                                "step": step + 1,
                                "action": "CHECK_RADIO",
                                "element": f"radio[name='{el_name}']",
                                "value": str(val),
                                "confidence": conf,
                                "status": "SUCCESS"
                            })
                            await asyncio.sleep(0.3)
                            continue

                        # Check if final submit button and auto_submit is disabled
                        if any(s in el_text.lower() for s in ["submit application", "submit"]) and not auto_submit:
                            self.actions_log.append("Safety stop: Pausing right before final Submit Application.")
                            self.detailed_actions.append({
                                "step": step + 1,
                                "action": "PAUSE_REVIEW",
                                "element": f"Button ('{el_text}')",
                                "value": "Awaiting human final confirmation (auto_submit=False)",
                                "confidence": conf,
                                "status": "PAUSED"
                            })
                            break

                        context_state["filled_indices"].add(target_idx)
                        await target_el.click()
                        self.actions_log.append(f"Clicked '{el_text[:30]}'")
                        self.detailed_actions.append({
                            "step": step + 1,
                            "action": "CLICK",
                            "element": f"Button/Link ('{el_text[:30]}')",
                            "value": "CLICKED",
                            "confidence": conf,
                            "status": "SUCCESS"
                        })
                        await asyncio.sleep(1.0)
                except Exception as e:
                    self.actions_log.append(f"Click error at index {target_idx}: {str(e)}")

        # 4. Save Final Screenshot in Job_Aplications/screenshots/
        screenshots_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "Job_Aplications", "screenshots"))
        os.makedirs(screenshots_dir, exist_ok=True)
        screenshot_filename = f"app_{slug_ts}.png"
        screenshot_path = os.path.join(screenshots_dir, screenshot_filename)
        
        try:
            await self.page.screenshot(path=screenshot_path, full_page=True)
            self.actions_log.append(f"Full-page snapshot saved: {screenshot_path}")
        except Exception:
            try:
                await self.page.screenshot(path=screenshot_path)
            except Exception:
                pass

        # 5. Persist run history into Markdown file
        if not history_md_path:
            history_md_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "Job_Aplications", "ApplicationRuns.md"))

        self._record_run_to_markdown(
            md_path=history_md_path,
            timestamp=timestamp_str,
            careers_url=careers_url,
            page_title=page_title,
            screenshot_path=screenshot_path,
            email=email,
            password=password,
            address=f"{address}, {city}, {postcode}, {country}".strip(", "),
            phone=phone,
            resume_path=resume_pdf_path,
            auto_submit=auto_submit,
            detailed_actions=self.detailed_actions
        )

        return {
            "success": True,
            "careers_url": careers_url,
            "page_title": page_title,
            "resume_uploaded": context_state["resume_uploaded"],
            "screenshot_path": screenshot_path,
            "history_md_path": history_md_path,
            "detailed_actions": self.detailed_actions,
            "actions_summary": self.actions_log
        }

    def _record_run_to_markdown(
        self,
        md_path: str,
        timestamp: str,
        careers_url: str,
        page_title: str,
        screenshot_path: str,
        email: str,
        password: str,
        address: str,
        phone: str,
        resume_path: str,
        auto_submit: bool,
        detailed_actions: List[Dict[str, Any]]
    ):
        """Append application run history to a single consolidated Markdown file."""
        os.makedirs(os.path.dirname(md_path), exist_ok=True)
        
        file_exists = os.path.exists(md_path)
        rel_screenshot = os.path.relpath(screenshot_path, os.path.dirname(md_path)).replace("\\", "/")
        rel_resume = os.path.basename(resume_path)

        display_pwd = "••••••••" if password else "N/A"
        status_badge = "✅ Submitted" if auto_submit else "🟡 Ready for Review / Filled"

        # Construct actions table
        actions_table_rows = []
        for act in detailed_actions:
            actions_table_rows.append(
                f"| {act['step']} | `{act['action']}` | {act['element']} | {act['value']} | {act['confidence']:.2f} | {act['status']} |"
            )
        actions_table = "\n".join(actions_table_rows)

        entry_md = f"""
---

## 📋 [{timestamp}] {page_title}

* **Application Link**: [{careers_url}]({careers_url})
* **Application Status**: {status_badge}
* **Email Address**: `{email}`
* **Password**: `{display_pwd}`
* **Phone Number**: `{phone}`
* **Address**: `{address}`
* **Resume Attached**: `{rel_resume}`
* **Submission Snapshot**:
  ![Application Snapshot]({rel_screenshot})

### 🛠️ Net Actions Taken
| Step | Action | Target Element | Value / Content | Confidence | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
{actions_table}

"""

        if not file_exists:
            header_md = f"""# 🚀 Automated Job Applications Run History

This document consolidates every job application executed by the **Laya Browser Automation Agent**.
Each entry captures direct links, candidate contact parameters, full-page visual snapshots, and the complete audit trail of net actions executed.

---
"""
            with open(md_path, "w", encoding="utf-8") as f:
                f.write(header_md + entry_md)
        else:
            with open(md_path, "a", encoding="utf-8") as f:
                f.write(entry_md)
