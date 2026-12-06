import re

dst = "Resumes/4/base/AmudheswaranResume26.html"
s = open(dst, encoding="utf-8").read()

# Print-block overrides (appended inside the existing @media print block, which is last in the stylesheet)
extra = """
      body {
        font-size: 8.5pt;
        line-height: 1.2;
      }
      ul.bullet-list li {
        font-size: 8.5pt;
        margin-bottom: 1px;
        line-height: 1.2;
      }
      .skills-item {
        font-size: 8.2pt;
        line-height: 1.2;
      }
      .role-summary {
        font-size: 8pt;
        line-height: 1.2;
      }
      section {
        margin-bottom: 4px;
      }
      h2 {
        font-size: 9.2pt;
        margin-bottom: 1px;
      }
      .experience-item {
        margin-bottom: 3px;
      }
      .job-title-company, .job-dates, .company-name {
        font-size: 8.8pt;
      }
"""

marker = "@page {"
assert s.count(marker) == 1
s = s.replace(marker, extra + "\n      " + marker, 1)
open(dst, "w", encoding="utf-8").write(s)
print("harder squeeze appended")
