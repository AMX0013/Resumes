import sys
import json

sys.stdout.reconfigure(encoding='utf-8')

with open("scripts/scratch/detailed_yoe_audit.json", "r", encoding="utf-8") as f:
    results = json.load(f)

print(f"Total roles audited: {len(results)}\n")

for r in results:
    yoe_str = ", ".join(r['yoe_found']) if r['yoe_found'] else "No explicit rigid YOE cutoff (Evaluated on demonstrated hands-on skill)"
    visa_str = "NO VISA SPONSORSHIP (US Citizen / GC only)" if r['no_visa_sponsorship'] else "Standard UST Sponsorship Policy"
    print(f"• [{r['job_id']}] {r['title']}")
    print(f"  Location: {r['location']}")
    print(f"  Score: {r['score']} | Visa: {visa_str}")
    print(f"  Stated YOE: {yoe_str}")
    print(f"  Key Stack: {', '.join(r['matched_features'])}")
    print(f"  URL: {r['uri']}")
    print()
