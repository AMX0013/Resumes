fixes = [
    (
        "Built an embedded System 1 classifier model in Blazey that handles context compaction, tool identification, and data parsing within the multi-step agent loop, alongside its LLM-based decisions.",
        "Built an embedded System 1 classifier model in Blazey; it handles context compaction, tool identification, and data parsing within the multi-step agent loop, alongside its LLM-based decisions.",
    ),
    (
        "Enforced per-connector rate limits with a Redis-backed leaky bucket, and per-tenant seat quotas checked against each tenant's plan through an administrative service.",
        "Enforced per-connector rate limits with a Redis-backed leaky bucket; per-tenant seat quotas are checked against each tenant's plan through an administrative service.",
    ),
    (
        "Designed a stateful AI Orchestration Layer utilizing a Python stack with LangGraph, FastAPI, and Pydantic to automate onboarding and ticket triage.",
        "Designed a stateful AI Orchestration Layer utilizing a Python stack with LangGraph, FastAPI, and Pydantic to automate onboarding and ticket triage workflows.",
    ),
]

paths = [
    "career-ops/cv.md",
    "Resumes/4/campfire/AmudheswaranResume26_Campfire.html",
    "Resumes/4/base/AmudheswaranResume26.html",
]

for path in paths:
    s = open(path, encoding="utf-8").read()
    for old, new in fixes:
        assert s.count(old) == 1, (path, old[:60], s.count(old))
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
    print("fixed", path)
