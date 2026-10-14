"""
Execute Laya Browser Automation Loop on Connexity Application
Target: https://apply.workable.com/connexity/j/67DB292439/apply/
"""

import os
import sys
import asyncio

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from browser_agent import LayaJobApplicationAgent

async def run_connexity():
    careers_url = "https://apply.workable.com/connexity/j/67DB292439/apply/"
    resume_path = os.path.abspath(r"Resumes\6\base\AmudheswaranResume26.pdf")
    
    print(f"================================================================")
    print(f" Starting Laya Browser Automation Loop")
    print(f" Target: {careers_url}")
    print(f" Resume: {resume_path}")
    print(f"================================================================")

    agent = LayaJobApplicationAgent(headless=True)
    try:
        result = await agent.apply_for_job(
            careers_url=careers_url,
            resume_pdf_path=resume_path,
            email="amudheswaran.professional@gmail.com",
            password="ConnexitySecurePass2026!",
            first_name="Amudheswaran",
            last_name="Sankaranarayanan",
            phone="+17169364552",
            address="Buffalo, NY",
            city="Buffalo",
            postcode="14214",
            country="United States",
            summary=(
                "Senior Backend Engineer with 6 years of experience architecting distributed systems, "
                "high-concurrency microservices, and event-driven data pipelines in Java and Spring Boot. "
                "Skilled in MySQL/PostgreSQL schema optimization and RESTful API architecture."
            ),
            cover_letter=(
                "Dear Connexity / Skimlinks Hiring Team,\n\n"
                "I am writing to express my strong enthusiasm for the Sr. Software Engineer, Backend position at Connexity / Skimlinks. "
                "With 6 years of backend engineering experience architecting scalable distributed systems, high-throughput microservices, "
                "and reliable data pipelines using Java, Spring Boot, and MySQL/PostgreSQL, I have consistently delivered robust services "
                "handling mission-critical transactional and analytical workloads.\n\n"
                "Connexity's commerce infrastructure presents compelling challenges in high-concurrency and data integrity where my "
                "background in distributed systems and performance optimization will add immediate value. I look forward to the opportunity "
                "to discuss how my technical expertise aligns with your team's goals.\n\n"
                "Sincerely,\n"
                "Amudheswaran Sankaranarayanan"
            ),
            expected_salary="$165,000 - $185,000",
            available_start_date="Within 2 weeks of offer",
            linkedin_url="https://www.linkedin.com/in/amudheswaran/",
            github_url="https://github.com/AMX0013",
            custom_answers={
                "QA_12429152": "Yes, I am fully open and willing to relocate to the Los Angeles / Santa Monica area to work in-office 2+ days per week as required.",
                "input_QA_12442559_input": "3 – Advanced",
                "input_QA_12442560_input": "3 – Advanced",
                "input_QA_12442575_input": "3 – Advanced",
                "input_QA_12442576_input": "3 – Advanced",
                "CA_13006": "$165,000 - $185,000",
                "CA_13007": "15/10/2026",
                "CA_13009": "true",       # Confirm info is true and correct: YES
                "CA_13050": "163138",     # Document verification acknowledgement: Yes
                "QA_12458967": "false"    # Authorized without sponsorship: NO (requires visa sponsorship/H-1B transfer)
            },
            auto_submit=False, # Pauses before final submission for human review
            max_steps=35
        )

        print("\n--- Execution Complete ---")
        print(f"Success: {result['success']}")
        print(f"Page Title: {result.get('page_title')}")
        print(f"Resume Attached: {result.get('resume_uploaded')}")
        print(f"Snapshot Saved: {result.get('screenshot_path')}")
        print(f"History Markdown Log: {result.get('history_md_path')}")
        print(f"Net Actions Executed: {len(result.get('detailed_actions', []))}")
        print("\nSummary of Net Actions:")
        for act in result.get("detailed_actions", []):
            print(f"  Step {act['step']}: [{act['action']}] {act['element']} -> {act['value']} ({act['status']})")

    finally:
        await agent.close()

if __name__ == "__main__":
    asyncio.run(run_connexity())
