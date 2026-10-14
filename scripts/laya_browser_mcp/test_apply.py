"""
End-to-End Test for Laya Browser Job Application Agent
Creates a local mock careers portal and tests:
1. Navigation & DOM extraction
2. Resume PDF upload via set_input_files
3. Email & password credential entry
4. Form population
5. Confirmation snapshot
"""

import os
import sys
import asyncio

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from browser_agent import LayaJobApplicationAgent

async def run_test():
    # 1. Create a mock careers application HTML page
    test_html_path = os.path.abspath("test_careers_portal.html")
    with open(test_html_path, "w", encoding="utf-8") as f:
        f.write("""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Acme Corp Careers - Senior AI Engineer</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; background: #f9f9f9; }
                .form-box { background: white; padding: 25px; border-radius: 8px; max-width: 600px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
                .field { margin-bottom: 15px; }
                label { display: block; font-weight: bold; margin-bottom: 5px; }
                input[type=text], input[type=email], input[type=password] { width: 100%; padding: 8px; border: 1px solid #ccc; border-radius: 4px; box-sizing: border-box; }
                button { background: #0066cc; color: white; border: none; padding: 10px 20px; border-radius: 4px; cursor: pointer; }
            </style>
        </head>
        <body>
            <div class="form-box">
                <h2>Acme Corp - Application for Senior AI Engineer</h2>
                <form id="appForm">
                    <div class="field">
                        <label for="email">Account Email *</label>
                        <input type="email" id="email" name="email" required placeholder="you@domain.com">
                    </div>
                    <div class="field">
                        <label for="password">Password *</label>
                        <input type="password" id="password" name="password" required>
                    </div>
                    <div class="field">
                        <label for="full_name">Full Name *</label>
                        <input type="text" id="full_name" name="full_name" required>
                    </div>
                    <div class="field">
                        <label for="phone">Phone Number</label>
                        <input type="text" id="phone" name="phone">
                    </div>
                    <div class="field">
                        <label for="resume">Attach Resume / CV (PDF) *</label>
                        <input type="file" id="resume" name="resume" accept=".pdf">
                    </div>
                    <div class="field">
                        <button type="submit" id="submit_btn">Submit Application</button>
                    </div>
                </form>
            </div>
        </body>
        </html>
        """)

    file_url = f"file:///{test_html_path.replace(os.sep, '/')}"
    
    # Locate an existing PDF resume from the workspace
    sample_pdf = os.path.abspath(r"Resumes\6\base\AmudheswaranResume26.pdf")
    if not os.path.exists(sample_pdf):
        # Create a dummy pdf for test
        sample_pdf = os.path.abspath("test_resume.pdf")
        with open(sample_pdf, "wb") as f:
            f.write(b"%PDF-1.4 dummy pdf resume content")

    print(f"Testing Laya Browser Agent on: {file_url}")
    print(f"Using Resume PDF: {sample_pdf}")

    agent = LayaJobApplicationAgent(headless=True)
    try:
        result = await agent.apply_for_job(
            careers_url=file_url,
            resume_pdf_path=sample_pdf,
            email="candidate@example.com",
            password="SecurePass2026!",
            full_name="Amudheswaran",
            phone="123-456-7890",
            auto_submit=False
        )
        print("\n--- Test Result ---")
        print(f"Success: {result['success']}")
        print(f"Resume Uploaded: {result['resume_uploaded']}")
        print(f"Snapshot: {result.get('screenshot_path')}")
        print("\nActions Executed:")
        for act in result.get("actions", []):
            print("  *", act)
    finally:
        await agent.close()
        # Clean up mock file
        if os.path.exists(test_html_path):
            os.remove(test_html_path)

if __name__ == "__main__":
    asyncio.run(run_test())
