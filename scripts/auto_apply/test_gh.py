import urllib.request
import json
import re
import os

boards = [
    "heygen", "scaleai", "togetherai", "launchdarkly", "cresta", "imbue", "chime",
    "stripe", "figma", "datadog", "reddit", "instacart", "doordash", "uber",
    "discord", "airtable", "notion", "pinterest", "brex", "ramp", "gusto",
    "plaid", "cloudflare", "anduril", "temporal", "cohere", "glean", "anyscale",
    "pinecone", "groq", "databricks", "anthropic"
]

print(f"Testing Greenhouse API across {len(boards)} top tech companies...")
all_matching = []

for b in boards:
    try:
        url = f"https://boards-api.greenhouse.io/v1/boards/{b}/jobs"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            jobs = data.get("jobs", [])
            matches = [j for j in jobs if any(k in j.get("title", "").lower() for k in ["backend", "distributed", "software engineer", "systems", "platform", "infrastructure", "python"])]
            print(f"[{b}] Total: {len(jobs)} jobs, Matching Backend/Systems: {len(matches)}")
            for m in matches[:3]:
                all_matching.append({
                    "company": b,
                    "title": m.get("title"),
                    "location": m.get("location", {}).get("name"),
                    "url": m.get("absolute_url")
                })
    except Exception as e:
        print(f"[{b}] Error/Not found: {e}")

print(f"\nTotal Matching Greenhouse Jobs Found: {len(all_matching)}")
for j in all_matching[:10]:
    print(f"- [{j['company']}] {j['title']} ({j['location']}): {j['url']}")
