import re

with open("Job_Aplications/2026-09-20_ApplicationTracking.md", "r", encoding="utf-8") as f:
    text = f.read()

pattern = re.compile(r'https?://[^\s\)]*greenhouse\.io[^\s\)\|\"\'>]*')
links = list(set(pattern.findall(text)))
print(f"Found {len(links)} Greenhouse links:")
for l in links[:10]:
    print(" -", l)
