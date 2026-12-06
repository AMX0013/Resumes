import re

path = 'Resumes/UST_Exact_Fit_Job_Descriptions.md'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

def replace_link(match):
    req_id = match.group(1)
    return f"**Official UST Job Description Link**: [https://www.ust.com/en/jobsearch#jobid={req_id}](https://www.ust.com/en/jobsearch#jobid={req_id})"

content = re.sub(r'\*\*Direct Apply Link\*\*:\s*`https://usource\.ripplehire\.com/[^\s`]+#apply/job/(\d+)`', replace_link, content)
content = re.sub(r'\[Direct RippleHire Apply Link\]\(https://usource\.ripplehire\.com/[^\s\)]+#apply/job/(\d+)\)', replace_link, content)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated UST_Exact_Fit_Job_Descriptions.md successfully!")
