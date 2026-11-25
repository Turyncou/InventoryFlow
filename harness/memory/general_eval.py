"""Offline paired grader for the public project-memory development suite."""

import argparse
import hashlib
import json
from pathlib import Path


_SUITE = Path(__file__).with_name("evals") / "general-development-v1.json"
_ARMS = ("without_memory", "with_memory")


def load_suite():
    return json.loads(_SUITE.read_text(encoding="utf-8"))


def trial_inputs(suite):
    """Export only the task-facing fields. Keep rubric and expected actions separate."""
    return {
        case["id"]: {
            arm: {
                "task": case["task"],
                "context": case["context"],
                "options": dict(case["options"]),
                "memories": [dict(memory) for memory in case["memories"]]
                if arm == "with_memory" else [],
            }
            for arm in _ARMS
        }
        for case in suite["cases"]
    }


def _strings(values, allowed, field):
    if not isinstance(values, list) or any(
        not isinstance(value, str) or value not in allowed for value in values
    ):
        raise ValueError(f"invalid {field}")
    if len(values) != len(set(values)):
        raise ValueError(f"duplicate {field}")
    return values


def _grade(case, result, has_memory):
    if not isinstance(result, dict) or set(result) != {"actions", "memory_ids"}:
        raise ValueError("each result must contain actions and memory_ids")
    actions = _strings(result["actions"], case["options"], "actions")
    allowed_memories = {memory["id"] for memory in case["memories"]} if has_memory else set()
    references = _strings(result["memory_ids"], allowed_memories, "memory_ids")
    required = case["required"]
    missing = [action for action in required if action not in actions]
    wrong_order = not missing and [action for action in actions if action in required] != required
    forbidden = [action for action in actions if action in case["forbidden"]]
    return {
        "passed": not (missing or wrong_order or forbidden),
        "actions": actions,
        "memory_ids": references,
        "missing_actions": missing,
        "required_order_violated": wrong_order,
        "forbidden_actions": forbidden,
        "discovery_steps": sum(action in case["discovery"] for action in actions),
    }


def evaluate(suite, observations):
    """Score paired observations from an independent assessment workflow."""
    cases = suite["cases"]
    case_ids = {case["id"] for case in cases}
    if not cases or len(case_ids) != len(cases):
        raise ValueError("suite requires unique cases")
    if not isinstance(observations, dict) or set(observations) != case_ids:
        raise ValueError("observations must cover every case exactly once")
    rows = []
    for case in cases:
        pair = observations[case["id"]]
        if not isinstance(pair, dict) or set(pair) != set(_ARMS):
            raise ValueError(f"{case['id']} requires both trial arms")
        baseline = _grade(case, pair["without_memory"], False)
        treatment = _grade(case, pair["with_memory"], True)
        joint_pass = baseline["passed"] and treatment["passed"]
        saved = baseline["discovery_steps"] - treatment["discovery_steps"] if joint_pass else None
        rows.append({
            "id": case["id"],
            "dimension": case["dimension"],
            "without_memory": baseline,
            "with_memory": treatment,
            "discovery_steps_saved": saved,
        })

    baseline_passes = sum(row["without_memory"]["passed"] for row in rows)
    treatment_passes = sum(row["with_memory"]["passed"] for row in rows)
    regressions = sum(row["without_memory"]["passed"] and not row["with_memory"]["passed"]
                      for row in rows)
    comparable = [row["discovery_steps_saved"] for row in rows
                  if row["discovery_steps_saved"] is not None]
    serialized = json.dumps(suite, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return {
        "suite_id": suite["id"],
        "suite_version": suite["version"],
        "suite_sha256": hashlib.sha256(serialized.encode("utf-8")).hexdigest(),
        "status": "passed" if treatment_passes == len(rows) else "failed",
        "summary": {
            "total_cases": len(rows),
            "without_memory_passes": baseline_passes,
            "with_memory_passes": treatment_passes,
            "pass_delta": treatment_passes - baseline_passes,
            "regressions": regressions,
            "joint_passes": len(comparable),
            "discovery_steps_saved_on_joint_passes": sum(comparable),
            "cases_citing_memory": sum(bool(row["with_memory"]["memory_ids"]) for row in rows),
        },
        "cases": rows,
    }


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("inputs", help="export paired task inputs without the rubric")
    score = commands.add_parser("score", help="grade complete paired observations")
    score.add_argument("observations", type=Path)
    args = parser.parse_args()
    suite = load_suite()
    if args.command == "inputs":
        print(json.dumps(trial_inputs(suite), indent=2, ensure_ascii=True))
        return 0
    try:
        observations = json.loads(args.observations.read_text(encoding="utf-8-sig"),
                                  object_pairs_hook=_unique_object)
        report = evaluate(suite, observations)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
