import tempfile
import unittest
from pathlib import Path

from harness.memory.pipeline import MemoryPipeline


class PipelineTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.pipeline = MemoryPipeline(Path(temp.name) / "test.sqlite", synthetic=True)
        self.job = {"id": "job-a", "kind": "turn", "session_id": "s", "turn_id": "t",
                    "trigger_event_id": "e", "outcome": "completed", "state_version": None}
        self.events = [{"id": "e", "hook": "Stop"}]
        self.transcript = "review-only transcript"
        self.generator_inputs = []

    def generate(self, payload):
        self.generator_inputs.append(payload)
        return {"summary": "Use the focused verification entry.", "purpose": "Verification",
                "evidence_refs": ["e"], "expires_at": None,
                "screening": {"duplicate": False, "valuable": True, "pollution": False,
                              "semantic_ok": True}}

    def reviewer(self, payload):
        self.assertEqual(payload["transcript"], self.transcript)
        return {"decision": "approve", "action": "append", "target_id": None,
                "expected_revision": None, "reason": "Evidence supports the claim."}

    def process(self, suites, reviewer=None):
        return self.pipeline.process(self.job, self.events, "verification", self.generate,
                                     reviewer or self.reviewer, self.transcript, suites)

    def test_missing_hidden_stages_candidate_without_promotion(self):
        report = self.process(lambda: {"general": {"status": "passed"}, "hidden": None})
        self.assertEqual(report["status"], "awaiting_evaluation")
        self.assertEqual(self.pipeline.active("verification"), [])
        self.assertNotIn(self.transcript, str(self.generator_inputs))
        self.assertNotIn("hidden", str(self.generator_inputs))

    def test_success_reuses_candidate_and_is_idempotent(self):
        self.process(lambda: {"general": {"status": "passed"}, "hidden": None})
        suites = lambda: {"general": {"status": "passed"}, "hidden": {"status": "passed"}}
        result = self.process(suites)
        self.assertEqual(result["status"], "approved")
        self.assertEqual(result, self.process(suites))
        self.assertEqual(len(self.generator_inputs), 1)
        self.assertEqual(len(self.pipeline.active("verification")), 1)
        self.assertEqual(self.pipeline.active("other"), [])

    def test_reviewed_lifecycle_changes_and_stale_revision(self):
        suites = lambda: {"general": {"status": "passed"}, "hidden": {"status": "passed"}}
        result = self.process(suites)
        memory_id = result["change"]["id"]

        def apply(action, revision, new_id):
            self.job["id"] = new_id
            def review(payload):
                return {"decision": "approve", "action": action, "target_id": memory_id,
                        "expected_revision": revision, "reason": "Fixture review."}
            return self.process(suites, review)

        self.assertEqual(apply("version", 1, "job-b")["change"]["version"], 2)
        self.assertEqual(apply("delete", 1, "job-c")["status"], "needs_reassessment")
        self.assertEqual(apply("invalidate", 2, "job-d")["change"]["state"], "needs_review")
        self.assertEqual(self.pipeline.active("verification"), [])
        self.assertEqual(apply("revalidate", 3, "job-e")["change"]["state"], "active")
        self.assertEqual(apply("delete", 4, "job-f")["change"]["state"], "deleted")
        self.assertEqual(self.pipeline.active("verification"), [])
        self.assertEqual(len(self.pipeline.history(memory_id)), 5)

    def test_formal_storage_cannot_reopen_synthetic_database(self):
        with self.assertRaises(ValueError):
            MemoryPipeline(self.pipeline.database)

    def test_invalid_syntax_is_rejected_before_evaluation(self):
        def unexpected_evaluation():
            self.fail("invalid syntax must not reach evaluation")

        report = self.pipeline.process(
            self.job, self.events, "verification", self.generate, self.reviewer,
            self.transcript, unexpected_evaluation,
            [{"path": "broken.py", "operation": "create", "before": None, "after": "def broken("}],
        )
        self.assertEqual(report["checks"]["generated_code_syntax"], "failed")
        self.assertEqual(report["status"], "rejected")
        self.assertEqual(self.pipeline.active("verification"), [])

    def test_formal_does_not_accept_synthetic_eval_identifiers(self):
        self.pipeline = MemoryPipeline(self.pipeline.database.with_name("formal.sqlite"))
        def suites():
            return {key: {"status": "passed", "suite_id": f"synthetic-{key}",
                          "suite_version": 1, "suite_sha256": "a" * 64}
                    for key in ("general", "hidden")}
        with self.assertRaises(ValueError):
            self.process(suites)
        self.assertEqual(self.pipeline.active("verification"), [])
