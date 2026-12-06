import re

# Read DoorDash JD
with open(r'Resumes\4\doordash\DoorDash_SWE_Backend_All_Teams.md', encoding='utf-8') as f:
    jd_text = f.read().lower()

# Read Tailored Resume
with open(r'Resumes\4\doordash\AmudheswaranResume26_DoorDash.md', encoding='utf-8') as f:
    resume_text = f.read()

# Define core requirements from DoorDash JD
jd_core_keywords = [
    ("Backend Architecture / Tech Stack", ["backend", "architecture"]),
    ("Microservices / Service-Oriented", ["microservice", "microservices", "service oriented"]),
    ("REST APIs", ["rest api", "api", "apis"]),
    ("Distributed Systems / Scalability", ["distributed", "scalability", "scalable", "high-throughput"]),
    ("Reliability & Stability", ["reliability", "stability", "idempotent", "fault-tolerant"]),
    ("SQL Databases", ["sql", "postgres", "stored procedures"]),
    ("NoSQL & In-Memory Stores", ["redis", "nosql", "clickhouse", "key-value"]),
    ("Message Queues / Streaming", ["kafka", "flink", "queuing", "streaming", "event"]),
    ("Performance / Low Latency", ["performance", "latency", "ttft", "runtime", "15ms"]),
    ("Cloud / Infrastructure / Containers", ["kubernetes", "docker", "cloud", "gke"]),
    ("Languages (Python, Go, etc.)", ["python", "go", "rust", "typescript", "c++"]),
    ("Security & Gateways", ["security", "auth0", "oauth2", "jwt", "gateway"]),
    ("Observability / Tracing / Unit Testing", ["opentelemetry", "tracing", "testing", "evaluation"]),
]

print("="*60)
print("DOORDASH KEYWORD MATCH AUDIT")
print("="*60)

matched = 0
for cat, kw_list in jd_core_keywords:
    found = [k for k in kw_list if k in resume_text.lower()]
    if found:
        matched += 1
        print(f"[MATCH 100%] {cat:35} -> Found: {', '.join(found)}")
    else:
        print(f"[MISSING  ] {cat:35} -> None of {kw_list} found")

score = (matched / len(jd_core_keywords)) * 100
print(f"\nOverall Qualification Coverage: {score:.1f}% ({matched}/{len(jd_core_keywords)})")

print("\n" + "="*60)
print("FLUFF & AI-SLOP SCANNER")
print("="*60)
slop_words = [
    "spearheaded", "orchestrated", "pioneered", "revolutionized", "synergy", "synergized",
    "passionate", "go-getter", "dynamic", "leveraged", "game-changer", "transformative",
    "rockstar", "ninja", "best-in-class", "world-class", "unparalleled"
]

found_slop = []
for word in slop_words:
    matches = re.findall(rf'\b{word}\b', resume_text, re.IGNORECASE)
    if matches:
        found_slop.append(word)

if not found_slop:
    print("Clean! Zero AI buzzwords / PR fluff detected.")
else:
    print(f"Warning: Found slop words: {found_slop}")

print("\n" + "="*60)
print("BULLET READABILITY & TONE CHECK")
print("="*60)
bullets = re.findall(r'-\s*(.+)', resume_text)
for i, b in enumerate(bullets):
    print(f"{i+1:02d}. {b[:110]}...")
