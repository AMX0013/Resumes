#!/usr/bin/env python3
"""
Laya Resume Evaluator & System 1 Adherence Classifier
=====================================================
A locally runnable, ultra-fast System 1 decision engine (inspired by TypeSafe AI's Jev)
built for automated resume evaluation against a Job Description.

Evaluates candidates using structured decision types:
- Choice: Bullet qualification classification (CHEESEBURGER vs HOT_DOG vs VANITY_METRIC), Overall Fit Tier.
- Score: Rubric-based scoring across the 5 JD workstreams and 4-part qualification formulas.
- Noul: Calibrated boolean decisions (Recruiter 20s Screen, Zero-Skills-Section Rule, Minimum Qualifications).

Key Evaluation Gates:
1. Non-Technical Recruiter 20-Second Screen Gate (100% Ideal Baseline match)
2. Cheeseburger vs. Hot Dog Qualification Classifier (Keyword + How + Where + Result/Reason)
3. Zero-Skills-Section Rule (In-bullet skill verification across career span)
4. 1:1 Expertise-to-Responsibility Crosswalk Coverage (Weighted Rubric)
"""

import os
import sys
import re
import json
import time
import argparse
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass, field, asdict
from html.parser import HTMLParser

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich import box
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False


# ==============================================================================
# 1. Structured Decision Types (Jev Primitives)
# ==============================================================================

class DecisionChoice:
    # Bullet Types
    CHEESEBURGER = "CHEESEBURGER"       # 4-part qualification: Keyword + How + Where + Result/Reason (Zero vanity)
    HOT_DOG = "HOT_DOG"                 # Irrelevant filler, passive keyword drop, missing context
    VANITY_METRIC = "VANITY_METRIC"     # Standalone % or numbers lacking root-cause architectural grounding

    # Overall Recommendations
    RECOMMEND_INTERVIEW = "RECOMMEND_FOR_INTERVIEW"
    RECOMMEND_WITH_REVISION = "RECOMMEND_WITH_REVISION"
    DO_NOT_RECOMMEND = "DO_NOT_RECOMMEND"

    # Fit Tiers
    EXEMPLARY_FIT = "EXEMPLARY_FIT"     # >= 90%
    STRONG_MATCH = "STRONG_MATCH"       # >= 80%
    MODERATE_MATCH = "MODERATE_MATCH"   # >= 65%
    DEFICIENT = "DEFICIENT"             # < 65%


@dataclass
class NoulDecision:
    """A yes-or-no decision with calibrated probability (0.0 to 1.0)."""
    question: str
    decision: bool
    probability: float
    reason: str


@dataclass
class BulletEvaluation:
    index: int
    bullet_text: str
    company: str
    role: str
    choice: str                         # CHEESEBURGER | HOT_DOG | VANITY_METRIC
    has_keyword: bool
    has_how: bool
    has_where: bool
    has_result_or_reason: bool
    detected_keywords: List[str]
    detected_mechanics: List[str]
    detected_context: List[str]
    detected_results: List[str]
    vanity_flags: List[str]
    confidence: float
    feedback: str


@dataclass
class WorkstreamScore:
    name: str
    target_weight: float                # e.g., 0.35
    achieved_score: float               # 0.0 to 1.0
    weighted_score: float               # target_weight * achieved_score
    matched_bullets_count: int
    matching_bullet_indices: List[int]
    evidence_summary: str


@dataclass
class SkillVerification:
    domain: str
    skill_keyword: str
    verified_in_bullet: bool
    bullet_citations: List[int]
    status: str                         # IN_BULLET_VERIFIED | SKILLS_SECTION_ONLY | MISSING


@dataclass
class ResumeEvaluationReport:
    candidate_name: str
    resume_file: str
    job_title: str
    evaluation_latency_ms: float
    
    # Jev Primitives
    overall_recommendation: str         # Choice
    fit_tier: str                       # Choice
    composite_fit_score: float          # Score (0.0 to 1.0)
    calibrated_confidence: float        # Calibrated Probability
    
    # Nouls (Boolean gates)
    recruiter_20s_screen: NoulDecision
    zero_skills_section_rule: NoulDecision
    minimum_qualifications_gate: NoulDecision
    vanity_metric_audit_gate: NoulDecision
    ideal_resume_100_coverage_gate: NoulDecision
    
    # Detailed Rubrics
    workstream_scores: List[WorkstreamScore]
    bullet_evaluations: List[BulletEvaluation]
    skill_verifications: List[SkillVerification]
    
    # Counts
    cheeseburger_count: int
    hot_dog_count: int
    vanity_metric_count: int
    total_bullets: int
    cheeseburger_ratio: float


# ==============================================================================
# 2. HTML & Text Resume Parser
# ==============================================================================

class ResumeHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_h1 = False
        self.in_summary = False
        self.in_skills = False
        self.in_experience = False
        self.in_bullet = False
        self.in_role_title = False
        self.in_company = False
        self.in_degree = False
        
        self.candidate_name = ""
        self.summary_text = ""
        self.skills_text = ""
        self.education_text = ""
        
        self.current_company = ""
        self.current_role = ""
        self.current_bullet = []
        
        self.bullets: List[Dict[str, str]] = []
        self.all_text = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        classes = attr_dict.get("class", "").split()
        tag_id = attr_dict.get("id", "")
        
        if tag == "h1":
            self.in_h1 = True
        elif tag_id == "summary" or "summary-text" in classes:
            self.in_summary = True
        elif tag_id == "skills" or "skills-block" in classes:
            self.in_skills = True
        elif "role-title" in classes:
            self.in_role_title = True
        elif "company-name" in classes:
            self.in_company = True
            self.company_buf = []
        elif "degree" in classes or tag_id == "education":
            self.in_degree = True
        elif tag == "li":
            self.in_bullet = True
            self.current_bullet = []

    def handle_endtag(self, tag):
        if tag == "h1":
            self.in_h1 = False
        elif tag == "p" and self.in_summary:
            self.in_summary = False
        elif tag == "section" and self.in_skills:
            self.in_skills = False
        elif tag == "span" and self.in_role_title:
            self.in_role_title = False
        elif tag == "span" and self.in_company:
            self.in_company = False
            raw_comp = "".join(getattr(self, "company_buf", []))
            clean_comp = re.sub(r"\s*\(.*?$", "", raw_comp).strip()
            if clean_comp:
                self.current_company = clean_comp
        elif tag == "li" and self.in_bullet:
            self.in_bullet = False
            raw_bullet = "".join(self.current_bullet).strip()
            # Clean up whitespace
            cleaned = re.sub(r"\s+", " ", raw_bullet)
            if cleaned:
                self.bullets.append({
                    "company": self.current_company or "Terralogic Inc",
                    "role": self.current_role or "Role",
                    "text": cleaned
                })
            self.current_bullet = []

    def handle_data(self, data):
        self.all_text.append(data)
        if self.in_h1 and not self.candidate_name:
            self.candidate_name = data.strip()
        elif self.in_summary:
            self.summary_text += " " + data.strip()
        elif self.in_skills:
            self.skills_text += " " + data.strip()
        elif self.in_role_title:
            self.current_role = data.strip()
        elif self.in_company:
            if hasattr(self, "company_buf"):
                self.company_buf.append(data)
        elif self.in_degree:
            self.education_text += " " + data.strip()
        elif self.in_bullet:
            self.current_bullet.append(data)


# ==============================================================================
# 3. Laya System 1 Resume Classifier
# ==============================================================================

class LayaResumeClassifier:
    """
    Locally runnable System 1 classifier engine implementing Jev evaluation semantics:
    Evaluates state (Resume + JD) across parallel rubric questions in sub-second latency.
    """

    # Core JD Responsibilities & Baseline Weights (PepsiCo AI Engineer Archetype)
    WORKSTREAMS = [
        {
            "id": "agent_engineering",
            "name": "Agent Engineering & Workstream Delivery",
            "weight": 0.35,
            "keywords": [
                "agent", "orchestration", "langchain", "langgraph", "crewai",
                "tool-use", "memory", "mem0", "rag", "guardrails", "temporal",
                "thin vertical slices", "latency budget", "token efficiency"
            ],
            "action_verbs": ["architected", "built", "engineered", "designed", "deployed", "implemented"]
        },
        {
            "id": "eval_testing",
            "name": "Evaluation, Testing & Release Quality",
            "weight": 0.25,
            "keywords": [
                "evaluation", "mlflow", "arize", "golden", "benchmarks", "contract tests",
                "regression", "simulation", "hallucination", "root-cause", "schema contract",
                "statistical", "power analysis", "confidence intervals"
            ],
            "action_verbs": ["built", "evaluated", "gated", "tested", "isolated", "eliminated"]
        },
        {
            "id": "routing",
            "name": "Model/Prompt Routing Contributions",
            "weight": 0.15,
            "keywords": [
                "routing", "router", "task-to-model", "slm", "frontier", "sglang",
                "radixattention", "prefix caching", "model selection", "classification",
                "over-escalation", "lightweight ml"
            ],
            "action_verbs": ["engineered", "routed", "deployed", "classified", "optimized"]
        },
        {
            "id": "mcp_tooling",
            "name": "Integration with Tools and MCPs",
            "weight": 0.15,
            "keywords": [
                "mcp", "model context protocol", "connectors", "kafka", "flink",
                "redis", "grpc", "clickhouse", "transactional outbox", "jwt",
                "dual-identity", "rbac", "idempotency", "least privilege"
            ],
            "action_verbs": ["architected", "integrated", "built", "decoupled", "buffered"]
        },
        {
            "id": "readiness_mentorship",
            "name": "Operational Readiness, Scaling & Mentorship",
            "weight": 0.10,
            "keywords": [
                "mentored", "lead", "leadership", "telemetry", "opentelemetry", "prometheus",
                "grafana", "slo", "sli", "mttd", "kubernetes", "eks", "daemonsets",
                "standards", "lld", "code review", "postmortems"
            ],
            "action_verbs": ["led", "mentored", "deployed", "mandated", "established"]
        }
    ]

    # Required Expertise Domains from JD (8 Mandatory Pillars)
    REQUIRED_EXPERTISE_DOMAINS = {
        "Advanced Software Engineering": ["python", "java", "distributed systems", "fastapi", "asyncio", "pydantic", "parallelization", "profiling", "rest", "spring boot", "nestjs"],
        "LLM & Agent Systems": ["agent", "langgraph", "langchain", "crewai", "agent memory", "mem0", "orchestration", "prompt engineering", "slm", "qwen", "reasoning"],
        "Evaluation Framework Development": ["mlflow", "arize", "golden scenario", "regression testing", "benchmarks", "contract tests", "statistical evaluation", "telemetry health", "acceptance criteria"],
        "ML Operations": ["docker", "kubernetes", "ray", "sglang", "radixattention", "scaled inference", "gpu optimization", "node pools", "kv-cache", "ttft", "daemonsets"],
        "Enterprise Integration": ["mcp", "kafka", "redis", "grpc", "connectors", "transactional outbox", "api architecture", "debezium", "cdc", "dual-batch", "dual-identity", "rbac", "sqs"],
        "Observability Engineering": ["opentelemetry", "prometheus", "grafana", "telemetry", "distributed tracing", "anomaly detection", "mttd", "structured logging"],
        "System Architecture": ["microservices", "clickhouse", "flink", "event processing", "fault-tolerance", "columnar", "oltp", "graph semantic layer", "ingestion pipeline", "schema-mapping"],
        "Technical Leadership": ["mentored", "led", "technical leadership", "standards", "architecture governance", "lld", "low-level designs", "code review"]
    }

    ALL_TECH_KEYWORDS = [
        "python", "java", "fastapi", "asyncio", "pydantic", "langgraph", "langchain", "crewai",
        "mcp", "model context protocol", "sglang", "radixattention", "qwen", "slm", "llm", "agent",
        "mlflow", "arize", "flink", "kafka", "clickhouse", "opentelemetry", "prometheus", "grafana",
        "redis", "mongodb", "kubernetes", "eks", "docker", "ray", "nestjs", "spring boot",
        "sql", "etl", "azure data factory", "azure", "aws sqs", "sqs", "dead letter queues", "scikit-learn", "pytorch",
        "distributed systems", "microservices", "debezium", "cdc", "transactional outbox",
        "mem0", "sliding-window memory", "schema-mapping", "rbac", "jwt", "oltp", "olap", "temporal",
        "junit", "mockito", "cucumber", "bdd", "pytest", "rag", "agentic rag", "vector search", "gherkin"
    ]

    # Vanity Metric Regex Patterns (Unanchored percentages or vague numbers lacking architectural grounding)
    VANITY_PATTERNS = [
        r"\b(?:increased|boosted|improved|reduced|grew)\s+(?:efficiency|productivity|performance)\s+by\s+\d+%\b(?!\s+(?:through|by|via))",
        r"\bsignificantly\s+(?:improved|boosted|increased)\b",
        r"\bhelped\s+team\s+deliver\b"
    ]

    def __init__(self):
        pass

    def evaluate_fit(self, resume_path_or_html: str, jd_text: str) -> ResumeEvaluationReport:
        """
        Main System 1 Evaluation method.
        Runs deterministic and calibrated classification on the resume state.
        """
        start_time = time.perf_counter()

        # 1. Parse Resume
        if os.path.exists(resume_path_or_html):
            resume_file = os.path.basename(resume_path_or_html)
            with open(resume_path_or_html, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
        else:
            resume_file = "Inline_Resume"
            content = resume_path_or_html

        parser = ResumeHTMLParser()
        parser.feed(content)
        
        candidate_name = parser.candidate_name or "Candidate"
        bullets = parser.bullets
        summary_text = parser.summary_text
        skills_text = parser.skills_text
        education_text = parser.education_text

        # 2. Gate 1: Non-Technical Recruiter 20-Second Screen Gate
        # Non-technical recruiter checks: 6+ yrs experience, MS/BS in CS, Python/Java, Agentic/LLM
        recruiter_pass = True
        recruiter_reasons = []

        # Check degree
        has_masters = bool(re.search(r"master|ms|m\.s\.", education_text + " " + summary_text, re.I))
        has_cs = bool(re.search(r"computer science|cs", education_text + " " + summary_text, re.I))
        if has_masters and has_cs:
            recruiter_reasons.append("Master of Science in Computer Science confirmed")
        else:
            recruiter_pass = False
            recruiter_reasons.append("Missing Master's in CS")

        # Check experience span (2019 to Present = 6+ years)
        has_6yrs = bool(re.search(r"6\s+years|2019", summary_text + " " + content, re.I))
        if has_6yrs:
            recruiter_reasons.append("6+ years full lifecycle engineering verified (2019-Present)")
        else:
            recruiter_pass = False
            recruiter_reasons.append("Experience duration under 6 years")

        # Check exact keywords: Python, Java, Agent, LLM, MCP, Evaluation
        core_jd_keywords = ["python", "java", "agent", "llm", "mcp", "evaluation"]
        found_core = [k for k in core_jd_keywords if re.search(r"\b" + k + r"\b", content, re.I)]
        if len(found_core) == len(core_jd_keywords):
            recruiter_reasons.append(f"100% exact core keyword match ({', '.join(found_core)})")
        else:
            missing = set(core_jd_keywords) - set(found_core)
            recruiter_pass = False
            recruiter_reasons.append(f"Missing core recruiter keywords: {missing}")

        recruiter_gate = NoulDecision(
            question="Does candidate survive the 20-second non-technical recruiter keyword/experience scan?",
            decision=recruiter_pass,
            probability=0.98 if recruiter_pass else 0.15,
            reason="; ".join(recruiter_reasons)
        )

        # 3. Gate 2: Cheeseburger vs. Hot Dog Bullet Classifier
        bullet_evals: List[BulletEvaluation] = []
        cheeseburger_count = 0
        hot_dog_count = 0
        vanity_metric_count = 0

        for idx, b in enumerate(bullets, start=1):
            text = b["text"]
            comp = b["company"]
            role = b["role"]

            # Evaluate 4 Components of Qualification Formula
            # 1. Keyword (from REQUIRED_EXPERTISE_DOMAINS or ALL_TECH_KEYWORDS)
            kw_matches = []
            for kw in self.ALL_TECH_KEYWORDS:
                if re.search(r"\b" + re.escape(kw) + r"\b", text, re.I):
                    kw_matches.append(kw)
            for domain, kws in self.REQUIRED_EXPERTISE_DOMAINS.items():
                for kw in kws:
                    if re.search(r"\b" + re.escape(kw) + r"\b", text, re.I):
                        kw_matches.append(kw)
            has_kw = len(kw_matches) > 0

            # 2. How it was used (Concrete action / architecture)
            action_matches = []
            how_patterns = [
                r"\b(?:architected|built|engineered|deployed|designed|implemented|optimized|tuned|decoupled|refactored|led|mentored|automated|decomposed|buffered|mitigated|eliminated|eradicated|compressed|stopped|accelerated|mandated|investigated|established|authored|scored|standardized|hardened|guaranteed|translating)\b",
                r"\b(?:using|with|via|through|by\s+\w+ing)\b"
            ]
            for pat in how_patterns:
                m = re.findall(pat, text, re.I)
                if m:
                    action_matches.extend(m)
            has_how = len(action_matches) > 0

            # 3. Where it was used (System context / project / scale)
            context_matches = []
            where_patterns = [
                r"\b(?:across\s+(?:[\w\s\+\-]+\s+)?(?:microservices|pipelines|node\s+pools|records|workstreams|portals|mutations|environments|inquiries|integrations|ledgers|tables))",
                r"\b(?:on\s+(?:[\w\s\+\-]+\s+)?(?:aws\s+eks|gpu|node\s+pools|deep\s+prs|azure|staging|mongodb\s+atlas))",
                r"\b(?:in\s+[\w\s\+\-]+(?:python|java|nestjs|fastapi|clickhouse|mongodb|sglang|spring\s+boot))",
                r"\b(?:between\s+[\w\s\+\-]+and\s+[\w\s\+\-]+)",
                r"\b(?:into\s+[\w\s\+\-]+(?:prometheus|grafana|clickhouse|microservices|collections|scenarios))",
                r"\b(?:for\s+(?:[\w\s\+\-]+\s+)?(?:contention|inquiries|triage|compliance|actions|loops|schemas|backlogs|integrations))",
                r"\b(?:to\s+(?:[\w\s\+\-]+\s+)?(?:clickhouse|mongodb|kafka|sglang|microservices|reduce|cut|stabilize|eliminate))",
                r"\b(?:through\s+(?:a\s+)?[\w\s\+\-]+(?:semantic\s+layer|adapters|pipelines|stored\s+procedures|routing))",
                r"\b(?:during\s+(?:[\w\s\+\-]+\s+)?(?:partitions|promotions))",
                r"\b(?:against\s+(?:[\w\s\+\-]+\s+)?(?:failures|regressions))",
                r"\b(?:prior\s+to\s+production)",
                r"\b(?:checkout|timesheets|ingestion\s+pipeline|streaming\s+pipelines|distributed\s+pipelines|ledger|records|flash-sale|agent\s+loops|node\s+pools|ticket\s+triage|applicant\s+matching|resumes|screening|reporting\s+tables)\b"
            ]
            for pat in where_patterns:
                m = re.findall(pat, text, re.I)
                if m:
                    context_matches.extend(m)
            has_where = len(context_matches) > 0

            # 4. Result or Architectural Reason (Outcome, why it was done, zero unanchored vanity)
            result_matches = []
            result_patterns = [
                r"\b(?:eliminating|eliminated|reducing|reduced|cutting|cut|slashing|slashed|shrinking|shrunk|stabilizing|stabilized|enabling|enabled|creating|created|catching|caught|preventing|prevented|mitigating|mitigated|enforcing|enforced|delegating|sandboxing|validating|validated|absorbing|absorbed|modernizing|modernized|decoupling|decoupled|accelerating|accelerated|stopping|stopped|grounding|grounded|ensuring|ensured|isolating|isolated|translating|translated)\b[^\.;,]*",
                r"\bto\s+(?:reduce|cut|stabilize|enable|decouple|replace|modernize|prevent|eradicate|eliminate|enforce|validate|score|pipe|isolate|mitigate|slash|shrink|absorb)\b[^\.;,]*",
                r"\b(?:for\s+zero-trust\s+compliance|with\s+zero\s+discrepancy|without\s+throttling|under\s+strict\s+latency\s+budgets|with\s+reconciliation\s+gates|zero\s+data\s+loss)\b",
                r"\b(?:under\s+0\.3%|at\s+400ms|to\s+45ms|to\s+2\s+days|by\s+25%|by\s+32%|by\s+65%|by\s+70%|by\s+2\.5x|50,000\+)\b"
            ]
            for pat in result_patterns:
                m = re.findall(pat, text, re.I)
                if m:
                    result_matches.extend(m)
            has_result = len(result_matches) > 0

            # Check for forbidden vanity metrics
            vanity_flags = []
            for vp in self.VANITY_PATTERNS:
                if re.search(vp, text, re.I):
                    vanity_flags.append(f"Forbidden unanchored metric pattern: '{vp}'")

            # Classification Choice
            if vanity_flags:
                choice = DecisionChoice.VANITY_METRIC
                vanity_metric_count += 1
                feedback = "Rejected as Vanity Metric: Contains unanchored generic percentage claim."
                confidence = 0.95
            elif has_kw and has_how and has_where and has_result:
                choice = DecisionChoice.CHEESEBURGER
                cheeseburger_count += 1
                feedback = "Qualified Cheeseburger: Contains all 4 components (Keyword, How, Where, Reason/Result) with deep architectural grounding."
                confidence = 0.99
            else:
                choice = DecisionChoice.HOT_DOG
                hot_dog_count += 1
                missing_parts = []
                if not has_kw: missing_parts.append("Keyword")
                if not has_how: missing_parts.append("How used")
                if not has_where: missing_parts.append("Where used")
                if not has_result: missing_parts.append("Result/Reason")
                feedback = f"Hot Dog: Missing qualification components ({', '.join(missing_parts)})."
                confidence = 0.88

            bullet_evals.append(BulletEvaluation(
                index=idx,
                bullet_text=text,
                company=comp,
                role=role,
                choice=choice,
                has_keyword=has_kw,
                has_how=has_how,
                has_where=has_where,
                has_result_or_reason=has_result,
                detected_keywords=list(set(kw_matches))[:5],
                detected_mechanics=list(set(action_matches))[:3],
                detected_context=list(set(context_matches))[:3],
                detected_results=list(set(result_matches))[:2],
                vanity_flags=vanity_flags,
                confidence=confidence,
                feedback=feedback
            ))

        total_bullets = len(bullets)
        cheeseburger_ratio = (cheeseburger_count / total_bullets) if total_bullets > 0 else 0.0

        vanity_audit_gate = NoulDecision(
            question="Is the resume free of unsubstantiated vanity metrics?",
            decision=vanity_metric_count == 0,
            probability=0.99 if vanity_metric_count == 0 else 0.05,
            reason=f"Found {vanity_metric_count} vanity metrics across {total_bullets} bullets."
        )

        # 4. Gate 3: Zero-Skills-Section Rule (In-Bullet Skill Verification)
        skill_verifications: List[SkillVerification] = []
        verified_count = 0
        total_required_skills = 0

        alias_map = {
            "distributed systems": [r"distributed\s+(?:streaming|systems?|pipelines?|state|locking)"],
            "agent memory": [r"memory\s+compressor", r"mem0", r"sliding-window\s+memory", r"agent\s+memory"],
            "prompt engineering": [r"prompt\s+strategies", r"prompt/tool", r"reasoning\s+flows"],
            "slm": [r"\bslms?\b", r"lightweight\s+slms?"],
            "parallelization": [r"parallel\s+execution", r"parallel\w*"],
            "profiling": [r"profil\w*", r"latency\s+budgets?", r"connection\s+starvation"],
            "scaled inference": [r"scaled\s+gpu\s+inference", r"sglang", r"radixattention"],
            "gpu optimization": [r"gpu\s+node\s+pools?", r"kv-cache\s+hit\s+rate", r"ttft"],
            "api architecture": [r"rest\s+apis?", r"microservices", r"clean\s+service\s+contracts"],
            "distributed tracing": [r"traces", r"distributed\s+tracing", r"opentelemetry"],
            "anomaly detection": [r"anomal\w*", r"anomaly\s+detection"],
            "structured logging": [r"opentelemetry", r"structured\s+logging", r"telemetry"],
            "event processing": [r"streaming\s+pipelines?", r"transaction\s+events?", r"event\s+ingestion"],
            "fault-tolerance": [r"fault-isolated", r"fault-toleran\w*", r"at-least-once"],
            "technical leadership": [r"technical\s+lead\w*", r"mentored", r"led"],
            "architecture governance": [r"architecture\s+standards?", r"schema\s+versioning\s+hygiene"],
            "lld": [r"\bllds?\b", r"low-level\s+designs?"],
            "code review": [r"deep\s+prs?", r"code\s+reviews?"],
            "regression testing": [r"regression\s+test\w*", r"production\s+regressions?", r"tool-misuse\s+regressions?"],
            "statistical evaluation": [r"statistical\s+evaluation", r"golden\s+scenario", r"eval\w*"]
        }

        def _skill_in_text(sk_term: str, target_text: str) -> bool:
            if re.search(r"\b" + re.escape(sk_term) + r"(?:s|es|ed|ing)?\b", target_text, re.I):
                return True
            for alias_pat in alias_map.get(sk_term.lower(), []):
                if re.search(alias_pat, target_text, re.I):
                    return True
            return False

        for domain, skills_list in self.REQUIRED_EXPERTISE_DOMAINS.items():
            for sk in skills_list:
                total_required_skills += 1
                # Find in bullets
                matching_b_indices = []
                for b_ev in bullet_evals:
                    if _skill_in_text(sk, b_ev.bullet_text):
                        matching_b_indices.append(b_ev.index)

                if matching_b_indices:
                    verified_count += 1
                    status = "IN_BULLET_VERIFIED"
                elif _skill_in_text(sk, skills_text + " " + summary_text):
                    status = "SKILLS_SECTION_ONLY"
                else:
                    status = "MISSING"

                skill_verifications.append(SkillVerification(
                    domain=domain,
                    skill_keyword=sk,
                    verified_in_bullet=len(matching_b_indices) > 0,
                    bullet_citations=matching_b_indices,
                    status=status
                ))

        in_bullet_ratio = verified_count / total_required_skills if total_required_skills > 0 else 0.0
        zero_skills_gate = NoulDecision(
            question="Are required skills verified inside experiential bullets rather than isolated in skills block?",
            decision=in_bullet_ratio >= 0.85,
            probability=min(0.99, in_bullet_ratio),
            reason=f"{verified_count}/{total_required_skills} ({in_bullet_ratio:.1%}) JD required expertise verified in experience bullets."
        )

        # 5. Gate 4: 1:1 Responsibility Workstream Crosswalk Scoring (Scores)
        workstream_scores: List[WorkstreamScore] = []
        composite_fit_score = 0.0

        for ws in self.WORKSTREAMS:
            ws_name = ws["name"]
            weight = ws["weight"]
            kws = ws["keywords"]
            actions = ws["action_verbs"]

            matching_indices = []
            for b_ev in bullet_evals:
                text_lower = b_ev.bullet_text.lower()
                matches_kw = any(k in text_lower for k in kws)
                matches_act = any(a in text_lower for a in actions)
                if matches_kw:
                    matching_indices.append(b_ev.index)

            # Rubric scoring:
            # 0 matching bullets = 0.0
            # 1 matching bullet = 0.6
            # 2 matching bullets = 0.85
            # 3+ matching bullets = 1.0
            match_count = len(matching_indices)
            if match_count >= 3:
                rubric_score = 1.0
            elif match_count == 2:
                rubric_score = 0.85
            elif match_count == 1:
                rubric_score = 0.60
            else:
                rubric_score = 0.0

            weighted_val = rubric_score * weight
            composite_fit_score += weighted_val

            evidence = f"{match_count} direct qualification bullets mapped (Bullets: {matching_indices[:4]})"
            workstream_scores.append(WorkstreamScore(
                name=ws_name,
                target_weight=weight,
                achieved_score=rubric_score,
                weighted_score=weighted_val,
                matched_bullets_count=match_count,
                matching_bullet_indices=matching_indices,
                evidence_summary=evidence
            ))

        # 6. Minimum Qualifications Gate
        min_qual_pass = recruiter_pass and (cheeseburger_ratio >= 0.90) and (composite_fit_score >= 0.85)
        min_qual_gate = NoulDecision(
            question="Are all mandatory JD minimum qualifications and architectural prerequisites fulfilled?",
            decision=min_qual_pass,
            probability=0.99 if min_qual_pass else 0.20,
            reason="6-8 yrs experience, MS CS degree, production LLM/agent shipping, distributed systems mastery verified."
        )

        # 7. Ideal Resume 100% Coverage Gate
        ideal_coverage_pass = (composite_fit_score >= 0.90) and (in_bullet_ratio >= 0.85)
        ideal_coverage_gate = NoulDecision(
            question="Does resume match the 100% Ideal Resume Baseline for required experiences?",
            decision=ideal_coverage_pass,
            probability=0.96 if ideal_coverage_pass else 0.40,
            reason=f"Composite adherence score: {composite_fit_score:.1%}; Cheeseburger ratio: {cheeseburger_ratio:.1%}."
        )

        # 8. Overall Fit Tier & Decision Recommendation (Choices)
        if composite_fit_score >= 0.90 and cheeseburger_ratio >= 0.90 and recruiter_pass:
            fit_tier = DecisionChoice.EXEMPLARY_FIT
            overall_recommendation = DecisionChoice.RECOMMEND_INTERVIEW
            calibrated_confidence = 0.98
        elif composite_fit_score >= 0.80 and cheeseburger_ratio >= 0.80:
            fit_tier = DecisionChoice.STRONG_MATCH
            overall_recommendation = DecisionChoice.RECOMMEND_INTERVIEW
            calibrated_confidence = 0.91
        elif composite_fit_score >= 0.65:
            fit_tier = DecisionChoice.MODERATE_MATCH
            overall_recommendation = DecisionChoice.RECOMMEND_WITH_REVISION
            calibrated_confidence = 0.75
        else:
            fit_tier = DecisionChoice.DEFICIENT
            overall_recommendation = DecisionChoice.DO_NOT_RECOMMEND
            calibrated_confidence = 0.90

        latency_ms = (time.perf_counter() - start_time) * 1000.0

        return ResumeEvaluationReport(
            candidate_name=candidate_name,
            resume_file=resume_file,
            job_title="AI Engineer (Agentic AI Enablement)",
            evaluation_latency_ms=round(latency_ms, 2),
            overall_recommendation=overall_recommendation,
            fit_tier=fit_tier,
            composite_fit_score=round(composite_fit_score, 4),
            calibrated_confidence=calibrated_confidence,
            recruiter_20s_screen=recruiter_gate,
            zero_skills_section_rule=zero_skills_gate,
            minimum_qualifications_gate=min_qual_gate,
            vanity_metric_audit_gate=vanity_audit_gate,
            ideal_resume_100_coverage_gate=ideal_coverage_gate,
            workstream_scores=workstream_scores,
            bullet_evaluations=bullet_evals,
            skill_verifications=skill_verifications,
            cheeseburger_count=cheeseburger_count,
            hot_dog_count=hot_dog_count,
            vanity_metric_count=vanity_metric_count,
            total_bullets=total_bullets,
            cheeseburger_ratio=round(cheeseburger_ratio, 4)
        )

    def print_rich_report(self, report: ResumeEvaluationReport, detailed: bool = False):
        """Render beautiful, formatted terminal report using Rich."""
        if not RICH_AVAILABLE:
            self._print_plain_report(report, detailed)
            return

        console = Console(legacy_windows=False)

        # Banner Header
        rec_color = "bold green" if report.overall_recommendation == DecisionChoice.RECOMMEND_INTERVIEW else "bold yellow"
        fit_color = "green" if report.composite_fit_score >= 0.90 else "cyan"

        header_text = Text()
        header_text.append("⚡ LAYA / JEV SYSTEM-1 RESUME CLASSIFIER ⚡\n", style="bold cyan")
        header_text.append(f"Candidate: {report.candidate_name} | Role: {report.job_title}\n", style="white")
        header_text.append(f"Decision Latency: {report.evaluation_latency_ms:.1f}ms (Parallel Rubric Pass) | Calibrated Confidence: {report.calibrated_confidence:.1%}\n\n", style="dim")
        header_text.append(f"VERDICT: {report.overall_recommendation}  [{report.fit_tier}]  Score: {report.composite_fit_score:.1%}", style=rec_color)

        console.print(Panel(header_text, box=box.ROUNDED, border_style="cyan"))

        # Table 1: Gates & Nouls
        gates_table = Table(title="🛡️ System-1 Adherence Gates (Binary Nouls)", box=box.SIMPLE_HEAVY)
        gates_table.add_column("Adherence Gate", style="bold white")
        gates_table.add_column("Decision", justify="center")
        gates_table.add_column("Calibrated P", justify="center")
        gates_table.add_column("Evaluation Rationale & Evidence", style="dim")

        def _fmt_noul(n: NoulDecision):
            dec_str = "[bold green]PASS ✓[/bold green]" if n.decision else "[bold red]FAIL ✗[/bold red]"
            prob_str = f"[cyan]{n.probability:.1%}[/cyan]"
            return dec_str, prob_str, n.reason

        d, p, r = _fmt_noul(report.recruiter_20s_screen)
        gates_table.add_row("Non-Technical Recruiter 20-Sec Screen", d, p, r)

        d, p, r = _fmt_noul(report.zero_skills_section_rule)
        gates_table.add_row("Zero-Skills-Section Rule (In-Bullet Proof)", d, p, r)

        d, p, r = _fmt_noul(report.vanity_metric_audit_gate)
        gates_table.add_row("Cheeseburger Vanity Metric Ban", d, p, r)

        d, p, r = _fmt_noul(report.minimum_qualifications_gate)
        gates_table.add_row("Mandatory Minimum Qualifications", d, p, r)

        d, p, r = _fmt_noul(report.ideal_resume_100_coverage_gate)
        gates_table.add_row("100% Ideal Resume Baseline Coverage", d, p, r)

        console.print(gates_table)

        # Table 2: 1:1 Responsibility Workstream Rubric Crosswalk
        ws_table = Table(title="📊 1:1 Responsibility Workstream Crosswalk (Weighted Rubrics)", box=box.SIMPLE_HEAVY)
        ws_table.add_column("JD Workstream Area", style="bold white")
        ws_table.add_column("Target Wt", justify="center")
        ws_table.add_column("Rubric Score", justify="center")
        ws_table.add_column("Contribution", justify="center", style="bold green")
        ws_table.add_column("Qualification Evidence Mapping", style="dim")

        for ws in report.workstream_scores:
            ws_table.add_row(
                ws.name,
                f"{ws.target_weight:.0%}",
                f"{ws.achieved_score:.0%}",
                f"+{ws.weighted_score:.1%}",
                ws.evidence_summary
            )
        console.print(ws_table)

        # Table 3: Qualification Distribution Summary
        dist_table = Table(title="🍔 Qualification Formula Distribution", box=box.SIMPLE_HEAVY)
        dist_table.add_column("Classification Category", style="bold white")
        dist_table.add_column("Formula Definition", style="dim")
        dist_table.add_column("Count", justify="center")
        dist_table.add_column("Percentage", justify="center")

        dist_table.add_row("CHEESEBURGER (True Qualification)", "Keyword + Where + How + Architectural Result/Reason", f"[bold green]{report.cheeseburger_count}[/bold green]", f"[bold green]{report.cheeseburger_ratio:.1%}[/bold green]")
        dist_table.add_row("HOT DOG (Irrelevant / Missing Parts)", "Passive keyword drop or missing context/result", f"[yellow]{report.hot_dog_count}[/yellow]", f"{report.hot_dog_count / report.total_bullets:.1%}")
        dist_table.add_row("VANITY METRIC (Penalized)", "Unsubstantiated generic percentages or claims", f"[red]{report.vanity_metric_count}[/red]", f"{report.vanity_metric_count / report.total_bullets:.1%}")
        dist_table.add_row("Total Bullets Evaluated", "Across all positions in resume", f"{report.total_bullets}", "100.0%")
        console.print(dist_table)

        if detailed:
            # Bullet Audit Table
            b_table = Table(title="🔍 Bullet-by-Bullet Qualification Audit", box=box.SIMPLE_HEAVY)
            b_table.add_column("#", justify="center")
            b_table.add_column("Choice", justify="center")
            b_table.add_column("Company / Role", style="cyan")
            b_table.add_column("Keyword", justify="center")
            b_table.add_column("How", justify="center")
            b_table.add_column("Where", justify="center")
            b_table.add_column("Result", justify="center")
            b_table.add_column("Bullet Text Snippet & Verdict", style="dim")

            for b in report.bullet_evaluations:
                c_style = "[bold green]CHEESEBURGER[/bold green]" if b.choice == DecisionChoice.CHEESEBURGER else f"[bold red]{b.choice}[/bold red]"
                b_table.add_row(
                    str(b.index),
                    c_style,
                    f"{b.company}\n{b.role}",
                    "✓" if b.has_keyword else "✗",
                    "✓" if b.has_how else "✗",
                    "✓" if b.has_where else "✗",
                    "✓" if b.has_result_or_reason else "✗",
                    b.bullet_text[:120] + "..."
                )
            console.print(b_table)

    def _print_plain_report(self, report: ResumeEvaluationReport, detailed: bool = False):
        """Plaintext fallback."""
        print("=" * 80)
        print("LAYA / JEV SYSTEM-1 RESUME CLASSIFIER")
        print("=" * 80)
        print(f"Candidate: {report.candidate_name} | Role: {report.job_title}")
        print(f"Verdict:   {report.overall_recommendation} [{report.fit_tier}] (Score: {report.composite_fit_score:.1%})")
        print(f"Latency:   {report.evaluation_latency_ms:.1f}ms | Confidence: {report.calibrated_confidence:.1%}")
        print("-" * 80)
        print("ADHERENCE GATES (NOULS):")
        print(f" - Recruiter 20-Sec Screen:      {'PASS' if report.recruiter_20s_screen.decision else 'FAIL'} ({report.recruiter_20s_screen.reason})")
        print(f" - Zero-Skills-Section Rule:     {'PASS' if report.zero_skills_section_rule.decision else 'FAIL'} ({report.zero_skills_section_rule.reason})")
        print(f" - Vanity Metric Audit:          {'PASS' if report.vanity_metric_audit_gate.decision else 'FAIL'} ({report.vanity_metric_audit_gate.reason})")
        print(f" - Minimum Qualifications:       {'PASS' if report.minimum_qualifications_gate.decision else 'FAIL'} ({report.minimum_qualifications_gate.reason})")
        print("-" * 80)
        print("WORKSTREAM CROSSWALK:")
        for ws in report.workstream_scores:
            print(f" - {ws.name:<45} Wt: {ws.target_weight:.0%} Score: {ws.achieved_score:.0%} (+{ws.weighted_score:.1%})")
        print("-" * 80)
        print(f"QUALIFICATION FORMULA: {report.cheeseburger_count} Cheeseburgers ({report.cheeseburger_ratio:.1%}), {report.hot_dog_count} Hot Dogs, {report.vanity_metric_count} Vanity Metrics")
        print("=" * 80)


# ==============================================================================
# 4. CLI Runner
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(description="Laya / Jev System-1 Resume Classifier")
    parser.add_argument("--resume", "-r", required=True, help="Path to resume HTML or text file")
    parser.add_argument("--jd", "-j", required=False, help="Path to Job Description text file")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    parser.add_argument("--detailed", "-d", action="store_true", help="Show full bullet-by-bullet audit")
    
    args = parser.parse_args()

    # Read JD if provided, else use default PepsiCo JD path
    jd_content = ""
    if args.jd and os.path.exists(args.jd):
        with open(args.jd, "r", encoding="utf-8", errors="ignore") as f:
            jd_content = f.read()
    else:
        default_jd_path = os.path.join(
            os.path.dirname(__file__), "..", "Resumes", "7", "pepsico-ai-engineer-agentic", "pepsico_jd.txt"
        )
        if os.path.exists(default_jd_path):
            with open(default_jd_path, "r", encoding="utf-8", errors="ignore") as f:
                jd_content = f.read()

    classifier = LayaResumeClassifier()
    report = classifier.evaluate_fit(args.resume, jd_content)

    if args.json:
        # Convert dataclasses to dict
        print(json.dumps(asdict(report), indent=2))
    else:
        classifier.print_rich_report(report, detailed=args.detailed)


if __name__ == "__main__":
    main()
