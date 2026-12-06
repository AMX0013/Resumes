import re

bullets = [
    "Built the first agentic workflow at JerseySTEM: a Python orchestration layer that turns emails into Jira tasks, so email requests are tracked in Jira instead of an inbox, cutting manual admin work by 50%.",
    "Extended the same orchestration to meeting transcripts, turning action items discussed in meetings into Jira tasks so they are tracked after each meeting.",
    "Built an employee ledger to manage the roster of people working with the organization, storing employment information, with a personal page that retrieves and displays each person's tasks.",
]

# scratch copy for linting only; the resume HTML is not touched
lis = "\n".join("        <li>%s</li>" % b for b in bullets)
scratch = "<html><body><ul class=\"bullet-list\">\n%s\n</ul></body></html>\n" % lis
open("scratch/jerseystem_lint_check.html", "w", encoding="utf-8").write(scratch)

# raw source update: replace the JerseySTEM bullets in cv.md with the story
cv_path = "career-ops/cv.md"
cv = open(cv_path, encoding="utf-8").read()
start = cv.index("### JerseySTEM")
end = cv.index("### Deloitte")
block = cv[start:end]
header_lines = block.split("\n")[:2]  # "### JerseySTEM" and the role/date line
new_block = "\n".join(header_lines) + "\n" + "\n".join("- " + b for b in bullets) + "\n\n"
cv = cv[:start] + new_block + cv[end:]
open(cv_path, "w", encoding="utf-8").write(cv)
print("cv.md JerseySTEM section updated")
