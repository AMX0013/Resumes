"""
Standalone Deterministic Job Application Automation Engine
100% Local - Zero LLM / Zero Token Burn.

Reads candidate data from static profile.json.
Takes a list of careers links and executes deterministic form completion:
- Personal & Contact Info
- Street Address & Location
- Work Authorization & Visa Sponsorship
- EEO Demographics (Gender: Male, Veteran: No, Disability: No, Race: Asian)
- Resume PDF upload via Playwright set_input_files
- Custom Question & Skill Dropdown Resolution
- CAPTCHA Detection (Prompts user in headed mode or disbands run)
- Full-page Verification Snapshot
- Net Actions Audit Trail saved into Job_Aplications/ApplicationRuns.md
"""

import os
import sys
import json
import asyncio
import argparse
from datetime import datetime
from typing import Dict, Any, List, Optional
from playwright.async_api import async_playwright, Page, Browser, BrowserContext

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_PROFILE_PATH = os.path.join(os.path.dirname(__file__), "profile.json")
DEFAULT_HISTORY_MD = os.path.join(ROOT_DIR, "Job_Aplications", f"{datetime.now().strftime('%Y-%m-%d')}_ApplicationRuns.md")
SCREENSHOTS_DIR = os.path.join(ROOT_DIR, "Job_Aplications", "screenshots")

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_BROWSER_PROFILE = os.path.join(os.path.dirname(__file__), "chrome_profile")

class DeterministicJobApplier:
    def __init__(
        self,
        profile_path: str = DEFAULT_PROFILE_PATH,
        headless: bool = False,
        profile_dir: Optional[str] = DEFAULT_BROWSER_PROFILE,
        cdp_url: Optional[str] = None
    ):
        self.profile_path = profile_path
        self.headless = headless
        self.profile_dir = profile_dir
        self.cdp_url = cdp_url
        self.profile = self._load_profile(profile_path)
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None
        self.actions_log: List[str] = []
        self.detailed_actions: List[Dict[str, Any]] = []

    def _load_profile(self, path: str) -> Dict[str, Any]:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    async def initialize(self):
        if self.page is not None:
            return
        if not self.playwright:
            self.playwright = await async_playwright().start()
            if self.cdp_url:
                print(f"[+] Connecting to existing Chrome session via CDP: {self.cdp_url}")
                self.browser = await self.playwright.chromium.connect_over_cdp(self.cdp_url)
                self.context = self.browser.contexts[0]
                self.page = await self.context.new_page()
            elif self.profile_dir:
                os.makedirs(self.profile_dir, exist_ok=True)
                print(f"[+] Using persistent browser profile: {self.profile_dir}")
                self.context = await self.playwright.chromium.launch_persistent_context(
                    user_data_dir=self.profile_dir,
                    channel="chrome",
                    headless=self.headless,
                    args=["--start-maximized", "--no-first-run", "--disable-blink-features=AutomationControlled"]
                )
                self.page = self.context.pages[0] if self.context.pages else await self.context.new_page()
            else:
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
        if self.playwright is None:
            return
        if self.cdp_url:
            # Do NOT close browser or context when attached via CDP
            if self.page:
                try: await self.page.close()
                except Exception: pass
            if self.playwright:
                try: await self.playwright.stop()
                except Exception: pass
            self.playwright = None
            self.browser = None
            self.context = None
            self.page = None
            return
        if self.context: await self.context.close()
        if self.browser: await self.browser.close()
        if self.playwright: await self.playwright.stop()
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    async def check_captcha(self) -> bool:
        """Detect blocking interactive CAPTCHAs (reCAPTCHA bframe image grid, Cloudflare interstitial)."""
        assert self.page is not None
        try:
            is_blocked = await self.page.evaluate('''() => {
                // Check for reCAPTCHA interactive challenge popup (bframe)
                const bframe = document.querySelector('iframe[src*="bframe"], iframe[title*="recaptcha challenge"]');
                if (bframe && bframe.offsetWidth > 100 && bframe.offsetHeight > 100 && bframe.offsetParent !== null) return true;

                // Check for Cloudflare interstitial challenge
                const cfChallenge = document.querySelector('#challenge-stage, #cf-challenge-running, #challenge-form');
                if (cfChallenge && cfChallenge.offsetParent !== null) return true;

                // Check for hCaptcha interactive challenge box
                const hframe = document.querySelector('iframe[src*="hcaptcha.com/box"]');
                if (hframe && hframe.offsetWidth > 100 && hframe.offsetHeight > 100) return true;

                return false;
            }''')
            return bool(is_blocked)
        except Exception:
            return False

    async def dismiss_overlays(self):
        """Cleanly dismiss cookie banners and backdrop overlays."""
        assert self.page is not None
        try:
            await self.page.evaluate('''() => {
                const els = document.querySelectorAll('[data-ui="backdrop"], [data-ui="cookie-consent"], #onetrust-banner-sdk, .cookie-banner, [aria-label="Cookie Consent"]');
                els.forEach(e => e.remove());
            }''')
            await asyncio.sleep(0.3)
        except Exception:
            pass

    async def handle_google_signin(self) -> bool:
        """Detects and executes 'Sign in with Google' / 'Continue with Google'."""
        assert self.page is not None
        google_selectors = [
            'button:has-text("Sign in with Google")',
            'button:has-text("Continue with Google")',
            'button:has-text("Log in with Google")',
            'a:has-text("Sign in with Google")',
            'a:has-text("Continue with Google")',
            'a:has-text("Log in with Google")',
            '[data-provider="google"]',
            'div[role="button"]:has-text("Google")',
            'button[aria-label*="Google"]'
        ]

        google_btn = None
        for sel in google_selectors:
            try:
                el = await self.page.query_selector(sel)
                if el and await el.is_visible():
                    google_btn = el
                    break
            except Exception:
                pass

        if not google_btn:
            return False

        print("  [+] Detected Google Sign-In prompt. Authenticating via Google...")
        try:
            popup = None
            try:
                async with self.page.expect_popup(timeout=5000) as popup_info:
                    await google_btn.click()
                popup = await popup_info.value
            except Exception:
                pass

            target = popup if popup else self.page
            await target.wait_for_timeout(3000)

            if "accounts.google.com" in target.url:
                print("  [+] Google account chooser active. Selecting professional account...")
                acc = target.locator(
                    "div[data-email='amudheswaran.professional@gmail.com'], "
                    "div:has-text('amudheswaran.professional@gmail.com'), "
                    "li:has-text('amudheswaran.professional@gmail.com'), "
                    "div[data-identifier*='amudheswaran'], "
                    "div:has-text('amudhes')"
                ).first
                if await acc.is_visible():
                    await acc.click()
                    print("  [✓] Selected amudheswaran.professional@gmail.com Google account!")
                    await target.wait_for_timeout(4000)
                else:
                    first_acc = target.locator("ul li div[role='link'], div[data-identifier]").first
                    if await first_acc.is_visible():
                        await first_acc.click()
                        print("  [✓] Selected primary Google account!")
                        await target.wait_for_timeout(4000)

            await self.page.wait_for_timeout(4000)
            await self.dismiss_overlays()
            return True
        except Exception as e:
            print(f"  [!] Google sign-in attempt notice: {e}")
            return False

    async def apply_to_link(self, url: str, auto_submit: bool = False, record_markdown: bool = True) -> Dict[str, Any]:
        """Process a single application link deterministically."""
        self.actions_log = []
        self.detailed_actions = []
        
        await self.initialize()
        assert self.page is not None

        start_time = datetime.now()
        timestamp_str = start_time.strftime("%Y-%m-%d %H:%M:%S")
        slug_ts = start_time.strftime("%Y%m%d_%H%M%S")

        print(f"\n[+] Navigating to: {url}")
        self.detailed_actions.append({
            "step": 0, "action": "NAVIGATE", "element": "Browser", "value": url, "status": "SUCCESS"
        })

        try:
            await self.page.goto(url, wait_until="networkidle", timeout=45000)
        except Exception:
            try:
                await self.page.goto(url, wait_until="domcontentloaded", timeout=30000)
            except Exception as e:
                return {"success": False, "url": url, "error": f"Failed to load: {e}"}

        page_title = await self.page.title()
        await self.dismiss_overlays()

        # Check for Google Sign-In button first
        did_google_auth = await self.handle_google_signin()
        if did_google_auth:
            await self.dismiss_overlays()

        # Check for login walls (e.g. Work at a Startup / YC login)
        is_login_wall = await self.page.evaluate('''() => {
            const u = location.href.toLowerCase();
            if (u.includes('account.ycombinator.com') || u.includes('/login') || u.includes('/signin')) return true;
            const t = document.body ? document.body.innerText.toLowerCase() : '';
            return (t.includes('log in to continue') || t.includes('log in with y combinator') || t.includes('sign in to apply')) && document.querySelectorAll('input:not([type="hidden"])').length <= 1;
        }''')
        if is_login_wall:
            # Try Google Sign-in again if on login wall
            if await self.handle_google_signin():
                is_login_wall = False
            else:
                print(f"  [x] Login wall detected on {url}")
                return {"success": False, "url": url, "error": "Login Wall / Authentication Required (e.g. Work at a Startup / YC account login)"}

        # Check if page is a job description page requiring click on "Apply for this Job"
        visible_inputs = await self.page.query_selector_all('input[type="text"], input[type="email"], input[type="file"]')
        if not visible_inputs:
            apply_entry = await self.page.query_selector('a:has-text("Apply for this Job"), button:has-text("Apply for this Job"), a:has-text("Apply for this job"), button:has-text("Apply for this job"), a:has-text("Apply Now"), button:has-text("Apply Now"), a:has-text("Apply"), button:has-text("Apply")')
            if apply_entry:
                print("  [+] Clicking Apply entry button to reveal application form...")
                try:
                    await apply_entry.scroll_into_view_if_needed()
                    await apply_entry.click()
                    await asyncio.sleep(2.5)
                    await self.dismiss_overlays()
                except Exception:
                    pass

        # Check for CAPTCHA (non-blocking, fully autonomous)
        if await self.check_captcha():
            print(f"\n[!] CAPTCHA Detected on {url} - waiting 5s for potential auto-resolution...")
            await asyncio.sleep(5)
            if await self.check_captcha():
                print(f"  [!] Active CAPTCHA challenge remaining. Skipping to maintain autonomous velocity.")
                return {"success": False, "url": url, "error": "Disbanded: CAPTCHA encountered"}
            else:
                print("  [✓] CAPTCHA auto-resolved!")

        # Resolve Resume File
        resume_rel = self.profile.get("documents", {}).get("resume_pdf", "")
        resume_abs = os.path.normpath(os.path.join(ROOT_DIR, resume_rel)) if not os.path.isabs(resume_rel) else resume_rel
        resume_uploaded = False

        if os.path.exists(resume_abs):
            file_input = await self.page.query_selector('input[type="file"]')
            if file_input:
                try:
                    await file_input.set_input_files(resume_abs)
                    resume_uploaded = True
                    print(f"  [✓] Uploaded Resume: {os.path.basename(resume_abs)}")
                    self.detailed_actions.append({
                        "step": len(self.detailed_actions), "action": "UPLOAD_FILE",
                        "element": 'input[type="file"]', "value": os.path.basename(resume_abs), "status": "SUCCESS"
                    })
                    await asyncio.sleep(1.5)
                except Exception as e:
                    print(f"  [x] File upload error: {e}")

        # Deterministic Field Filling Iterations
        await self._fill_deterministic_fields(url)

        # Check if any form fields or resume were actually interacted with
        if len(self.detailed_actions) <= 1:
            print(f"  [x] No application form detected on {url}")
            return {
                "success": False,
                "url": url,
                "error": "No application form found on page (posting may be closed, redirected to directory, or requires external login)"
            }

        # Final Snapshot
        os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
        screenshot_filename = f"run_{slug_ts}.png"
        screenshot_path = os.path.join(SCREENSHOTS_DIR, screenshot_filename)
        
        try:
            await self.page.screenshot(path=screenshot_path, full_page=True)
        except Exception:
            try: await self.page.screenshot(path=screenshot_path)
            except Exception: pass

        # Submission & Verification Decision
        final_status = "READY_FOR_REVIEW"
        failure_reason = ""
        is_success = False

        if auto_submit:
            submit_btn = await self.page.query_selector(
                'button[type="submit"], input[type="submit"], button:has-text("Submit application"), button:has-text("Submit Application"), button:has-text("Submit"), button:has-text("Apply now")'
            )
            if submit_btn:
                try:
                    await self.dismiss_overlays()
                    await submit_btn.scroll_into_view_if_needed()
                    await submit_btn.click()
                    print("  [+] Clicked Submit button. Auditing post-submit DOM state...")
                    
                    # Wait for form response
                    await asyncio.sleep(4.0)

                    # Post-submission DOM audit
                    audit_res = await self.page.evaluate('''() => {
                        // 1. Error checks
                        const errorEls = document.querySelectorAll(
                            '.field-error, .has-error, .error, [aria-invalid="true"], .error-message, .validation-error, [data-error]'
                        );
                        const errors = [];
                        for (const el of errorEls) {
                            if (el.offsetParent !== null) {
                                const t = el.innerText ? el.innerText.trim() : '';
                                if (t && t.length < 150) errors.push(t);
                            }
                        }
                        const reqErrors = Array.from(document.querySelectorAll('*')).filter(
                            e => e.children.length === 0 && e.offsetParent !== null && /required|please fill|please select/i.test(e.innerText)
                        ).map(e => e.innerText.trim());

                        // 2. Confirmation checks
                        const url = window.location.href.toLowerCase();
                        const isConfirmUrl = url.includes('/confirmation') || url.includes('/thank') || url.includes('/applied') || url.includes('/success');
                        const bodyText = document.body ? document.body.innerText.toLowerCase() : '';
                        const confirmPhrases = [
                            'thank you for applying', 'application received', 'we received your application',
                            'we have received your application', 'your application has been submitted',
                            'application submitted', 'thanks for applying'
                        ];
                        const isConfirmText = confirmPhrases.some(p => bodyText.includes(p));

                        return {
                            hasErrors: errors.length > 0 || reqErrors.length > 0,
                            errors: [...new Set([...errors, ...reqErrors])].slice(0, 5),
                            isConfirmed: isConfirmUrl || isConfirmText,
                            currentUrl: window.location.href
                        };
                    }''')

                    if audit_res.get("hasErrors"):
                        err_list = audit_res.get("errors", [])
                        failure_reason = f"Blocked by validation errors: {'; '.join(err_list)}"
                        final_status = f"FAILED_VALIDATION"
                        post_sub_path = os.path.join(SCREENSHOTS_DIR, f"failure_{slug_ts}.png")
                        try:
                            await self.page.screenshot(path=post_sub_path, full_page=True)
                            screenshot_path = post_sub_path
                        except Exception:
                            pass
                        print(f"  [x] FAILED VALIDATION: {failure_reason}")
                        self.detailed_actions.append({
                            "step": len(self.detailed_actions), "action": "SUBMIT_FAILED",
                            "element": "Submit Button", "value": failure_reason, "status": "FAILED_VALIDATION"
                        })
                    elif audit_res.get("isConfirmed"):
                        final_status = "SUBMITTED (Pending Email Verification)"
                        is_success = True
                        post_sub_path = os.path.join(SCREENSHOTS_DIR, f"submitted_{slug_ts}.png")
                        try:
                            await self.page.screenshot(path=post_sub_path, full_page=True)
                            screenshot_path = post_sub_path
                        except Exception:
                            pass
                        print("  [✓] Verified form submission! Confirmation DOM / URL confirmed.")
                        self.detailed_actions.append({
                            "step": len(self.detailed_actions), "action": "SUBMIT_VERIFIED",
                            "element": "Confirmation Page", "value": "SUBMITTED (Pending Email)", "status": "SUCCESS"
                        })
                    else:
                        post_sub_path = os.path.join(SCREENSHOTS_DIR, f"unverified_{slug_ts}.png")
                        try:
                            await self.page.screenshot(path=post_sub_path, full_page=True)
                            screenshot_path = post_sub_path
                        except Exception:
                            pass
                        final_status = "SUBMISSION_UNVERIFIED"
                        failure_reason = "Submit clicked but no confirmation DOM or redirect detected"
                        print(f"  [!] {failure_reason}")
                        self.detailed_actions.append({
                            "step": len(self.detailed_actions), "action": "SUBMIT_UNVERIFIED",
                            "element": "Submit Button", "value": failure_reason, "status": "UNVERIFIED"
                        })
                except Exception as e:
                    print(f"  [x] Submit execution error: {e}")
                    final_status = "FAILED_SUBMISSION"
                    failure_reason = str(e)
            else:
                final_status = "FAILED_NO_SUBMIT_BUTTON"
                failure_reason = "No submit button found on page"
        else:
            print("  [⏸] Application filled & paused on review step (auto_submit=False).")
            final_status = "READY_FOR_REVIEW"
            self.detailed_actions.append({
                "step": len(self.detailed_actions), "action": "PAUSE_REVIEW",
                "element": "Submit Button", "value": "Awaiting final human confirmation", "status": "PAUSED"
            })

        # Append to Run History Markdown
        if record_markdown:
            self._record_to_markdown(
                md_path=DEFAULT_HISTORY_MD,
                timestamp=timestamp_str,
                careers_url=url,
                page_title=page_title,
                screenshot_path=screenshot_path,
                resume_name=os.path.basename(resume_abs),
                status=final_status,
                failure_reason=failure_reason
            )

        return {
            "success": is_success,
            "status": final_status,
            "error": failure_reason if not is_success else None,
            "url": url,
            "page_title": page_title,
            "resume_uploaded": resume_uploaded,
            "screenshot_path": screenshot_path,
            "actions": self.detailed_actions,
            "detailed_actions": self.detailed_actions
        }

    async def _fill_deterministic_fields(self, page_url: str):
        """Scans page inputs, radios, selects and deterministically injects matching profile values."""
        assert self.page is not None

        personal = self.profile.get("personal", {})
        work_auth = self.profile.get("work_authorization", {})
        eeo = self.profile.get("eeo_demographics", {})
        prefs = self.profile.get("preferences", {})
        docs = self.profile.get("documents", {})
        skills = self.profile.get("skill_ratings", {})

        # 1. Fill Standard Text Inputs and Textareas FIRST
        inputs = await self.page.query_selector_all('input[type="text"]:not([role="combobox"]), input[type="email"], input[type="tel"], input[type="number"], input:not([type]):not([role="combobox"]), textarea')
        for inp in inputs:
            if not await inp.is_visible():
                continue

            # Skip inputs that belong to comboboxes, custom selects, or dropdowns
            is_combo = await inp.evaluate('''el => {
                return el.getAttribute('role') === 'combobox' || 
                       el.closest('[role="combobox"], .select__container, .select__control, .select__input, .select-shell') !== null;
            }''')
            if is_combo:
                continue

            # Extract surrounding context (label, placeholder, name, id, aria-label)
            context_text = await inp.evaluate('''el => {
                let txt = (el.name || '') + ' ' + (el.id || '') + ' ' + (el.placeholder || '') + ' ' + (el.getAttribute('aria-label') || '');
                const label = el.closest('label') || document.querySelector(`label[for="${el.id}"]`);
                if (label) txt += ' ' + label.innerText;
                const fieldset = el.closest('fieldset, [data-ui="form-field"]');
                if (fieldset) txt += ' ' + fieldset.innerText;
                return txt.replace(/\\s+/g, ' ').toLowerCase();
            }''')

            val_to_type = None

            # Standard Field Matching
            if any(k in context_text for k in ["full name", "your name", "_systemfield_name", "candidate_name"]) or context_text.strip() == "name":
                val_to_type = personal.get("full_name")
            elif any(k in context_text for k in ["first name", "firstname", "first_name", "fname"]):
                val_to_type = personal.get("first_name")
            elif any(k in context_text for k in ["last name", "lastname", "last_name", "lname"]):
                val_to_type = personal.get("last_name")
            elif any(k in context_text for k in ["email", "e-mail"]):
                val_to_type = personal.get("email")
            elif any(k in context_text for k in ["phone", "mobile", "cell", "telephone"]):
                val_to_type = personal.get("phone")
            elif any(k in context_text for k in ["street", "address"]) and "email" not in context_text:
                val_to_type = personal.get("address_line1")
            elif "city" in context_text:
                val_to_type = personal.get("city")
            elif any(k in context_text for k in ["zip", "postal", "postcode"]):
                val_to_type = personal.get("zip_code")
            elif "country" in context_text:
                val_to_type = personal.get("country")
            elif any(k in context_text for k in ["salary", "compensation", "ca_13006"]):
                # Handle masked numeric fields
                val_to_type = prefs.get("salary_numeric", "170000")
            elif any(k in context_text for k in ["years of experience", "years working", "how many years", "years", "experience"]) or await inp.get_attribute("type") == "number":
                val_to_type = "6"
            elif any(k in context_text for k in ["start date", "available to start", "earliest start", "ca_13007"]):
                val_to_type = prefs.get("available_start_date_dmy", "15/10/2026")
            elif any(k in context_text for k in ["commute", "relocate", "relocation", "santa monica", "hybrid", "in-office", "office", "days per week", "qa_12429152"]):
                val_to_type = prefs.get("commute_willingness")
            elif any(k in context_text for k in ["summary", "profile summary", "about you"]):
                val_to_type = docs.get("summary")
            elif any(k in context_text for k in ["cover letter", "cover_letter", "letter"]):
                val_to_type = docs.get("cover_letter")
            elif "linkedin" in context_text:
                val_to_type = personal.get("linkedin")
            elif "github" in context_text:
                val_to_type = personal.get("github")
            elif any(k in context_text for k in ["website", "portfolio", "blog"]):
                val_to_type = personal.get("portfolio")

            if not val_to_type:
                # User constraint: If any mandatory/required field comes up, write professional summary
                is_mandatory = await inp.evaluate('''el => {
                    if (el.closest('[role="combobox"], .select__container, .select__control, .select__input')) return false;
                    if (el.value && el.value.trim().length > 0) return false;
                    if (el.required || el.getAttribute('aria-required') === 'true') return true;
                    const label = el.closest('label') || document.querySelector(`label[for="${el.id}"]`);
                    if (label && (label.innerText.includes('*') || /required/i.test(label.innerText))) return true;
                    const wrapper = el.closest('.field, [data-ui="form-field"], .form-group, fieldset');
                    if (wrapper) {
                        const lbl = wrapper.querySelector('label, legend, .label, [id*="label"]');
                        if (lbl && (lbl.innerText.includes('*') || /required/i.test(lbl.innerText))) return true;
                    }
                    const ariaLabelledBy = el.getAttribute('aria-labelledby');
                    if (ariaLabelledBy) {
                        const lblEl = document.getElementById(ariaLabelledBy);
                        if (lblEl && (lblEl.innerText.includes('*') || /required/i.test(lblEl.innerText))) return true;
                    }
                    return false;
                }''')
                if is_mandatory:
                    val_to_type = docs.get("summary")
                    print(f"  [✓] Mandatory field detected without specific rule. Populating professional summary: {context_text[:30]}")

            if val_to_type:
                try:
                    await inp.scroll_into_view_if_needed()
                    await inp.fill(str(val_to_type))
                    # Trigger React input and change events so controlled components update
                    await inp.evaluate('''el => {
                        el.dispatchEvent(new Event('input', { bubbles: true }));
                        el.dispatchEvent(new Event('change', { bubbles: true }));
                        el.dispatchEvent(new Event('blur', { bubbles: true }));
                    }''')
                    self.detailed_actions.append({
                        "step": len(self.detailed_actions), "action": "TYPE_TEXT",
                        "element": context_text[:30], "value": str(val_to_type)[:40], "status": "SUCCESS"
                    })
                    print(f"  [✓] Filled: {context_text[:25]} -> {str(val_to_type)[:30]}")
                    await asyncio.sleep(0.15)
                except Exception as e:
                    print(f"  [!] Fill text notice: {e}")

        # 2. Comboboxes & Custom Dropdowns (Greenhouse, Workable, Ashby custom pickers)
        combos = await self.page.query_selector_all('input[role="combobox"], [role="combobox"] input, div.select__input input')
        for c in combos:
            if not await c.is_visible():
                continue
            c_id = await c.get_attribute("id") or ""
            if "13018" in c_id: # Optional salutation
                continue
            
            # Extract rich surrounding context (label, legend, container text)
            combo_context = await c.evaluate('''el => {
                let txt = (el.name || '') + ' ' + (el.id || '') + ' ' + (el.getAttribute('aria-label') || '') + ' ' + (el.placeholder || '');
                const wrapper = el.closest('.field-wrapper, .field, .select__container, .form-group, [data-ui="form-field"]') || el.parentElement;
                if (wrapper) {
                    const label = wrapper.querySelector('label, legend, .select__placeholder, [id*="label"]');
                    if (label) txt += ' ' + label.innerText;
                    else txt += ' ' + wrapper.innerText;
                }
                return txt.replace(/\\s+/g, ' ').toLowerCase();
            }''')

            # Determine appropriate value to pick based on question context
            target_choice = None
            if any(k in combo_context for k in ["sponsorship", "visa"]):
                if "without" in combo_context:
                    target_choice = "No"
                else:
                    target_choice = "Yes"
            elif any(k in combo_context for k in ["authorized", "legally authorized", "authorization"]):
                if "without" in combo_context:
                    target_choice = "No"
                else:
                    target_choice = "Yes"
            elif "gender" in combo_context:
                target_choice = "Male"
            elif any(k in combo_context for k in ["veteran", "military"]):
                target_choice = "No"
            elif "disability" in combo_context:
                target_choice = "No"
            elif any(k in combo_context for k in ["hispanic", "latino"]):
                target_choice = "No"
            elif any(k in combo_context for k in ["race", "ethnicity"]):
                target_choice = "Asian"
            elif any(k in combo_context for k in ["education", "degree"]):
                target_choice = "Master"
            elif any(k in combo_context for k in ["location", "city", "candidate-location"]):
                target_choice = "San Jose, CA"
            elif any(k in combo_context for k in ["discipline", "major", "field of study"]):
                target_choice = "Computer Science"
            elif any(k in combo_context for k in ["school", "university", "college"]):
                target_choice = "State University of New York at Buffalo"
            elif any(k in combo_context for k in ["bay area", "based in", "located in"]):
                target_choice = "Yes"
            elif any(k in combo_context for k in ["commute", "relocate", "relocation", "santa monica", "hybrid", "in-office", "in person", "in-person", "office", "days per week", "times a week"]):
                target_choice = "Yes"
            elif any(k in combo_context for k in ["level", "experience", "proficiency", "rating", "skill"]):
                target_choice = skills.get("default_option_keyword", "Advanced")

            if target_choice:
                try:
                    await self.dismiss_overlays()
                    await c.scroll_into_view_if_needed()
                    await c.click()
                    await asyncio.sleep(0.2)
                    await c.fill("")
                    await c.type(target_choice, delay=15)
                    await asyncio.sleep(0.5)
                    opt = await self.page.query_selector(
                        f'.select__menu div[class*="option"]:has-text("{target_choice}"), '
                        f'div[class*="menu"] div[class*="option"]:has-text("{target_choice}"), '
                        f'[role="option"]:has-text("{target_choice}"), '
                        f'.select__menu .select__option:has-text("{target_choice}"), '
                        f'div.select__option:has-text("{target_choice}"), '
                        f'li:has-text("{target_choice}")'
                    )
                    if not opt and target_choice == "No":
                        # Veteran often uses 'I am not a protected veteran'
                        opt = await self.page.query_selector(
                            '.select__menu div[class*="option"]:has-text("not a protected veteran"), '
                            '[role="option"]:has-text("not a protected veteran"), '
                            '.select__menu div[class*="option"]:has-text("not"), '
                            '[role="option"]:has-text("not"), '
                            '.select__menu div[class*="option"]:has-text("No"), '
                            '[role="option"]:has-text("No")'
                        )
                    if not opt and target_choice == "San Jose, CA":
                        # Greenhouse locations often list major hubs like San Francisco, CA
                        await c.fill("")
                        await c.type("San Francisco, CA", delay=15)
                        await asyncio.sleep(0.4)
                        opt = await self.page.query_selector(
                            '.select__menu div[class*="option"]:has-text("San Francisco"), '
                            '[role="option"]:has-text("San Francisco")'
                        )
                        if opt:
                            target_choice = "San Francisco, CA"

                    if opt and await opt.is_visible():
                        await opt.click()
                    else:
                        menu_opt = await self.page.query_selector(
                            '.select__menu div[class*="option"], '
                            'div[class*="menu"] div[class*="option"], '
                            '.select__menu .select__option, div.select__option'
                        )
                        if menu_opt and await menu_opt.is_visible():
                            await menu_opt.click()
                        else:
                            await c.press("Tab")
                    print(f"  [✓] Selected Combobox Option: {combo_context[:30]} -> {target_choice}")
                    self.detailed_actions.append({
                        "step": len(self.detailed_actions), "action": "SELECT_COMBOBOX",
                        "element": combo_context[:35], "value": target_choice, "status": "SUCCESS"
                    })
                    await asyncio.sleep(0.2)
                except Exception as e:
                    print(f"  [!] Combobox selection notice: {e}")

        # 3. Radio Groups and Checkboxes (Work Authorization, EEO, Declarations, Multiple Choice)
        radios = await self.page.query_selector_all('input[type="radio"], input[type="checkbox"]')
        handled_groups = set()

        for r in radios:
            r_name = await r.get_attribute("name") or ""
            if r_name in handled_groups:
                continue

            r_val = (await r.get_attribute("value") or "").lower()
            group_context = await r.evaluate('''el => {
                let p = el.parentElement;
                while (p && p.tagName !== 'BODY' && p.tagName !== 'FORM') {
                    const txt = p.innerText ? p.innerText.replace(/\\s+/g, ' ').toLowerCase() : '';
                    if (txt.length > 15 && !txt.startsWith('yes') && !txt.startsWith('no')) {
                        return txt;
                    }
                    p = p.parentElement;
                }
                return '';
            }''')

            target_to_click = None

            # Visa / Sponsorship
            if any(k in group_context for k in ["sponsorship", "visa"]):
                # "authorized without sponsorship?" -> NO
                if "without" in group_context:
                    if r_val in ["false", "no"]: target_to_click = r
                # "require sponsorship?" -> YES
                elif any(k in group_context for k in ["require", "need", "future"]):
                    if r_val in ["true", "yes"]: target_to_click = r

            # EEO: Gender (Male)
            elif "gender" in group_context:
                if any(k in r_val for k in ["male", "man"]) and "female" not in r_val:
                    target_to_click = r

            # EEO: Veteran (Not a veteran)
            elif any(k in group_context for k in ["veteran", "military"]):
                if any(k in r_val for k in ["not a", "no", "non-veteran"]):
                    target_to_click = r

            # EEO: Disability (No)
            elif "disability" in group_context:
                if any(k in r_val for k in ["no", "do not have"]):
                    target_to_click = r

            # Truth Certification: YES
            elif any(k in group_context for k in ["true", "correct", "certify", "confirm", "ca_13009"]):
                if r_val in ["true", "yes"]: target_to_click = r

            # Document verification / eligibility: YES
            elif any(k in group_context for k in ["document", "eligibility", "ca_13050"]):
                if r_val in ["163138", "true", "yes"]: target_to_click = r

            if target_to_click:
                handled_groups.add(r_name)
                try:
                    await self.dismiss_overlays()
                    click_el = await target_to_click.evaluate_handle('e => e.closest("[role=radio]") || e.closest("label") || e')
                    await click_el.click()
                    print(f"  [✓] Selected Choice: {r_name} -> {r_val}")
                    self.detailed_actions.append({
                        "step": len(self.detailed_actions), "action": "CHECK_RADIO",
                        "element": r_name, "value": r_val, "status": "SUCCESS"
                    })
                    await asyncio.sleep(0.2)
                except Exception:
                    pass

        # 3. Native <select> elements (Greenhouse, Lever, Workday, etc.)
        selects = await self.page.query_selector_all('select')
        for sel in selects:
            if not await sel.is_visible():
                continue
            sel_context = await sel.evaluate('''el => {
                let txt = (el.name || '') + ' ' + (el.id || '') + ' ' + (el.getAttribute('aria-label') || '');
                const label = el.closest('label') || document.querySelector(`label[for="${el.id}"]`);
                if (label) txt += ' ' + label.innerText;
                const fieldset = el.closest('fieldset, [data-ui="form-field"]');
                if (fieldset) txt += ' ' + fieldset.innerText;
                return txt.replace(/\\s+/g, ' ').toLowerCase();
            }''')

            options = await sel.query_selector_all('option')
            opt_texts = []
            for o in options:
                t = (await o.inner_text()).strip()
                v = await o.get_attribute("value") or ""
                opt_texts.append((t, v))

            target_val = None
            if "gender" in sel_context:
                target_val = next((v for t, v in opt_texts if t.lower() == "male"), None)
            elif any(k in sel_context for k in ["veteran", "military"]):
                target_val = next((v for t, v in opt_texts if any(k in t.lower() for k in ["not a protected", "not a veteran", "no"])), None)
            elif "disability" in sel_context:
                target_val = next((v for t, v in opt_texts if any(k in t.lower() for k in ["no, i don't", "no, i do not", "no disability", "no"])), None)
            elif any(k in sel_context for k in ["sponsorship", "visa"]):
                if "without" in sel_context:
                    target_val = next((v for t, v in opt_texts if t.lower() in ["no", "false"]), None)
                else:
                    target_val = next((v for t, v in opt_texts if t.lower() in ["yes", "true"]), None)
            elif any(k in sel_context for k in ["race", "ethnicity"]):
                target_val = next((v for t, v in opt_texts if "asian" in t.lower()), None)
            elif "country" in sel_context:
                target_val = next((v for t, v in opt_texts if any(k in t.lower() for k in ["united states", "usa", "us"])), None)
            elif "state" in sel_context:
                target_val = next((v for t, v in opt_texts if t.lower() in ["ny", "new york"]), None)
            elif any(k in sel_context for k in ["hear", "source", "referral"]):
                target_val = next((v for t, v in opt_texts if "linkedin" in t.lower()), None)

            if target_val:
                try:
                    await sel.select_option(value=target_val)
                    self.detailed_actions.append({
                        "step": len(self.detailed_actions), "action": "SELECT_DROPDOWN",
                        "element": sel_context[:30], "value": target_val, "status": "SUCCESS"
                    })
                    print(f"  [✓] Selected Dropdown: {sel_context[:25]} -> {target_val}")
                    await asyncio.sleep(0.2)
                except Exception:
                    pass

        # 4. Checkboxes (Certifications, Agreements, Declarations, Consent)
        checkboxes = await self.page.query_selector_all('input[type="checkbox"]')
        for cb in checkboxes:
            if not await cb.is_visible():
                continue
            cb_context = await cb.evaluate('''el => {
                let txt = (el.name || '') + ' ' + (el.id || '') + ' ' + (el.getAttribute('aria-label') || '');
                const label = el.closest('label') || document.querySelector(`label[for="${el.id}"]`);
                if (label) txt += ' ' + label.innerText;
                const fieldset = el.closest('fieldset, [data-ui="form-field"]');
                if (fieldset) txt += ' ' + fieldset.innerText;
                return txt.replace(/\\s+/g, ' ').toLowerCase();
            }''')

            is_required = await cb.evaluate('el => el.required || el.getAttribute("aria-required") === "true"')
            matches_consent = any(k in cb_context for k in [
                "certif", "truth", "agree", "consent", "terms", "policy", "acknowledge", "correct",
                "accurate", "privacy", "authorize", "declaration", "data", "processing", "notice", "communications"
            ])

            if matches_consent or is_required:
                try:
                    is_checked = await cb.is_checked()
                    if not is_checked:
                        click_target = await cb.evaluate_handle('e => e.closest("label") || e')
                        await click_target.click()
                        self.detailed_actions.append({
                            "step": len(self.detailed_actions), "action": "CHECK_BOX",
                            "element": cb_context[:30], "value": "CHECKED", "status": "SUCCESS"
                        })
                        print(f"  [✓] Auto-Accepted Consent: {cb_context[:30]}")
                        await asyncio.sleep(0.2)
                except Exception:
                    pass

        # 5. Password Fields (Account creation / Login flows)
        passwords = await self.page.query_selector_all('input[type="password"]')
        pwd_val = self.profile.get("credentials", {}).get("default_password", "")
        if pwd_val:
            for p in passwords:
                if await p.is_visible():
                    try:
                        await p.fill(pwd_val)
                        self.detailed_actions.append({
                            "step": len(self.detailed_actions), "action": "TYPE_PASSWORD",
                            "element": "Password Field", "value": "••••••••", "status": "SUCCESS"
                        })
                        print("  [✓] Entered Password into form")
                        await asyncio.sleep(0.2)
                    except Exception:
                        pass

        # 6. Final Mandatory Cleanup Pass:
        # User constraint: If any mandatory field comes up, write professional summary instead
        empty_reqs = await self.page.query_selector_all('input[type="text"], textarea')
        for req_el in empty_reqs:
            if not await req_el.is_visible():
                continue
            needs_fill = await req_el.evaluate('''el => {
                if (el.value && el.value.trim().length > 0) return false;
                if (el.closest('[role="combobox"], .select__container, .select__control, .select__input')) return false;
                const wrapper = el.closest('.field, [data-ui="form-field"], .form-group, fieldset');
                if (wrapper) {
                    const lbl = wrapper.querySelector('label, [id*="label"]');
                    if (lbl && (lbl.innerText.includes('*') || /required/i.test(lbl.innerText))) return true;
                }
                const ariaLabelledBy = el.getAttribute('aria-labelledby');
                if (ariaLabelledBy) {
                    const lblEl = document.getElementById(ariaLabelledBy);
                    if (lblEl && (lblEl.innerText.includes('*') || /required/i.test(lblEl.innerText))) return true;
                }
                return el.required || el.getAttribute('aria-required') === 'true';
            }''')
            if needs_fill:
                print("  [✓] Final pass: filling empty mandatory field with professional summary")
                await req_el.fill(docs.get("summary"))
                await req_el.evaluate('''el => {
                    el.dispatchEvent(new Event('input', { bubbles: true }));
                    el.dispatchEvent(new Event('change', { bubbles: true }));
                    el.dispatchEvent(new Event('blur', { bubbles: true }));
                }''')
                self.detailed_actions.append({
                    "step": len(self.detailed_actions), "action": "TYPE_TEXT",
                    "element": "Mandatory Custom Field", "value": docs.get("summary")[:40], "status": "SUCCESS"
                })

    def _record_to_markdown(
        self,
        md_path: str,
        timestamp: str,
        careers_url: str,
        page_title: str,
        screenshot_path: str,
        resume_name: str,
        status: str,
        failure_reason: str = ""
    ):
        """Append run record to ApplicationRuns.md with relative image paths."""
        os.makedirs(os.path.dirname(md_path), exist_ok=True)
        rel_screenshot = os.path.relpath(screenshot_path, os.path.dirname(md_path)).replace("\\", "/")
        personal = self.profile.get("personal", {})

        action_rows = "\n".join([
            f"| {a.get('step', i+1)} | `{a.get('action', 'N/A')}` | {a.get('element', 'N/A')} | `{a.get('value', '')}` | {a.get('status', 'OK')} |"
            for i, a in enumerate(self.detailed_actions)
        ])

        reason_block = f"\n* **Failure Detail**: `{failure_reason}`" if failure_reason else ""

        entry = f"""
---

## 📋 [{timestamp}] {page_title}

* **Application Link**: [{careers_url}]({careers_url})
* **Application Status**: `{status}`{reason_block}
* **Email Address**: `{personal.get('email')}`
* **Password**: `••••••••`
* **Phone Number**: `{personal.get('phone')}`
* **Address**: `{personal.get('address_line1')}, {personal.get('city')}, {personal.get('state')} {personal.get('zip_code')}, {personal.get('country')}`
* **Resume Attached**: `{resume_name}`
* **Verification Snapshot**:
  ![Application Snapshot]({rel_screenshot})

### 🛠️ Net Actions Taken
| Step | Action | Target Element | Value / Description | Status |
| :--- | :--- | :--- | :--- | :--- |
{action_rows}

"""
        if not os.path.exists(md_path):
            header = "# 🚀 Automated Job Applications Run History\n\nDeterministic application audit log. 100% local execution.\n"
            with open(md_path, "w", encoding="utf-8") as f: f.write(header + entry)
        else:
            with open(md_path, "a", encoding="utf-8") as f: f.write(entry)


async def main():
    parser = argparse.ArgumentParser(description="Deterministic Zero-LLM Job Application Engine")
    parser.add_argument("--url", type=str, help="Single careers URL to apply to")
    parser.add_argument("--links", type=str, default="links.txt", help="Path to text file containing links (one per line)")
    parser.add_argument("--profile", type=str, default=DEFAULT_PROFILE_PATH, help="Path to profile.json")
    parser.add_argument("--dry-run", action="store_true", help="Pause on review step without submitting (default is full auto-submit)")
    parser.add_argument("--headless", action="store_true", help="Run browser in headless mode (default False: visible window)")
    args = parser.parse_args()

    should_submit = not args.dry_run

    # Resolve links
    links = []
    if args.url:
        links.append(args.url.strip())
    else:
        candidate_paths = [
            args.links,
            os.path.join(os.path.dirname(__file__), args.links),
            os.path.join(ROOT_DIR, args.links),
            os.path.join(ROOT_DIR, "scripts", "auto_apply", "links.txt")
        ]
        found_path = next((p for p in candidate_paths if os.path.exists(p)), None)
        if found_path:
            with open(found_path, "r", encoding="utf-8") as f:
                links = [line.strip() for line in f if line.strip() and not line.startswith("#")]
        else:
            # Fallback default link if no file found
            links = ["https://apply.workable.com/connexity/j/67DB292439/apply/"]

    print("==================================================================")
    print(" 🚀 Standalone Deterministic Job Applier (Zero LLM / Zero Tokens)")
    print(f" Loaded {len(links)} application target(s)")
    print(f" Profile: {args.profile}")
    print(f" Auto-Submit: {should_submit}")
    print("==================================================================")

    applier = DeterministicJobApplier(profile_path=args.profile, headless=args.headless)
    try:
        for idx, link in enumerate(links, 1):
            print(f"\n[{idx}/{len(links)}] Processing: {link}")
            result = await applier.apply_to_link(link, auto_submit=should_submit)
            print(f"Result for {link}: {'SUCCESS' if result.get('success') else 'FAILED'}")
            if result.get("screenshot_path"):
                print(f"Snapshot saved: {result['screenshot_path']}")
    finally:
        await applier.close()
        print("\n[✓] All target links processed. Audit log updated in ApplicationRuns.md")

if __name__ == "__main__":
    asyncio.run(main())
