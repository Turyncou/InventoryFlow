import io
import json
import sqlite3
import tempfile
import unittest
from contextlib import closing, redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from harness.memory import cli
from harness.memory.events import EventJournal, project_hook


class GenerationStatusTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.cache = Path(temp.name) / "cache #1"

    def status(self, *filters):
        command = ["memory", "generation-status", *filters]
        with patch.object(cli, "_CACHE", self.cache), patch("sys.argv", command):
            with redirect_stdout(io.StringIO()) as output:
                cli.main()
        return json.loads(output.getvalue())

    def exact(self, session_id="session-a", turn_id="turn-a"):
        return self.status("--session-id", session_id, "--turn-id", turn_id)

    def record_hook(self, journal, session_id, hook="Stop"):
        journal.record_hook(project_hook({
            "hook_event_name": hook, "session_id": session_id, "turn_id": "turn-a",
            "transcript_path": "private.jsonl", "last_assistant_message": "private content",
        }))

    def record_attempts(self, rows):
        self.cache.mkdir(exist_ok=True)
        with closing(sqlite3.connect(self.cache / "generation.sqlite")) as db, db:
            db.execute("""CREATE TABLE generation (
                job_id TEXT PRIMARY KEY, session_id TEXT NOT NULL, turn_id TEXT NOT NULL,
                status TEXT NOT NULL, updated_at REAL NOT NULL
            )""")
            db.executemany("INSERT INTO generation VALUES (?, ?, ?, ?, ?)", rows)

    def test_exact_status_progression_and_session_isolation(self):
        self.cache.mkdir()
        journal = EventJournal(self.cache / "events.sqlite")
        self.record_hook(journal, "session-a", "Interrupt")
        self.record_hook(journal, "session-b")
        journal.observe_turn_model("session-a", "turn-a", "model-a")
        journal.observe_turn_model("session-b", "turn-a", "model-b")
        awaiting = {"session_id": "session-a", "turn_id": "turn-a",
                    "status": "awaiting_terminal", "model": "model-a", "job_id": None}
        self.assertEqual(self.exact(), awaiting)

        journal.confirm_turn("session-a", "turn-a", "interrupted")
        job_id = journal.turn_job("session-a", "turn-a")["id"]
        queued = dict(awaiting, status="queued", job_id=job_id)
        self.assertEqual(self.exact(), queued)
        self.record_attempts([(job_id, "session-a", "turn-a", "generation_failed", 1)])
        before = {path.name: path.read_bytes() for path in self.cache.iterdir()}

        self.assertEqual(self.exact(), dict(queued, status="generation_failed"))
        self.assertEqual(self.exact("session-b"), dict(awaiting, session_id="session-b", model="model-b"))
        self.assertIsNone(self.exact("session-c"))
        self.assertIsNone(self.exact(turn_id="turn-b"))
        self.assertEqual({path.name: path.read_bytes() for path in self.cache.iterdir()}, before)

    def test_missing_stores_and_unmatched_event_do_not_create_files(self):
        self.assertEqual(self.status(), [])
        self.assertIsNone(self.exact())
        self.assertFalse(self.cache.exists())
        self.cache.mkdir()
        journal = EventJournal(self.cache / "events.sqlite")
        journal.confirm_turn("session-a", "turn-a", "completed")
        journal.record_hook(project_hook({
            "hook_event_name": "PostToolUse", "session_id": "session-a", "turn_id": "turn-a",
            "tool_use_id": "call", "tool_name": "shell",
        }))
        self.assertIsNone(self.exact())
        self.assertEqual([path.name for path in self.cache.iterdir()], ["events.sqlite"])

    def test_recent_list_and_exact_attempt_older_than_list_without_event_store(self):
        self.record_attempts([
            (f"job-{i}", "session-a", f"turn-{i}", "awaiting_evaluation", i) for i in range(21)
        ])
        recent = self.status()
        self.assertEqual([row["job_id"] for row in recent], [f"job-{i}" for i in range(20, 0, -1)])
        self.assertEqual(recent[0], {"job_id": "job-20", "session_id": "session-a", "turn_id": "turn-20",
                                     "status": "awaiting_evaluation", "updated_at": 20})
        self.assertEqual(self.exact(turn_id="turn-0"), {
            "job_id": "job-0", "session_id": "session-a", "turn_id": "turn-0",
            "status": "awaiting_evaluation", "model": None,
        })
        self.assertEqual([path.name for path in self.cache.iterdir()], ["generation.sqlite"])

    def test_each_filter_requires_the_other(self):
        for flag in ("--session-id", "--turn-id"):
            with self.subTest(flag=flag), redirect_stderr(io.StringIO()) as error:
                with self.assertRaises(SystemExit) as exit_context:
                    self.status(flag, "value")
                self.assertEqual(exit_context.exception.code, 2)
                self.assertIn("--session-id and --turn-id must be provided together", error.getvalue())
        self.assertFalse(self.cache.exists())
