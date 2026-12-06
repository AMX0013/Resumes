import re
import shutil
import subprocess

CV = "career-ops/cv.md"
BASE_HTML = "Resumes/4/base/AmudheswaranResume26.html"
BACKUP = "scratch/base_before_slop_pass.html"
OUT_HTML = "career-ops/output/AmudheswaranResume26.html"
OUT_PDF = "career-ops/output/AmudheswaranResume26.pdf"
BASE_PDF = "Resumes/4/base/AmudheswaranResume26.pdf"

# 1) fix the comma splice in the Blazey bullet in the source
cv = open(CV, encoding="utf-8").read()
bad = "multi-tenant MongoDB vector memory, agent actions are checked against"
assert cv.count(bad) == 1, cv.count(bad)
cv = cv.replace(bad, "multi-tenant MongoDB vector memory; agent actions are checked against")
open(CV, "w", encoding="utf-8").write(cv)

# 2) parse cv.md into sections
sections, current = {}, None
for line in cv.split("\n"):
    if line.startswith("## "):
        current = line[3:].strip()
        sections[current] = []
    elif current is not None:
        sections[current].append(line)


def esc(t):
    return t.replace("&", "&amp;")


def strong_em(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t


def dash(t):
    return t.replace("–", "&ndash;").replace("—", "&mdash;")


# summary
summary = next(l for l in sections["Professional Summary"] if l.strip())

# skills
skills = []
for l in sections["Technical Skills"]:
    m = re.match(r"- \*\*(.+?):\*\* (.*)", l)
    if m:
        skills.append((m.group(1), m.group(2)))

# experience
COMPANY_LINKS = {
    "Stealth (Siayn)": ('Stealth (<a href="https://github.com/AMX0013/Siayn" target="_blank" rel="noopener noreferrer">Siayn</a>)'),
    "Terralogic Inc (Blazeup.ai)": ('Terralogic Inc (<a href="https://blazeup.ai" target="_blank" rel="noopener noreferrer">Blazeup.ai</a>)'),
}
EXCLUDE_FROM_BASE = ["Prevented concurrent balance updates"]  # removed from the base resume per your instruction

jobs, job = [], None
for l in sections["Professional Experience"]:
    if l.startswith("### "):
        job = {"company": l[4:].strip(), "role": None, "dates": None, "bullets": []}
        jobs.append(job)
    elif job is not None:
        m = re.match(r"\*\*(.+?)\*\* \| \*(.+?)\*", l)
        if m:
            job["role"], job["dates"] = m.group(1), m.group(2)
        elif l.startswith("- "):
            text = l[2:].strip()
            if not any(x in text for x in EXCLUDE_FROM_BASE):
                job["bullets"].append(text)

# education
edu_lines = [l for l in sections["Education"] if l.strip()]
edu_head = edu_lines[0]
edu_course = edu_lines[1] if len(edu_lines) > 1 else ""
m = re.match(r"\*\*(.+?)\*\* — (.+)", edu_head)
degree, school = m.group(1), m.group(2)
course_text = re.sub(r"^\*Relevant Coursework:\*\s*", "", edu_course)

# header comes from the existing base file so the contact block stays as it is
backup = open(BACKUP, encoding="utf-8").read()
head = backup[: backup.index("<body>")]
header = re.search(r"  <header>.*?</header>", backup, re.S).group(0)

parts = []
parts.append("<body>\n\n  <!-- ==================== HEADER / CONTACT INFO ==================== -->\n" + header)
parts.append(
    "\n\n  <!-- ==================== PROFESSIONAL SUMMARY ==================== -->\n"
    '  <section id="summary">\n    <h2>Professional Summary</h2>\n'
    '    <p class="summary-text">\n      ' + esc(summary) + "\n    </p>\n  </section>"
)

skill_items = "\n".join(
    '      <div class="skills-item">\n        <strong>%s:</strong> %s\n      </div>' % (esc(k), esc(v))
    for k, v in skills
)
parts.append(
    "\n\n  <!-- ==================== TECHNICAL SKILLS ==================== -->\n"
    '  <section id="skills">\n    <h2>Technical Skills</h2>\n    <div class="skills-block">\n'
    + skill_items + "\n    </div>\n  </section>"
)

exp_items = []
for j in jobs:
    company = COMPANY_LINKS.get(j["company"], esc(j["company"]))
    bullets = "\n".join("        <li>%s</li>" % esc(b) for b in j["bullets"])
    exp_items.append(
        '    <article class="experience-item">\n'
        '      <div class="job-header">\n'
        '        <div class="job-title-company">\n'
        '          <span class="role-title">%s</span> &mdash;\n'
        '          <span class="company-name">%s</span>\n'
        '        </div>\n'
        '        <div class="job-dates">%s</div>\n'
        '      </div>\n'
        '      <ul class="bullet-list">\n%s\n      </ul>\n'
        '    </article>' % (esc(j["role"]), company, dash(esc(j["dates"])), bullets)
    )
parts.append(
    "\n\n  <!-- ==================== PROFESSIONAL EXPERIENCE ==================== -->\n"
    '  <section id="experience">\n    <h2>Professional Experience</h2>\n\n'
    + "\n\n".join(exp_items) + "\n  </section>"
)

parts.append(
    "\n\n  <!-- ==================== EDUCATION ==================== -->\n"
    '  <section id="education">\n    <h2>Education</h2>\n'
    '    <div class="education-item">\n'
    '      <div class="education-header">\n'
    '        <div>\n'
    '          <span class="degree">%s</span> &mdash;\n'
    '          <span class="school">%s</span>\n'
    '        </div>\n'
    '      </div>\n'
    '      <div class="coursework">\n'
    '        <strong>Relevant Coursework:</strong> %s\n'
    '      </div>\n'
    '    </div>\n  </section>' % (esc(degree), esc(school), esc(course_text))
)

html = head + "".join(parts) + "\n\n</body>\n</html>\n"
open(BASE_HTML, "w", encoding="utf-8").write(html)
print("base HTML rebuilt from cv.md")

# 3) one-page check; tighten section and role gaps if needed
def render():
    shutil.copyfile(BASE_HTML, OUT_HTML)
    return subprocess.run(
        ["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
         "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv",
         "--max-pages=1", "--strict-pages"],
        cwd="career-ops", capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).returncode == 0


if render():
    print("one-page strict render: FITS")
else:
    css = open(BASE_HTML, encoding="utf-8").read()
    css2 = css.replace("section { margin-bottom: 5px; }", "section { margin-bottom: 4px; }")
    css2 = css2.replace(".experience-item { margin-bottom: 4px; }", ".experience-item { margin-bottom: 3px; }")
    open(BASE_HTML, "w", encoding="utf-8").write(css2)
    print("one-page strict render with tighter gaps:", "FITS" if render() else "2 pages")

shutil.copyfile(CV, "Resumes/4/base/AmudheswaranResume26.md")
subprocess.run(["node", "generate-pdf.mjs", "output/AmudheswaranResume26.html",
                "output/AmudheswaranResume26.pdf", "--format=letter", "--kind=cv"],
               cwd="career-ops", capture_output=True, text=True, encoding="utf-8", errors="replace")
shutil.copyfile(OUT_PDF, BASE_PDF)
print("base PDF written")
