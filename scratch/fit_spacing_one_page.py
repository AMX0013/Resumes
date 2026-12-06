import re
import shutil
import subprocess

base_html = "Resumes/4/base/AmudheswaranResume26.html"
out_html = "career-ops/output/AmudheswaranResume26.html"
out_pdf = "career-ops/output/AmudheswaranResume26.pdf"
base_pdf = "Resumes/4/base/AmudheswaranResume26.pdf"

# Loosest first. lh = line-height, li_mb = gap between bullets,
# sec = gap between sections, exp = gap between roles.
configs = [
    dict(lh=1.28, li_mb=2.5, sec=6, exp=5),
    dict(lh=1.27, li_mb=2.5, sec=5, exp=4),
    dict(lh=1.26, li_mb=2.0, sec=5, exp=4),
    dict(lh=1.25, li_mb=2.0, sec=5, exp=4),
    dict(lh=1.24, li_mb=2.0, sec=4, exp=3),
]

AIRY_START = "\n      body { line-height: 1.3; }"
AIRY_END = "\n      h2 { margin-bottom: 3px; }\n"

original = open(base_html, encoding="utf-8").read()
assert original.count(AIRY_START) == 1, "airy block start not found"
s_start = original.index(AIRY_START)
s_end = original.index(AIRY_END, s_start) + len(AIRY_END)
without_airy = original[:s_start] + "\n" + original[s_end:]


def block(c):
    lh, li_mb, sec, exp = c["lh"], c["li_mb"], c["sec"], c["exp"]
    return (
        "\n      body { line-height: %s; }\n"
        "      ul.bullet-list li { line-height: %s; margin-bottom: %spx; }\n"
        "      .skills-item { line-height: %s; }\n"
        "      .role-summary { line-height: %s; }\n"
        "      .coursework { line-height: %s; }\n"
        "      .experience-item { margin-bottom: %spx; }\n"
        "      section { margin-bottom: %spx; }\n"
        "      h2 { margin-bottom: 3px; }\n"
    ) % (lh, lh, li_mb, lh, lh, lh, exp, sec)


def write_html(c):
    marker = "@page {"
    assert without_airy.count(marker) == 1
    html = without_airy.replace(marker, block(c) + "\n      " + marker, 1)
    open(base_html, "w", encoding="utf-8").write(html)
    shutil.copyfile(base_html, out_html)


for c in configs:
    write_html(c)
    proc = subprocess.run(
        ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
         "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv",
         "--max-pages=1", "--strict-pages"],
        cwd="career-ops", capture_output=True, text=True,
    )
    ok = proc.returncode == 0
    print(c, "FITS ONE PAGE" if ok else "2 pages")
    if ok:
        shutil.copyfile(out_pdf, base_pdf)
        print("kept:", c)
        break
else:
    # none fit: keep the densest config as the saved HTML and render it as a 2-page PDF
    write_html(configs[-1])
    subprocess.run(
        ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
         "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv"],
        cwd="career-ops", capture_output=True, text=True,
    )
    shutil.copyfile(out_pdf, base_pdf)
    print("no config fit one page; saved densest config as 2-page PDF")
