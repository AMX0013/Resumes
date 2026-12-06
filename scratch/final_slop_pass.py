import shutil
import subprocess

fixes = [
    # summary: drop stacked buzzwords ("architecting", "resilient", "high-throughput")
    (
        "Software Developer with around 4 years of experience architecting Agentic Harnesses, Workflow Builders, and Event-Driven Distributed Systems. Specializing in OLTP to OLAP synchronization for Near-Real-Time Analytics, resilient microservices, and high-throughput data pipelines.",
        "Software Developer with around 4 years of experience building agent harnesses, workflow builders, and event-driven distributed systems, with a focus on OLTP-to-OLAP synchronization for analytics and high-throughput data pipelines.",
    ),
    # Blazey: "run under" is vague; state what the check actually is
    (
        "with agent actions run under the requesting user's RBAC permissions.",
        "agent actions are checked against the requesting user's RBAC permissions.",
    ),
    # workflow engine: "resilient runtime" has no mechanism behind it
    (
        "with simple and complex agentic branching and a resilient runtime.",
        "with simple and complex agentic branching.",
    ),
    # CRM: you were in the demo that helped win the client, not the one that won it
    (
        "and demoed them in the sales demo that won the first enterprise customer.",
        "and demoed them in the sales demo that helped win the first enterprise customer.",
    ),
    # CDC: "with trace CausationIds" is tacked on and unrelated to the batching point
    (
        "to avoid small-part fragmentation, with trace CausationIds.",
        "to avoid small-part fragmentation.",
    ),
    # payroll: "Architected" on a feature-level build
    (
        "Architected the core SaaS backend on NestJS, TypeScript, MongoDB, OAuth2, and dynamic modules; built US payroll flows",
        "Built the core SaaS backend on NestJS, TypeScript, MongoDB, OAuth2, and dynamic modules, and US payroll flows",
    ),
    # JerseySTEM: SRE principles do not apply to admin toil; the work is automation
    (
        "Applied SRE principles to reduce administrative toil by 50%, automating manual email processing and task assignment workflows for the leadership team.",
        "Automated manual email processing and task assignment workflows for the leadership team, cutting administrative toil by 50%.",
    ),
    # JerseySTEM: "utilizing" and "AI Orchestration Layer" are filler
    (
        "Designed a stateful AI Orchestration Layer utilizing a Python stack with LangGraph, FastAPI, and Pydantic to automate onboarding and ticket triage workflows.",
        "Designed a stateful orchestration layer in Python with LangGraph, FastAPI, and Pydantic to automate onboarding and ticket triage workflows.",
    ),
    # JerseySTEM: "eliminating ... across 150+ people in the organization" overstates and reads awkwardly
    (
        "Built a lightweight HR management suite using TypeScript and Node.js to automate onboarding and shift records, eliminating manual spreadsheet coordination across 150+ people in the organization.",
        "Built an HR management suite in TypeScript and Node.js that automates onboarding and shift records, replacing manual spreadsheet coordination for 150+ people.",
    ),
    # Deloitte: "re-implemented and accelerated ... by ... by" doubles the verb and the preposition
    (
        "Re-implemented and accelerated Incentive Management System SQL calculation speeds by 2.5x by optimizing Azure Data Factory pipelines and refactoring complex Stored Procedures and aggregations for high-volume datasets.",
        "Accelerated Incentive Management System SQL calculations 2.5x by optimizing Azure Data Factory pipelines and refactoring complex stored procedures and aggregations for high-volume datasets.",
    ),
    # MFA: "sensitive" is filler
    (
        "that issues signed JWTs for sensitive financial accounts.",
        "that issues signed JWTs for financial accounts.",
    ),
]

paths = [
    "career-ops/cv.md",
    "Resumes/4/base/AmudheswaranResume26.html",
]

for path in paths:
    s = open(path, encoding="utf-8").read()
    for old, new in fixes:
        n = s.count(old)
        assert n == 1, (path, old[:60], n)
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
    print("applied", len(fixes), "fixes to", path)

shutil.copyfile("career-ops/cv.md", "Resumes/4/base/AmudheswaranResume26.md")

proc = subprocess.run(
    ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
     "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv",
     "--max-pages=1", "--strict-pages"],
    cwd="career-ops", capture_output=True, text=True, encoding="utf-8", errors="replace",
)
shutil.copyfile("Resumes/4/base/AmudheswaranResume26.html", "career-ops/output/AmudheswaranResume26.html")
print("one-page strict render:", "FITS" if proc.returncode == 0 else "2 pages")
