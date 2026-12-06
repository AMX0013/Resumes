"""Tests for the resume tailor's mechanics, with the language model replaced by a stub that returns fixed answers.

Run: python -m unittest test_resume_tailor -v
"""

import unittest

import resume_tailor

SOURCE = """# Candidate
## Technical Skills
- **Languages:** Go, Rust, Python
## Experience
- Built an event-driven pipeline with Kafka and ClickHouse.
- Shipped NestJS microservices behind Redis rate limiting.
"""

JOB = {"title": "Software Engineer, Backend", "company": "Acme", "description": "Go, Kafka, distributed systems."}


class Stub:
    """Stands in for the headless Claude call. The proposal and the verdicts are fixed per test."""

    def __init__(self, edits, gaps, verdicts):
        self.edits, self.gaps, self.verdicts = edits, gaps, verdicts

    def __call__(self, prompt, schema, purpose):
        if schema is resume_tailor.EDIT_SCHEMA:
            return {"edits": self.edits, "gaps": self.gaps}
        if schema is resume_tailor.AUDIT_SCHEMA:
            return {"verdicts": self.verdicts}
        raise AssertionError("unexpected schema")


def edit(kind, before, after, section="Experience"):
    return {"section": section, "kind": kind, "before": before, "after": after, "why": "test"}


class ApplyEditsTests(unittest.TestCase):
    def test_an_edit_whose_quoted_text_is_missing_is_dropped_with_a_reason(self):
        text, applied, dropped = resume_tailor.apply_edits(SOURCE, [edit("keyword", "not in the resume", "x")])
        self.assertEqual(text, SOURCE)
        self.assertEqual(applied, [])
        self.assertIn("not in the resume", dropped[0]["dropped_because"])

    def test_a_later_edit_sees_the_text_an_earlier_edit_left(self):
        first = edit("keyword", "Kafka and ClickHouse", "Kafka and ClickHouse streaming")
        second = edit("keyword", "Kafka and ClickHouse streaming", "event streaming on Kafka")
        text, applied, dropped = resume_tailor.apply_edits(SOURCE, [first, second])
        self.assertIn("event streaming on Kafka", text)
        self.assertEqual(len(applied), 2)
        self.assertEqual(dropped, [])

    def test_an_edit_that_changes_nothing_is_not_applied(self):
        text, applied, dropped = resume_tailor.apply_edits(SOURCE, [edit("keyword", "Go, Rust, Python", "Go, Rust, Python")])
        self.assertEqual(applied, [])
        self.assertEqual(len(dropped), 1)


class TailorTests(unittest.TestCase):
    def run_tailor(self, stub):
        original = resume_tailor._claude
        resume_tailor._claude = stub
        try:
            return resume_tailor.tailor({"resume_md": SOURCE, "job": JOB, "candidate_facts": []})
        finally:
            resume_tailor._claude = original

    def test_an_edit_the_auditor_rejects_never_reaches_the_resume(self):
        keyword = edit("keyword", "Built an event-driven pipeline with Kafka and ClickHouse.", "Built a distributed streaming pipeline on Kafka and ClickHouse.")
        invented = edit("gap_elaboration", "Shipped NestJS microservices behind Redis rate limiting.", "Shipped Terraform-managed AWS services.")
        stub = Stub(
            edits=[keyword, invented],
            gaps=[{"skill": "Terraform", "status": "elaborated", "question": ""}],
            verdicts=[
                {"index": 0, "supported": True, "reason": "same work, the job's term"},
                {"index": 1, "supported": False, "reason": "Terraform and AWS are not in the resume"},
            ],
        )
        result = self.run_tailor(stub)
        self.assertIn("distributed streaming pipeline", result["resume_md"])
        self.assertNotIn("Terraform", result["resume_md"])
        self.assertNotIn("AWS", result["resume_md"])
        self.assertEqual(len(result["edits_applied"]), 1)
        self.assertIn("audit:", result["edits_dropped"][0]["dropped_because"])

    def test_a_gap_whose_elaboration_was_dropped_goes_back_to_a_question(self):
        invented = edit("gap_elaboration", "Shipped NestJS microservices behind Redis rate limiting.", "Ran Terraform in production.")
        stub = Stub(
            edits=[invented],
            gaps=[{"skill": "Terraform", "status": "elaborated", "question": ""}],
            verdicts=[{"index": 0, "supported": False, "reason": "no Terraform in the source"}],
        )
        result = self.run_tailor(stub)
        self.assertEqual(result["gaps"][0]["status"], "needs_candidate")
        self.assertEqual(result["resume_md"], SOURCE)

    def test_a_supported_elaboration_keeps_its_gap_elaborated(self):
        elaboration = edit("gap_elaboration", "Built an event-driven pipeline with Kafka and ClickHouse.", "Built an event-driven pipeline with Kafka and ClickHouse, the stream-processing work behind Go-based services.")
        stub = Stub(
            edits=[elaboration],
            gaps=[{"skill": "Kafka", "status": "elaborated", "question": ""}],
            verdicts=[{"index": 0, "supported": True, "reason": "the source describes the pipeline"}],
        )
        result = self.run_tailor(stub)
        self.assertEqual(result["gaps"][0]["status"], "elaborated")
        self.assertIn("stream-processing work", result["resume_md"])

    def test_a_question_keeps_only_evidence_that_is_really_in_the_resume(self):
        stub = Stub(
            edits=[],
            gaps=[
                {"skill": "Infrastructure-as-code", "status": "needs_candidate",
                 "question": "Did you write the cluster setup as code?", "closest_evidence": "Shipped NestJS microservices behind Redis rate limiting."},
                {"skill": "Terraform", "status": "needs_candidate",
                 "question": "Have you used Terraform?", "closest_evidence": "Ran Kubernetes clusters on AWS EKS."},
            ],
            verdicts=[],
        )
        result = self.run_tailor(stub)
        self.assertEqual(result["gaps"][0]["closest_evidence"], "Shipped NestJS microservices behind Redis rate limiting.")
        self.assertEqual(result["gaps"][1]["closest_evidence"], "", "evidence the resume does not contain is not shown")

    def test_an_edit_with_no_verdict_is_dropped(self):
        keyword = edit("keyword", "Go, Rust, Python", "Go, Rust, Python, TypeScript")
        stub = Stub(edits=[keyword], gaps=[], verdicts=[])
        result = self.run_tailor(stub)
        self.assertEqual(result["resume_md"], SOURCE)
        self.assertIn("no verdict", result["edits_dropped"][0]["dropped_because"])


if __name__ == "__main__":
    unittest.main()
