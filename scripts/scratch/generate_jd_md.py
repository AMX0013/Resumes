import json

with open("scripts/scratch/curated_full_jds.json", "r", encoding="utf-8") as f:
    jds = json.load(f)

md_out = "# UST High-Match & Exact-Fit Job Descriptions (US Roles)\n\n"
md_out += "> **Extracted directly from UST's live ATS database (RippleHire / Coveo)**  \n"
md_out += "> These roles match your exact technical stack (**AI Agents, LangGraph, MCP, Python, Java, Kafka, REST/OAuth2**) and **4–6 year experience level**.\n\n"
md_out += "---\n\n"

for jid, d in jds.items():
    md_out += f"## {d['title']} (Job ID: `{jid}`)\n\n"
    md_out += f"- **Location:** {d['location']}\n"
    md_out += f"- **Official Application Portal Link:** [Apply for Job #{jid}]({d['apply_url']})\n"
    if d['skills']:
        md_out += f"- **Tagged ATS Skills:** `{d['skills']}`\n\n"
    md_out += "### Full Job Description & Requirements\n\n"
    md_out += d['jd_text'] + "\n\n"
    md_out += "---\n\n"

with open("Resumes/UST_Exact_Fit_Job_Descriptions.md", "w", encoding="utf-8") as f:
    f.write(md_out)

print("Saved Resumes/UST_Exact_Fit_Job_Descriptions.md successfully.")
