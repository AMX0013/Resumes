"""
Browser-Use MCP Server with Local Laya Decision Model
Exposes tools to AI orchestrators (Antigravity, Claude, Cursor) for:
- Tasking the browser with job applications (careers URL, resume PDF, credentials)
- Fast System 1 decision-making driven by local Laya model
- ATS portal handling (Workday, Greenhouse, Lever, Ashby, SmartRecruiters)
"""

import sys
import os
import asyncio
from typing import Optional, Dict, Any

# Ensure local imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mcp.server.mcpserver import MCPServer
from browser_agent import LayaJobApplicationAgent

# Initialize MCP Server
server = MCPServer(
    name="browser-use-laya",
    version="1.0.0",
    description="Browser automation MCP powered by locally running Laya System 1 decision model"
)

# Persistent active agent instance
_active_agent: Optional[LayaJobApplicationAgent] = None

def get_or_create_agent(headless: bool = False) -> LayaJobApplicationAgent:
    global _active_agent
    if _active_agent is None:
        _active_agent = LayaJobApplicationAgent(headless=headless)
    return _active_agent


@server.tool()
async def apply_for_job(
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
    headless: bool = False
) -> Dict[str, Any]:
    """
    Task the browser automation agent to fill and submit a job application.
    Uses the locally running Laya model to identify DOM fields, inject credentials,
    attach the resume PDF, populate questions, and log complete execution history.

    Args:
        careers_url: The direct link to the careers application page.
        resume_pdf_path: Absolute local path to the candidate's PDF resume.
        email: Email address for account creation/contact.
        password: Password for career portal account creation or login.
        first_name: Candidate first name.
        last_name: Candidate last name.
        full_name: Candidate full name.
        phone: Candidate contact number.
        address: Street address.
        city: City name.
        postcode: Zip/Postal code.
        country: Country (default 'United States').
        summary: Professional summary text.
        cover_letter: Customized cover letter.
        expected_salary: Target compensation string.
        available_start_date: Target start timeline.
        linkedin_url: Candidate LinkedIn profile.
        github_url: Candidate GitHub profile.
        custom_answers: Dictionary mapping custom question field names/labels to answers.
        auto_submit: If False, stops on the final review page so user can verify.
        history_md_path: Optional custom path to store markdown run history.
        headless: If False (recommended), displays Chromium window live.
    """
    agent = LayaJobApplicationAgent(headless=headless)
    try:
        result = await agent.apply_for_job(
            careers_url=careers_url,
            resume_pdf_path=resume_pdf_path,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            full_name=full_name,
            phone=phone,
            address=address,
            city=city,
            postcode=postcode,
            country=country,
            summary=summary,
            cover_letter=cover_letter,
            expected_salary=expected_salary,
            available_start_date=available_start_date,
            linkedin_url=linkedin_url,
            github_url=github_url,
            custom_answers=custom_answers,
            auto_submit=auto_submit,
            history_md_path=history_md_path
        )
        return result
    finally:
        await agent.close()


@server.tool()
async def execute_browser_task(
    task: str,
    start_url: Optional[str] = None,
    file_path: Optional[str] = None,
    headless: bool = False
) -> Dict[str, Any]:
    """
    Execute an arbitrary browser automation command using the Laya decision head.

    Args:
        task: Natural language instruction (e.g. 'Navigate to Greenhouse and search for AI Engineer').
        start_url: Optional initial URL to navigate to.
        file_path: Optional file to upload if an upload element is encountered.
        headless: Whether to run Chromium headlessly.
    """
    agent = LayaJobApplicationAgent(headless=headless)
    try:
        await agent.initialize()
        assert agent.page is not None
        
        if start_url:
            await agent.page.goto(start_url, wait_until="domcontentloaded")
            await asyncio.sleep(2.0)

        elements = await agent.extract_interactive_elements()
        decision = agent.decision_engine.predict_action(
            task=task,
            page_url=agent.page.url,
            elements=elements,
            context={"file_path": file_path}
        )

        return {
            "task": task,
            "current_url": agent.page.url,
            "decision": decision,
            "interactive_elements_count": len(elements)
        }
    finally:
        await agent.close()


@server.tool()
async def check_laya_model_status() -> Dict[str, Any]:
    """
    Check if the local Laya decision engine daemon is active and responding on port 8791.
    """
    agent = LayaJobApplicationAgent(headless=True)
    is_healthy = agent.decision_engine.check_health()
    return {
        "laya_server_active": is_healthy,
        "endpoint": agent.decision_engine.endpoint_url,
        "mode": "Live Laya-Browser Model" if is_healthy else "Deterministic ATS Heuristic Fallback (Active)"
    }


@server.tool()
async def evaluate_resume_fit(
    resume_path: str,
    jd_path_or_text: str = ""
) -> Dict[str, Any]:
    """
    System 1 Resume Classifier (Jev-style fast evaluation):
    Evaluates resume fit against a Job Description using structured decision types:
    - 20-second recruiter screen gate (Nouls)
    - Cheeseburger vs Hot Dog qualification classifier (Choices)
    - In-bullet skill verification (Zero-Skills-Section rule)
    - 1:1 Responsibility workstream crosswalk (Scores)
    """
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    sys.path.insert(0, os.path.join(repo_root, "scripts"))
    from laya_resume_evaluator import LayaResumeClassifier
    from dataclasses import asdict

    # Resolve paths
    abs_resume = resume_path if os.path.isabs(resume_path) else os.path.normpath(os.path.join(repo_root, resume_path))
    
    jd_content = ""
    if jd_path_or_text and os.path.exists(jd_path_or_text):
        with open(jd_path_or_text, "r", encoding="utf-8", errors="ignore") as f:
            jd_content = f.read()
    elif jd_path_or_text and not os.path.isabs(jd_path_or_text) and os.path.exists(os.path.join(repo_root, jd_path_or_text)):
        with open(os.path.join(repo_root, jd_path_or_text), "r", encoding="utf-8", errors="ignore") as f:
            jd_content = f.read()
    else:
        jd_content = jd_path_or_text

    classifier = LayaResumeClassifier()
    report = classifier.evaluate_fit(abs_resume, jd_content)
    return asdict(report)


def main():
    """Run MCP server over stdio."""
    server.run(transport="stdio")

if __name__ == "__main__":
    main()
