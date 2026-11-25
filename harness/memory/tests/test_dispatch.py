import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from unittest.mock import patch
from pathlib import Path

from harness.memory.activation import activate
from harness.memory.dispatch import generation_status, process_turn, terminal_receipt
from harness.memory.events import EventJournal, project_hook


class DispatchTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.cache = Path(temp.name)
        activate(self.cache, "project")
        self.journal = EventJournal(self.cache / "events.sqlite")
        self.journal.record_hook(project_hook({
            "hook_event_name": "Stop", "session_id": "session-a", "turn_id": "turn-a",
        }))
        self.inputs = []

    def generator(self, inputs):
        self.inputs.append(inputs)
        return {"summary": "A focused verification step.", "purpose": "Handoff", "expires_at": None,
                "evidence_refs": [inputs["events"][0]["id"]],
                "screening": {"duplicate": False, "valuable": True, "pollution": False,
                              "semantic_ok": True}}

    def test_terminal_triggers_one_staged_candidate_without_reviewer(self):
        self.assertIsNone(process_turn(self.cache, "session-a", "turn-a", self.generator))
        self.journal.confirm_turn("session-a", "turn-a", "completed")
        for _ in range(2):
            self.assertEqual(process_turn(self.cache, "session-a", "turn-a", self.generator),
                             "awaiting_evaluation")
        self.assertEqual(len(self.inputs), 1)
        self.assertNotIn("transcript", self.inputs[0])

    def test_missing_generator_stays_blocked_and_can_retry(self):
        self.journal.confirm_turn("session-a", "turn-a", "completed")
        def unavailable(_):
            raise ValueError("private failure")
        self.assertEqual(process_turn(self.cache, "session-a", "turn-a", unavailable), "generation_failed")
        self.assertEqual(generation_status(self.cache)[0]["status"], "generation_failed")
        self.assertEqual(process_turn(self.cache, "session-a", "turn-a", self.generator),
                         "awaiting_evaluation")

    def test_terminal_parser_requires_matching_root_turn_and_session(self):
        log = self.cache / "event.jsonl"
        def write(turn_id, root_turn_id, session_id="session-a"):
            data = [{"type": "session_meta", "payload": {"id": session_id, "cwd": str(self.cache)}},
                    {"type": "turn_context", "payload": {"model": "same-model", "turn_id": turn_id,
                                                        "root_turn_id": root_turn_id}},
                    {"type": "event_msg", "payload": {"type": "task_complete", "turn_id": turn_id,
                                                     "root_turn_id": root_turn_id}}]
            log.write_text("".join(json.dumps(row) + "\n" for row in data), encoding="utf-8")
        write("other", "turn-a")
        self.assertIsNone(terminal_receipt(log, self.cache, "session-a", "turn-a"))
        write("turn-a", "turn-a", "other")
        self.assertIsNone(terminal_receipt(log, self.cache, "session-a", "turn-a"))
        write("turn-a", "turn-a")
        self.assertEqual(terminal_receipt(log, self.cache, "session-a", "turn-a"), ("completed", "same-model"))

    def test_duplicate_terminal_delivery_does_not_call_generator_twice(self):
        self.journal.confirm_turn("session-a", "turn-a", "completed")
        entered = Event()
        released = Event()

        def slow_generator(inputs):
            entered.set()
            if not released.wait(5):
                raise TimeoutError("test generator was not released")
            return self.generator(inputs)

        with ThreadPoolExecutor(max_workers=1) as executor:
            first = executor.submit(process_turn, self.cache, "session-a", "turn-a", slow_generator)
            try:
                self.assertTrue(entered.wait(5))
                self.assertEqual(process_turn(self.cache, "session-a", "turn-a", self.generator),
                                 "generating")
            finally:
                released.set()
            self.assertEqual(first.result(timeout=5), "awaiting_evaluation")
        self.assertEqual(len(self.inputs), 1)

    def test_automatic_generator_uses_only_the_recorded_source_model(self):
        self.journal.confirm_turn("session-a", "turn-a", "completed")
        with patch("harness.memory.dispatch.ModelRoles", wraps=None) as roles:
            roles.side_effect = ValueError("unknown model")
            self.assertEqual(process_turn(self.cache, "session-a", "turn-a"), "blocked_source_model")
            roles.assert_called_once_with(None)
        self.journal.observe_turn_model("session-a", "turn-a", "active-model")
        with patch("harness.memory.dispatch.ModelRoles") as roles:
            roles.return_value.generate = self.generator
            self.assertEqual(process_turn(self.cache, "session-a", "turn-a"), "awaiting_evaluation")
            roles.assert_called_once_with("active-model")
