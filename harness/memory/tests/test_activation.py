import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from harness.memory.activation import activate, active_scope
from harness.memory import cli
from harness.memory.hook import capture
from harness.memory.pipeline import MemoryPipeline
from harness.memory.events import EventJournal
from harness.memory.retrieval import hints, read


class ActivationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.cache = Path(temp.name) / "memory"
        self.database = self.cache / "formal.sqlite"

    def test_activation_is_persistent_and_empty_store_emits_nothing(self):
        self.assertIsNone(active_scope(self.cache))
        activate(self.cache, "project")
        self.assertEqual(active_scope(self.cache), "project")
        self.assertTrue(self.database.is_file())
        self.assertEqual(hints(MemoryPipeline(self.database, read_only=True).active("project"), "verification"), [])

    def test_startup_is_silent_even_with_approved_memories(self):
        activate(self.cache, "project")
        pipeline = MemoryPipeline(self.database)
        suites = lambda: {
            kind: {"status": "passed", "suite_id": kind, "suite_version": 1, "suite_sha256": "0" * 64}
            for kind in ("general", "hidden")
        }

        def make(candidate_id, scope, summary):
            job = {"id": candidate_id, "kind": "turn", "session_id": "s"}
            events = [{"id": "e", "hook": "Stop"}]
            return pipeline.process(
                job, events, scope,
                lambda _: {"summary": summary, "purpose": "Verification", "evidence_refs": ["e"],
                           "expires_at": None, "screening": {"duplicate": False, "valuable": True,
                                                           "pollution": False, "semantic_ok": True}},
                lambda _: {"decision": "approve", "action": "append", "target_id": None,
                           "expected_revision": None, "reason": "Fixture evidence."},
                "review-only transcript", suites,
            )

        make("id-1", "project", "Project verification entry.")
        make("id-2", "outside", "Outside-scope entry.")
        out = io.StringIO()
        data = io.BytesIO(json.dumps({"hook_event_name": "SessionStart", "session_id": "s",
                                      "source": "resume"}).encode())
        with redirect_stdout(out):
            result = capture(data, io.StringIO(), self.cache)
        self.assertEqual(result, 0)
        self.assertEqual(out.getvalue(), "")
        self.assertEqual(len(EventJournal(self.cache / "events.sqlite").session_history("s")), 1)
        records = MemoryPipeline(self.database, read_only=True).active(active_scope(self.cache))
        self.assertEqual([item["id"] for item in hints(records, "verification")], ["id-1"])
        self.assertIsNone(read(records, "id-2"))
        self.assertNotIn("review-only transcript", str(read(records, "id-1")))

    def test_synthetic_database_cannot_activate(self):
        self.cache.mkdir()
        MemoryPipeline(self.database, synthetic=True)
        with self.assertRaises(ValueError):
            activate(self.cache, "project")
        self.assertIsNone(active_scope(self.cache))

    def test_formal_processing_is_bound_to_worktree_activation(self):
        evidence = self.cache / "evidence.json"
        with patch.object(cli, "_CACHE", self.cache), patch.object(cli, "_formal") as process:
            args = ["memory", "process", "--evidence", str(evidence)]
            with patch("sys.argv", args + ["--scope", "project"]), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as unactivated:
                    cli.main()
                self.assertEqual(unactivated.exception.code, 2)
            process.assert_not_called()

            activate(self.cache, "project")
            with patch("sys.argv", args + ["--scope", "other"]), redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as mismatch:
                    cli.main()
                self.assertEqual(mismatch.exception.code, 2)
            process.assert_not_called()

            with patch("sys.argv", args):
                cli.main()
            self.assertEqual(process.call_args.args[0].scope, "project")
