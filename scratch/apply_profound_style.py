import re
import shutil
import subprocess

SRC = "Resumes/7/profound-agent-runtime-rust/AmudheswaranResume26.html"
BASE = "Resumes/4/base/AmudheswaranResume26.html"

src = open(SRC, encoding="utf-8").read()
style_pat = re.compile(r"<style>.*?</style>", re.S)
profound_style = style_pat.search(src).group(0)

base = open(BASE, encoding="utf-8").read()
assert style_pat.search(base), "base style block not found"
base = style_pat.sub(lambda m: profound_style, base, count=1)
open(BASE, "w", encoding="utf-8").write(base)
print("base HTML now uses the profound stylesheet exactly")

shutil.copyfile(BASE, "career-ops/output/AmudheswaranResume26.html")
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
    print("does NOT fit one page with this stylesheet; rendered at natural length")
else:
    print("one-page strict render: FITS")
shutil.copyfile("career-ops/output/AmudheswaranResume26.pdf", "Resumes/4/base/AmudheswaranResume26.pdf")
print("base PDF rendered and copied")
