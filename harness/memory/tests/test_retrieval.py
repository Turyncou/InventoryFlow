import unittest

from harness.memory.retrieval import disclose, hints, read


BODY = {"summary": "Targeted verification. " + "Final detail. " * 35,
        "purpose": "Reuse the test command", "evidence_refs": ["event-a"], "expires_at": None}
RECORD = {"id": "memory-a", "version": 2, "revision": 3, "state": "active", "body": BODY}


class RetrievalTests(unittest.TestCase):
    def test_search_and_detail_are_separate(self):
        matches = hints([RECORD], "VERIFICATION test")
        self.assertEqual(len(matches), 1)
        self.assertLess(len(matches[0]["summary"]), len(BODY["summary"]))
        self.assertNotIn("event-a", str(matches))
        self.assertEqual(read([RECORD], "memory-a")["evidence_refs"], ["event-a"])
        self.assertEqual(hints([RECORD], "unrelated"), [])

    def test_agent_must_ask_before_store_access_and_then_request_detail(self):
        visits = []
        data_requests = []

        def agent(argument):
            visits.append(argument)
            return [{"memory_query": "test"}, {"memory_ids": ["memory-a"]},
                    {"candidate": "result"}][len(visits) - 1]

        def records():
            data_requests.append("read")
            return [RECORD]

        self.assertEqual(disclose(agent, {"task": "verify"}, records), {"candidate": "result"})
        self.assertEqual(visits[0], {"task": "verify"})
        self.assertNotIn("event-a", str(visits[1]))
        self.assertIn("event-a", str(visits[2]))
        self.assertEqual(data_requests, ["read"])

    def test_no_query_means_no_store_access_and_no_id_guessing(self):
        def forbidden():
            self.fail("memory was accessed without a query")
        self.assertEqual(disclose(lambda _: {"status": "ready"}, {}, forbidden), {"status": "ready"})
        with self.assertRaises(ValueError):
            disclose(lambda _: {"memory_ids": ["memory-a"]}, {}, forbidden)
