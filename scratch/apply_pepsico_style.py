import re

src = "Resumes/7/pepsico-ai-engineer-agentic/AmudheswaranResume26.html"
dst = "Resumes/4/base/AmudheswaranResume26.html"

pep = open(src, encoding="utf-8").read()
base = open(dst, encoding="utf-8").read()

style_pat = re.compile(r"<style>.*?</style>", re.S)
pep_style = style_pat.search(pep).group(0)
assert style_pat.search(base), "base style block not found"

base = style_pat.sub(lambda m: pep_style, base, count=1)
assert "Prevented concurrent" not in base, "Redis bullet still present in base"
open(dst, "w", encoding="utf-8").write(base)
print("base HTML now uses Pepsico styling; Redis bullet absent")
