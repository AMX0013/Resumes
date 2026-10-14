import os
import sys
import json
from dataclasses import asdict

# Ensure repository root is on sys.path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "..", ".."))
if REPO_ROOT not in sys.path:
    sys.path.insert(0, REPO_ROOT)

from scripts.laya_resume_evaluator import LayaResumeClassifier

# File paths (resolved relative to this script)
resume_path = os.path.join(SCRIPT_DIR, "AmudheswaranResume26.html")
jd_path = os.path.join(SCRIPT_DIR, "pepsico_jd.txt")

# Load Job Description
with open(jd_path, "r", encoding="utf-8") as f:
    jd_content = f.read()

# Initialize Laya System 1 Classifier & Run Evaluation
classifier = LayaResumeClassifier()
report = classifier.evaluate_fit(resume_path, jd_content)

# Render formatted console report
classifier.print_rich_report(report, detailed=True)

# Or access typed decision primitives directly:
print(f"Recommendation: {report.overall_recommendation}")
print(f"Fit Tier:       {report.fit_tier}")
print(f"Score:          {report.composite_fit_score:.1%}")
print(f"Confidence:     {report.calibrated_confidence:.1%}")
print(f"Cheeseburgers:  {report.cheeseburger_count}/{report.total_bullets} ({report.cheeseburger_ratio:.1%})")
