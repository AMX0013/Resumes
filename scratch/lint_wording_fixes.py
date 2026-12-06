import shutil
import subprocess

fixes = [
    (
        "Built the workflow engine to let users orchestrate routines across internal and external connector APIs, with simple and complex agentic branching.",
        "Built the workflow engine that lets users orchestrate routines across internal and external connector APIs, with simple and complex agentic branching for each routine.",
    ),
    (
        "and demoed them in the sales demo that helped win the first enterprise customer.",
        "and demoed them in the sales process for the first enterprise customer.",
    ),
    (
        "Automated manual email processing and task assignment workflows for the leadership team, cutting administrative toil by 50%.",
        "Automated manual email processing and task assignment workflows for the leadership team, cutting administrative toil by 50% across recurring admin work.",
    ),
    (
        "Designed a stateful orchestration layer in Python with LangGraph, FastAPI, and Pydantic to automate onboarding and ticket triage workflows.",
        "Designed a stateful orchestration layer in Python with LangGraph, FastAPI, and Pydantic, keeping state across steps to automate onboarding and ticket triage workflows.",
    ),
]

paths = ["career-ops/cv.md", "Resumes/4/base/AmudheswaranResume26.html"]
for path in paths:
    s = open(path, encoding="utf-8").read()
    for old, new in fixes:
        n = s.count(old)
        assert n == 1, (path, old[:50], n)
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
    print("updated", path)

shutil.copyfile("career-ops/cv.md", "Resumes/4/base/AmudheswaranResume26.md")
ok = subprocess.run(
    ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
     "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv",
     "--max-pages=1", "--strict-pages"],
    cwd="career-ops", capture_output=True, text=True, encoding="utf-8", errors="replace",
).returncode == 0
print("one-page strict render:", "FITS" if ok else "2 pages")
if ok:
    shutil.copyfile("career-ops/output/AmudheswaranResume26.pdf", "Resumes/4/base/AmudheswaranResume26.pdf")
    print("base PDF updated")
