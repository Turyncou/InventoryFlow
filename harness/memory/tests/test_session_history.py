import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from harness.memory.events import EventJournal, project_hook


class SessionHistoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.db = Path(temp.name) / "events.sqlite"
        self.journal = EventJournal(self.db)

    def hook(self, name, **metadata):
        self.journal.record_hook(project_hook({"hook_event_name": name,
                                             "session_id": "session-a", **metadata}))

    def test_lifecycle_is_recorded_in_order_without_model_jobs(self):
        self.hook("SessionStart", source="startup", permission_mode="default")
        self.journal.start_turn("session-a", "turn-a")
        self.journal.confirm_turn("session-a", "turn-a", "completed")
        self.hook("SessionEnd", reason="other")
        self.hook("SessionStart", source="resume", permission_mode="default")
        self.assertEqual(self.journal.pending(), [])
        rows = self.journal.session_history("session-a")
        self.assertEqual([r["version"] for r in rows], [1, 2, 3, 4, 5])
        self.assertEqual([r["event"]["hook"] for r in rows],
                         ["SessionStart", "TurnStarted", "TurnTerminated", "SessionEnd", "SessionStart"])
        self.assertEqual(rows[2]["outcome"], "completed")
        self.assertEqual(self.journal.session_history("another"), [])

    def test_duplicate_terminal_and_stop_do_not_duplicate_history(self):
        self.journal.confirm_turn("session-a", "turn-a", "failed")
        self.hook("Stop", turn_id="turn-a")
        self.journal.confirm_turn("session-a", "turn-a", "failed")
        self.assertEqual(len(self.journal.session_history("session-a")), 1)
        self.assertEqual([job["kind"] for job in self.journal.pending()], ["turn"])

    def test_permission_requests_and_confirmed_outcomes_are_distinct(self):
        self.hook("PermissionRequest", turn_id="turn-a", tool_name="Bash", tool_use_id="call-a")
        request = self.journal.session_history("session-a")[0]
        self.assertIsNone(request["outcome"])
        self.journal.confirm_session_transition("session-a", request["event_id"], "denied")
        rows = self.journal.session_history("session-a")
        self.assertEqual([r["event"]["hook"] for r in rows], ["PermissionRequest", "PermissionResolved"])
        self.assertEqual(rows[-1]["outcome"], "denied")

    def test_legacy_session_rows_preserve_version_and_enter_history_only(self):
        with closing(sqlite3.connect(self.db)) as connection, connection:
            connection.execute("PRAGMA user_version = 0")
            connection.execute("""
                INSERT INTO event (id,session_id,hook,metadata)
                VALUES ('ev','legacy-session','SessionStart','{"hook":"SessionStart"}')
            """)
            connection.execute("""
                INSERT INTO job (id,session_id,kind,trigger_event_id,state_version)
                VALUES ('legacy-job','legacy-session','session','ev',1)
            """)
        for _ in range(2):
            reopened = EventJournal(self.db)
            self.assertEqual(reopened.pending(), [])
            self.assertEqual([r["version"] for r in reopened.session_history("legacy-session")], [1])

    def test_prompt_hook_records_started_once_without_prompt_content(self):
        self.hook("UserPromptSubmit", turn_id="turn-a", prompt="private prompt")
        self.journal.start_turn("session-a", "turn-a")
        rows = self.journal.session_history("session-a")
        self.assertEqual([r["event"]["hook"] for r in rows], ["TurnStarted"])
        self.assertNotIn("private prompt", str(rows))

    def test_distinct_permission_observations_without_call_ids_are_preserved(self):
        for _ in range(2):
            self.hook("PermissionRequest", turn_id="turn-a", tool_name="Bash")
        rows = self.journal.session_history("session-a")
        self.assertEqual([r["transition"] for r in rows], ["PermissionRequest", "PermissionRequest"])
        self.assertNotEqual(rows[0]["event_id"], rows[1]["event_id"])
