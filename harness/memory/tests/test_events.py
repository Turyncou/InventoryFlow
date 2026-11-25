import tempfile
import unittest
from pathlib import Path

from harness.memory.events import EventJournal, project_hook


class EventTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.journal = EventJournal(Path(self.temp.name) / "events.sqlite")

    def hook(self, name, **fields):
        return project_hook({"session_id": "session-a", "hook_event_name": name, **fields})

    def test_hook_only_keeps_allowlisted_metadata(self):
        hook = self.hook("PostToolUse", turn_id="turn-a", tool_use_id="call-a",
                         tool_name="Bash", tool_input={"command": "private"},
                         tool_response={"stdout": "private"}, transcript_path="private")
        self.assertEqual(hook["tool_name"], "Bash")
        self.assertNotIn("private", str(hook))
        self.assertEqual(hook["call_id"], "call-a")

    def test_missing_identity_is_rejected(self):
        with self.assertRaises(ValueError):
            self.hook("Stop")

    def test_stop_attempt_and_confirmed_terminal_are_separate(self):
        self.journal.record_hook(self.hook("Stop", turn_id="turn-a"))
        self.assertEqual(self.journal.pending(), [])
        self.journal.confirm_turn("session-a", "turn-a", "completed")
        self.journal.record_hook(self.hook("Stop", turn_id="turn-a", stop_hook_active=True))
        self.journal.confirm_turn("session-a", "turn-a", "completed")
        jobs = self.journal.pending()
        self.assertEqual([(job["kind"], job["state_version"]) for job in jobs],
                         [("turn", None)])

    def test_confirmation_can_precede_hook_but_cannot_trigger_alone(self):
        self.journal.confirm_turn("session-a", "turn-a", "failed")
        self.assertEqual(self.journal.pending(), [])
        self.journal.record_hook(self.hook("Stop", turn_id="turn-a"))
        self.assertEqual([job["outcome"] for job in self.journal.pending()], ["failed"])

    def test_interrupt_requires_terminal_confirmation(self):
        self.journal.record_hook(self.hook("Interrupt", turn_id="turn-a"))
        self.assertEqual(self.journal.pending(), [])
        self.journal.confirm_turn("session-a", "turn-a", "interrupted")
        self.assertEqual(len(self.journal.pending()), 1)

    def test_session_replay_and_state_change(self):
        start = self.hook("SessionStart", turn_id="turn-a", source="startup")
        self.journal.record_hook(start)
        self.journal.record_hook(start)
        self.journal.record_hook(self.hook("SubagentStart", turn_id="turn-a",
                                           agent_id="agent-a", agent_type="worker"))
        self.journal.record_hook(self.hook("SubagentStop", turn_id="turn-a",
                                           agent_id="agent-a", stop_hook_active=True))
        self.assertEqual([row["version"] for row in self.journal.session_history("session-a")], [1, 2])
        self.journal.record_hook(self.hook("SessionEnd", reason="other"))
        self.assertEqual([row["version"] for row in self.journal.session_history("session-a")], [1, 2, 3])

    def test_session_start_supports_documented_payload_without_turn_id(self):
        self.journal.record_hook(self.hook("SessionStart", source="startup"))
        self.journal.record_hook(self.hook("SessionEnd", reason="other"))
        self.journal.record_hook(self.hook("SessionStart", source="resume"))
        self.journal.record_hook(self.hook("SessionEnd", reason="other"))
        self.journal.record_hook(self.hook("SessionStart", source="resume"))
        self.assertEqual([row["version"] for row in self.journal.session_history("session-a")],
                         [1, 2, 3, 4, 5])

    def test_journal_revalidates_projected_fields(self):
        hook = self.hook("SessionStart", source="startup", turn_id="turn-a")
        hook["transcript_path"] = "private"
        self.journal.record_hook(hook)
        self.assertNotIn(b"private", self.journal.database.read_bytes())

    def test_runtime_notification_correlates_to_hook_and_ignores_other_thread(self):
        self.journal.record_hook(self.hook("Stop", turn_id="turn-a"))
        def notification(thread_id, status):
            return {"method": "turn/completed", "params": {
                "threadId": thread_id, "turn": {"id": "turn-a", "status": status}
            }}

        self.journal.record_runtime(notification("another-session", "completed"))
        self.assertEqual(self.journal.pending(), [])
        self.journal.record_runtime(notification("session-a", "completed"))
        self.assertEqual(len(self.journal.pending()), 1)

    def test_runtime_rejects_nonterminal_status(self):
        with self.assertRaises(ValueError):
            self.journal.record_runtime({"method": "turn/completed", "params": {
                "threadId": "session-a", "turn": {"id": "turn-a", "status": "inProgress"}
            }})
        self.assertEqual(self.journal.pending(), [])

    def test_permission_request_does_not_imply_grant(self):
        event = self.hook("PermissionRequest", turn_id="turn-a", tool_name="Bash",
                          tool_use_id="call-a")
        self.journal.record_hook(event)
        self.assertEqual(self.journal.pending(), [])

    def test_confirmed_permission_updates_session_once(self):
        start = self.hook("SessionStart", source="startup")
        event = self.hook("PermissionRequest", turn_id="turn-a", tool_name="Bash")
        self.journal.record_hook(start)
        self.journal.record_hook(event)
        self.journal.record_hook(self.hook("SessionEnd", reason="other"))
        request = next(row for row in self.journal.session_history("session-a")
                       if row["transition"] == "PermissionRequest")
        for _ in range(2):
            self.journal.confirm_session_transition("session-a", request["event_id"], "denied")
        with self.assertRaises(ValueError):
            self.journal.confirm_session_transition("session-a", request["event_id"], "granted")
        self.assertEqual(self.journal.pending(), [])
        resolved = self.journal.session_history("session-a")[-1]
        self.assertEqual((resolved["transition"], resolved["outcome"]), ("PermissionResolved", "denied"))
