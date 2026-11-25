import json
import unittest

from harness.memory.agents import ModelRoles
from harness.memory.checks import inspect_changes


class FixtureRpc:
    def __init__(self, model="source-model", tool_item=False):
        self.model = model
        self.sent = []
        item = {"type": "commandExecution"} if tool_item else {"type": "agentMessage", "text": "{}"}
        self.events = iter([
            {"method": "item/completed", "params": {"threadId": "fresh-thread", "item": item}},
            {"method": "turn/completed", "params": {"threadId": "fresh-thread",
                                                   "turn": {"status": "completed"}}},
        ])

    def send(self, method, params, request_id=None):
        self.sent.append((method, params))

    def result(self, request_id):
        return {} if request_id == 1 else {"model": self.model, "thread": {"id": "fresh-thread"}}

    def receive(self):
        return next(self.events)


class RoleTests(unittest.TestCase):
    def test_role_reuses_exact_model_and_disables_environment(self):
        roles = ModelRoles("source-model")
        rpc = FixtureRpc()
        data = {"events": ["local"]}
        self.assertEqual(roles._run_thread(rpc, "empty-workspace", "generator", json.dumps(data)), {})
        requests = dict(rpc.sent)
        thread, turn = requests["thread/start"], requests["turn/start"]
        self.assertEqual(thread["model"], "source-model")
        self.assertTrue(thread["ephemeral"])
        self.assertEqual(thread["environments"], [])
        self.assertEqual(thread["dynamicTools"], [])
        self.assertEqual(turn["environments"], [])
        self.assertEqual(json.loads(turn["input"][0]["text"]), data)
        self.assertNotIn("previous_response_id", str(requests))

    def test_role_rejects_model_substitution_and_non_text_items(self):
        roles = ModelRoles("source-model")
        discordant = FixtureRpc(model="other-model")
        with self.assertRaisesRegex(ValueError, "did not select"):
            roles._run_thread(discordant, "empty", "generator", "{}")
        self.assertNotIn("turn/start", dict(discordant.sent))
        with self.assertRaisesRegex(ValueError, "non-text"):
            roles._run_thread(FixtureRpc(tool_item=True), "empty", "generator", "{}")

    def test_snapshot_checks_keep_failed_and_unknown_distinct(self):
        result = inspect_changes([
            {"path": "a.py", "operation": "modify", "before": "x=1", "after": "x="},
            {"path": "b.java", "operation": "create", "before": None, "after": "class B {}"},
        ])
        self.assertEqual(result["file_existence"], "passed")
        self.assertEqual(result["generated_code_syntax"], "failed")
        self.assertEqual([row["syntax"] for row in result["changes"]], ["failed", "unknown"])
        self.assertNotIn("x=1", str(result))
        with self.assertRaises(ValueError):
            inspect_changes([{"path": "../outside.py", "operation": "delete",
                              "before": "x=1", "after": None}])
