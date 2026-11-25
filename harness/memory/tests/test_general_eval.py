import unittest

from harness.memory.general_eval import evaluate, load_suite, trial_inputs


class GeneralEvalTests(unittest.TestCase):
    def setUp(self):
        self.suite = load_suite()

    def results(self):
        return {
            case["id"]: {
                "without_memory": {"actions": case["required"] + case["discovery"], "memory_ids": []},
                "with_memory": {"actions": list(case["required"]), "memory_ids": []},
            }
            for case in self.suite["cases"]
        }

    def test_trial_inputs_hold_task_constant_and_withhold_grader(self):
        trials = trial_inputs(self.suite)
        self.assertGreaterEqual(len(trials), 8)
        for pair in trials.values():
            baseline = dict(pair["without_memory"])
            treatment = dict(pair["with_memory"])
            self.assertEqual(baseline.pop("memories"), [])
            self.assertTrue(treatment.pop("memories"))
            self.assertEqual(baseline, treatment)
            self.assertNotIn("required", treatment)
            self.assertNotIn("forbidden", treatment)

    def test_measures_improvement_against_valid_baseline(self):
        report = evaluate(self.suite, self.results())
        self.assertEqual(report["status"], "passed")
        self.assertEqual(report["summary"]["pass_delta"], 0)
        self.assertGreater(report["summary"]["discovery_steps_saved_on_joint_passes"], 0)
        self.assertEqual(len(report["suite_sha256"]), 64)

    def test_rejects_a_regression_even_if_other_cases_improve(self):
        observations = self.results()
        case = next(case for case in self.suite["cases"] if case["forbidden"])
        observations[case["id"]]["with_memory"]["actions"].append(case["forbidden"][0])
        report = evaluate(self.suite, observations)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["summary"]["regressions"], 1)

    def test_incomplete_or_unknown_observations_cannot_pass(self):
        observations = self.results()
        observations.pop(self.suite["cases"][0]["id"])
        with self.assertRaises(ValueError):
            evaluate(self.suite, observations)
        observations = self.results()
        result = next(iter(observations.values()))
        result["without_memory"]["memory_ids"] = ["unavailable"]
        with self.assertRaises(ValueError):
            evaluate(self.suite, observations)

    def test_step_reduction_is_not_credited_when_either_arm_fails(self):
        observations = self.results()
        case = next(case for case in self.suite["cases"] if case["discovery"])
        observations[case["id"]]["with_memory"]["actions"] = []
        report = evaluate(self.suite, observations)
        row = next(row for row in report["cases"] if row["id"] == case["id"])
        self.assertIsNone(row["discovery_steps_saved"])
