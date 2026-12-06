import shutil
import subprocess

base_html = "Resumes/4/base/AmudheswaranResume26.html"
out_html = "career-ops/output/AmudheswaranResume26.html"
out_pdf = "career-ops/output/AmudheswaranResume26.pdf"
base_pdf = "Resumes/4/base/AmudheswaranResume26.pdf"

# Loosest first. lh = line-height, li_mb = gap between bullets (px),
# sec = gap between sections (px), exp = gap between roles (px).
# The last entry is the setting that already fit on one page.
configs = [
    dict(lh=1.20, li_mb=1.5, sec=7, exp=5),
    dict(lh=1.20, li_mb=1.0, sec=6, exp=5),
    dict(lh=1.20, li_mb=1.0, sec=6, exp=4),
    dict(lh=1.20, li_mb=1.0, sec=5, exp=4),
    dict(lh=1.20, li_mb=1.0, sec=4, exp=3),
]

AIRY_START = "\n      body { line-height: 1.3; }"
AIRY_END = "\n      h2 { margin-bottom: 3px; }\n"

original = open(base_html, encoding="utf-8").read()
if original.count(AIRY_START) == 1:
    s_start = original.index(AIRY_START)
    s_end = original.index(AIRY_END, s_start) + len(AIRY_END)
    template = original[:s_start] + "\n" + original[s_end:]
else:
    template = original
    assert template.count("\n      h2 { margin-bottom:") >= 0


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
        "      h2 { margin-bottom: 1px; }\n"
    ) % (lh, lh, li_mb, lh, lh, lh, exp, sec)


def write_html(c):
    marker = "@page {"
    assert template.count(marker) == 1
    html = template.replace(marker, block(c) + "\n      " + marker, 1)
    open(base_html, "w", encoding="utf-8").write(html)
    shutil.copyfile(base_html, out_html)


def render(strict):
    args = ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
            "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv"]
    if strict:
        args += ["--max-pages=1", "--strict-pages"]
    return subprocess.run(args, cwd="career-ops", capture_output=True,
                          text=True, encoding="utf-8", errors="replace").returncode


chosen = None
for c in configs:
    write_html(c)
    ok = render(strict=True) == 0
    print(c, "FITS ONE PAGE" if ok else "2 pages")
    if ok:
        chosen = c
        break

if chosen is None:
    raise SystemExit("no config fit one page")

render(strict=False)
shutil.copyfile(out_pdf, base_pdf)
print("saved one-page PDF with:", chosen)
