import shutil
import subprocess

old = "Built the connectors modular monolith with SDKs and APIs for ServiceNow, QuickBooks, Google Workspace, Salesforce, Zendesk, Outlook 365, Slack, Jira, and Stripe, exposed as MCP tools with webhook-based async event processing."
new = "Built the connectors modular monolith with SDKs and APIs for ServiceNow, QuickBooks, Google Workspace, Salesforce, Zendesk, Outlook 365, Slack, Jira, and Stripe; they are exposed as MCP tools with webhook-based async event processing."

for path in ["career-ops/cv.md", "Resumes/4/base/AmudheswaranResume26.html"]:
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, (path, s.count(old))
    open(path, "w", encoding="utf-8").write(s.replace(old, new))
    print("updated", path)

shutil.copyfile("career-ops/cv.md", "Resumes/4/base/AmudheswaranResume26.md")
shutil.copyfile("Resumes/4/base/AmudheswaranResume26.html", "career-ops/output/AmudheswaranResume26.html")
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
