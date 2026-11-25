"""Process Codex memory events and run the isolated synthetic example."""

import argparse
import io
import json
import os
import sys
import tempfile
from pathlib import Path

from harness.memory.activation import activate, active_scope
from harness.memory.agents import ModelRoles
from harness.memory.dispatch import generation_status, process_turn, watch
from harness.memory.events import EventJournal, read_session_history
from harness.memory.general_eval import _unique_object, evaluate, load_suite, trial_inputs
from harness.memory.hook import run
from harness.memory.pipeline import MemoryPipeline, render_review
from harness.memory.retrieval import hints, read


_ROOT = Path(__file__).resolve().parents[2]
_CACHE = _ROOT / ".codex" / "cache" / "project-memory"
_ARMS = ("without_memory", "with_memory")


def _read_json(path):
    with path.open(encoding="utf-8-sig") as stream:
        data = stream.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("input exceeds size limit")
    return json.loads(data, object_pairs_hook=_unique_object)


def _suite_result(suite, trial):
    trials = trial_inputs(suite)
    runs = {arm: trial({key: pair[arm] for key, pair in trials.items()}) for arm in _ARMS}
    if any(not isinstance(result, dict) or result.keys() != trials.keys() for result in runs.values()):
        raise ValueError("trial results do not match the suite")
    observations = {key: {arm: runs[arm][key] for arm in _ARMS} for key in trials}
    return evaluate(suite, observations)


def _demo():
    with tempfile.TemporaryDirectory(prefix="inventoryflow-memory-demo-") as directory:
        root = Path(directory)
        journal_path = root / "events.sqlite"
        for payload in (
            {"hook_event_name": "SessionStart", "source": "startup", "permission_mode": "default"},
            {"hook_event_name": "PostToolUse", "turn_id": "demo-turn",
             "tool_name": "Bash", "tool_use_id": "demo-check"},
            {"hook_event_name": "Stop", "turn_id": "demo-turn"},
        ):
            payload["session_id"] = "demo-session"
            run(io.BytesIO(json.dumps(payload).encode()), sys.stderr, True, journal_path)
        journal = EventJournal(journal_path)
        print(f"Before terminal confirmation: {len(journal.pending())} pending Turn jobs")
        journal.record_runtime({"method": "turn/completed", "params": {
            "threadId": "demo-session", "turn": {"id": "demo-turn", "status": "completed"},
        }})
        jobs = journal.pending()
        print(f"After terminal confirmation: {len(jobs)} pending jobs")
        job = next(job for job in jobs if job["kind"] == "turn")
        events = journal.evidence(job)
        pipeline = MemoryPipeline(root / "memory.sqlite", synthetic=True)
        transcripts = "Synthetic private reviewer input. The targeted Python check finished."
        changes = [{"path": "tools/verify.py", "operation": "create", "before": None,
                    "after": "print('verification passed')\n"}]

        def generator(payload):
            assert "transcript" not in payload and "suites" not in payload
            return {"summary": "Run the focused verification entry for changes to the tooling module.",
                    "purpose": "Preserve a repeatable verification step for the next turn.",
                    "evidence_refs": [event["id"] for event in payload["events"]
                                      if event["hook"] == "PostToolUse"],
                    "expires_at": None, "screening": {
                        "duplicate": False, "valuable": True, "pollution": False, "semantic_ok": True,
                    }}

        def reviewer(payload):
            assert payload["transcript"] == transcripts
            assert payload["suites"]["general"]["status"] == "passed"
            assert payload["suites"]["hidden"]["status"] == "passed"
            return {"decision": "approve", "action": "append", "target_id": None,
                    "expected_revision": None, "reason": "Synthetic transcript and event evidence agree."}

        suite = load_suite()

        def fixture_result(case_suite):
            return evaluate(case_suite, {
                case["id"]: {arm: {"actions": list(case["required"]), "memory_ids": []} for arm in _ARMS}
                for case in case_suite["cases"]
            })

        general = fixture_result(suite)
        hidden_demo = fixture_result(dict(suite, id="synthetic-demo-only", cases=suite["cases"][:1]))
        waiting = pipeline.process(job, events, "tooling", generator, reviewer, transcripts,
                                   lambda: {"general": general, "hidden": None}, changes)
        print(f"Without hidden suite: {waiting['status']}, active memories = {len(pipeline.active('tooling'))}")
        result = pipeline.process(job, events, "tooling", generator, reviewer, transcripts,
                                  lambda: {"general": general, "hidden": hidden_demo}, changes)
        print(f"After both synthetic suites: {result['status']}, active memories = {len(pipeline.active('tooling'))}")
        print(render_review(result))
        history = journal.session_history("demo-session")
        print("Session history:", ", ".join(row["transition"] for row in history))
        journal.start_turn("demo-session", "next-turn")
        journal.record_hook({"hook": "Stop", "session_id": "demo-session", "turn_id": "next-turn"})
        journal.confirm_turn("demo-session", "next-turn", "completed")
        next_job = journal.turn_job("demo-session", "next-turn")
        next_events = journal.evidence(next_job)

        def next_generator(payload):
            if "memory_search" not in payload:
                return {"memory_query": "verification"}
            previous = payload["memory_search"]
            assert len(previous) == 1 and previous[0]["version"] == 1
            return {"summary": previous[0]["summary"], "purpose": previous[0]["purpose"],
                    "evidence_refs": [next_events[-1]["id"]], "expires_at": None,
                    "screening": {"duplicate": True, "valuable": True, "pollution": False,
                                  "semantic_ok": True}}

        next_result = pipeline.process(next_job, next_events, "tooling", next_generator, reviewer,
                                       transcripts, lambda: {})
        print(f"Next Turn candidate: searched for approved v1 on demand, duplicate {next_result['status']}")


def _formal(args):
    if not (_CACHE / "events.sqlite").is_file():
        raise ValueError("no captured event journal")
    evidence = _read_json(args.evidence)
    if not isinstance(evidence, dict) or set(evidence) != {"session_id", "transcript", "changes_by_turn"}:
        raise ValueError("evidence requires session_id, transcript and changes_by_turn")
    transcript = evidence["transcript"]
    if not isinstance(transcript, str) or not transcript.strip():
        raise ValueError("review transcript is missing")
    if not isinstance(evidence["changes_by_turn"], dict):
        raise ValueError("changes_by_turn must be an object")
    journal = EventJournal(_CACHE / "events.sqlite")
    pipeline = MemoryPipeline(_CACHE / "formal.sqlite")
    general = load_suite()
    hidden = _read_json(args.hidden_suite) if args.hidden_suite else None
    if hidden is not None and hidden.get("id") == general["id"]:
        raise ValueError("hidden suite must have its own identity")

    def run_suites(roles):
        return {"general": _suite_result(general, roles.trial),
                "hidden": _suite_result(hidden, roles.trial) if hidden else None}

    reports = _CACHE / "reviews"
    reports.mkdir(exist_ok=True)
    for job in journal.pending():
        if job["session_id"] != evidence["session_id"]:
            continue
        model = journal.turn_model(job["session_id"], job["turn_id"])
        if model is None:
            print(f"{job['id']} blocked_source_model")
            continue
        roles = ModelRoles(model)
        events = journal.evidence(job)
        changes = evidence["changes_by_turn"].get(job["turn_id"], []) if job["kind"] == "turn" else []
        report = pipeline.process(job, events, args.scope, roles.generate, roles.review, transcript,
                                  lambda: run_suites(roles), changes)
        report_path = reports / f"{job['id']}.md"
        temporary = reports / f"{job['id']}.{os.getpid()}.tmp"
        temporary.write_text(render_review(report), encoding="utf-8")
        temporary.replace(report_path)
        print(f"{job['id']} {report['status']} {report_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("demo", help="run with synthetic roles and a temporary memory database")
    notify = commands.add_parser("notify", help="accept a Codex turn completion notification")
    notify.add_argument("payload")
    dispatch = commands.add_parser("dispatch", help="stage a candidate for one confirmed Turn")
    dispatch.add_argument("session_id")
    dispatch.add_argument("turn_id")
    dispatch.add_argument("--transcript", type=Path)
    status = commands.add_parser("generation-status", help="show recent attempts or one exact Turn")
    status.add_argument("--session-id", help="session to look up, requires --turn-id")
    status.add_argument("--turn-id", help="Turn to look up, requires --session-id")
    history = commands.add_parser("session-history", help="read one session state timeline")
    history.add_argument("session_id")
    commands.add_parser("runtime", help="read trusted app-server JSONL completion events from stdin")
    process = commands.add_parser("process", help="process a captured session with tool-free agents")
    process.add_argument("--scope")
    process.add_argument("--evidence", type=Path, required=True)
    process.add_argument("--hidden-suite", type=Path)
    enable = commands.add_parser("enable", help="activate the formal store for this worktree")
    enable.add_argument("--scope", default="project")
    search = commands.add_parser("search", help="find relevant approved memory summaries")
    search.add_argument("query")
    show = commands.add_parser("show", help="open an approved memory by ID")
    show.add_argument("memory_id")
    args = parser.parse_args()
    try:
        if args.command == "enable":
            activate(_CACHE, args.scope)
            print(f"Formal project memory enabled for scope {args.scope}: {_CACHE / 'formal.sqlite'}")
        elif args.command in ("search", "show"):
            scope = active_scope(_CACHE)
            if scope is None:
                raise ValueError("formal project memory is not enabled")
            records = MemoryPipeline(_CACHE / "formal.sqlite", read_only=True).active(scope)
            result = hints(records, args.query) if args.command == "search" else read(records, args.memory_id)
            print(json.dumps(result, indent=2, ensure_ascii=True))
        elif args.command == "demo":
            _demo()
        elif args.command == "session-history":
            entries = read_session_history(_CACHE / "events.sqlite", args.session_id)
            print(json.dumps(entries, indent=2, ensure_ascii=True))
        elif args.command == "generation-status":
            result = generation_status(_CACHE, session_id=args.session_id, turn_id=args.turn_id)
            print(json.dumps(result, indent=2))
        elif args.command == "dispatch":
            status = watch(_ROOT, _CACHE, args.session_id, args.turn_id, args.transcript)
            print(status or "awaiting_terminal")
        elif args.command == "notify":
            if active_scope(_CACHE) is None and os.environ.get("INVENTORYFLOW_MEMORY_CAPTURE") != "metadata":
                return
            notice = json.loads(args.payload, object_pairs_hook=_unique_object)
            if notice.get("type") == "agent-turn-complete" and Path(notice.get("cwd", "")).resolve().is_relative_to(_ROOT):
                _CACHE.mkdir(parents=True, exist_ok=True)
                EventJournal(_CACHE / "events.sqlite").confirm_turn(
                    notice.get("thread-id"), notice.get("turn-id"), "completed"
                )
                process_turn(_CACHE, notice["thread-id"], notice["turn-id"])
        elif args.command == "runtime":
            if active_scope(_CACHE) is None and os.environ.get("INVENTORYFLOW_MEMORY_CAPTURE") != "metadata":
                raise ValueError("capture is disabled")
            _CACHE.mkdir(parents=True, exist_ok=True)
            journal = EventJournal(_CACHE / "events.sqlite")
            for line in sys.stdin:
                event = json.loads(line, object_pairs_hook=_unique_object)
                if event.get("method") == "turn/completed":
                    journal.record_runtime(event)
                    params = event["params"]
                    process_turn(_CACHE, params["threadId"], params["turn"]["id"])
                elif event.get("method") == "turn/started":
                    params = event["params"]
                    journal.start_turn(params["threadId"], params["turn"]["id"])
                elif event.get("method") == "inventoryflow/turn-model":
                    params = event["params"]
                    journal.observe_turn_model(params["session_id"], params["turn_id"], params["model"])
                    process_turn(_CACHE, params["session_id"], params["turn_id"])
                elif event.get("method") == "inventoryflow/session-transition":
                    transition = event["params"]
                    journal.confirm_session_transition(
                        transition["session_id"], transition["source_event_id"], transition["outcome"]
                    )
        else:
            scope = active_scope(_CACHE)
            if scope is None:
                raise ValueError("formal project memory is not enabled")
            if args.scope is not None and args.scope != scope:
                raise ValueError("requested scope does not match this worktree's activation")
            args.scope = scope
            _formal(args)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
