dst = "Resumes/4/base/AmudheswaranResume26.html"
s = open(dst, encoding="utf-8").read()

pairs = [
    # widen the ruler (page margins)
    ("margin: 0.35in 0.4in;", "margin: 0.3in 0.3in;"),
    # body type and leading
    ("font-size: 9pt;\n        line-height: 1.30;", "font-size: 8.8pt;\n        line-height: 1.25;"),
    # header / footer band
    ("margin-bottom: 6px;\n        padding-bottom: 3px;", "margin-bottom: 4px;\n        padding-bottom: 2px;"),
    ("font-size: 17.5pt;", "font-size: 16pt;"),
    # section headings and spacing
    ("font-size: 10pt;\n        margin-bottom: 3px;", "font-size: 9.6pt;\n        margin-bottom: 2px;"),
    ("section {\n        margin-bottom: 7px;", "section {\n        margin-bottom: 5px;"),
    (".experience-item {\n        margin-bottom: 6px;", ".experience-item {\n        margin-bottom: 4px;"),
    # bullets
    ("ul.bullet-list li {\n        margin-bottom: 2px;\n        line-height: 1.28;", "ul.bullet-list li {\n        margin-bottom: 1.5px;\n        line-height: 1.24;"),
]

for old, new in pairs:
    n = s.count(old)
    assert n == 1, (old[:40], n)
    s = s.replace(old, new)

open(dst, "w", encoding="utf-8").write(s)
print("squeeze applied")
