import shutil
import subprocess

old = "Automated manual email processing and task assignment workflows for the leadership team, cutting administrative toil by 50% across recurring admin work."
new = "Built a workflow that converts emails into Jira tasks and assigns them for the leadership team; it automates manual email processing and task assignment, cutting manual admin work by 50%."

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
