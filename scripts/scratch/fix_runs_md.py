import re

runs_path = "Job_Aplications/ApplicationRuns.md"
with open(runs_path, "r", encoding="utf-8", errors="ignore") as f:
    content = f.read()

def replacer(m):
    s = m.group(0)
    # Strip backticks at ends
    s = s.strip("`")
    # Clean internal whitespace/newlines in alt text
    s = re.sub(r'\[\s*([^\]]*?)\s*\]', lambda x: f"[{' '.join(x.group(1).split())}]", s)
    s = s.replace("Job_Aplications/screenshots/", "screenshots/")
    if "(N/A)" in s:
        return "*No screenshot captured*"
    return s

# Regex matching `![ ... ](...)` across multiple lines / CRLF
content = re.sub(r'`!\[[\s\S]*?\]\([^\)]+\)`', replacer, content)
content = re.sub(r'!\[[\s\S]*?\]\(Job_Aplications/screenshots/([^\)]+)\)', r'![Submission Success](screenshots/\1)', content)

with open(runs_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully cleaned all backticks and paths in ApplicationRuns.md")
