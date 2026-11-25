import io
import json
import tempfile
import unittest
from pathlib import Path

from harness.memory.events import EventJournal
from harness.memory.hook import run


class HookTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.database = Path(temp.name) / "local" / "events.sqlite"
        self.diagnostics = io.StringIO()

    def invoke(self, enabled, data):
        return run(io.BytesIO(data), self.diagnostics, enabled, self.database)

    def test_disabled_hook_does_not_read_input_or_create_state(self):
        stream = io.BytesIO(b"invalid JSON")
        self.assertEqual(run(stream, self.diagnostics, False, self.database), 0)
        self.assertEqual(stream.tell(), 0)
        self.assertFalse(self.database.exists())

    def test_enabled_hook_appends_session_history(self):
        record = {"hook_event_name": "SessionStart", "session_id": "session-a",
                  "turn_id": "turn-a", "source": "startup", "prompt": "private"}
        self.assertEqual(self.invoke(True, json.dumps(record).encode()), 0)
        self.assertEqual(self.diagnostics.getvalue(), "")
        self.assertEqual(EventJournal(self.database).session_history("session-a")[0]["transition"], "SessionStart")
        self.assertNotIn(b"private", self.database.read_bytes())

    def test_invalid_payload_is_advisory_and_does_not_echo_input(self):
        self.assertEqual(self.invoke(True, b"invalid input with private text"), 0)
        self.assertIn("Failure reason:", self.diagnostics.getvalue())
        self.assertNotIn("private text", self.diagnostics.getvalue())
        self.assertFalse(self.database.exists())
