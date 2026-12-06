import re
import shutil
import subprocess

CV = "career-ops/cv.md"
HTML = "Resumes/4/base/AmudheswaranResume26.html"

# bullets straight from the JerseySTEM section of cv.md
cv = open(CV, encoding="utf-8").read()
section = cv[cv.index("### JerseySTEM"): cv.index("### Deloitte")]
bullets = [l[2:].strip() for l in section.split("\n") if l.startswith("- ")]
assert len(bullets) == 3, bullets
assert any("150+" in b for b in bullets), "150+ figure missing from cv.md"


def esc(t):
    return t.replace("&", "&amp;")


html = open(HTML, encoding="utf-8").read()
pat = re.compile(r'(<span class="company-name">JerseySTEM</span>.*?<ul class="bullet-list">)(.*?)(</ul>)', re.S)
new_lis = "\n" + "\n".join("        <li>%s</li>" % esc(b) for b in bullets) + "\n      "
html, n = pat.subn(lambda m: m.group(1) + new_lis + m.group(3), html, count=1)
assert n == 1, "JerseySTEM block not found"
open(HTML, "w", encoding="utf-8").write(html)
print("JerseySTEM bullets applied to base HTML")

shutil.copyfile(HTML, "career-ops/output/AmudheswaranResume26.html")
strict = subprocess.run(
    ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
     "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv",
     "--max-pages=1", "--strict-pages"],
    cwd="career-ops", capture_output=True, text=True, encoding="utf-8", errors="replace",
).returncode == 0
if not strict:
    subprocess.run(
        ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
         "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv"],
        cwd="career-ops", capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    print("NOTE: does not fit one page with current spacing (rendered at its natural length)")
else:
    print("one-page strict render: FITS")
shutil.copyfile("career-ops/output/AmudheswaranResume26.pdf", "Resumes/4/base/AmudheswaranResume26.pdf")
print("base PDF rendered and copied")
