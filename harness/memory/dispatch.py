"""Complete a captured Turn and stage its candidate with the generator role."""

import json
import os
import sqlite3
import subprocess
import sys
import time
from contextlib import closing
from pathlib import Path

from harness.memory.activation import active_scope
from harness.memory.agents import ModelRoles
from harness.memory.events import EventJournal
from harness.memory.pipeline import MemoryPipeline, render_review


def _open_status(cache):
    connection = sqlite3.connect(cache / "generation.sqlite")
    connection.row_factory = sqlite3.Row
    connection.execute("""
        CREATE TABLE IF NOT EXISTS generation (
            job_id TEXT PRIMARY KEY, session_id TEXT NOT NULL, turn_id TEXT NOT NULL,
            status TEXT NOT NULL, updated_at REAL NOT NULL
        )
    """)
    return connection


def _read_status_rows(database, query, parameters=()):
    if not database.is_file():
        return []
    with closing(sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True)) as connection:
        connection.row_factory = sqlite3.Row
        return connection.execute(query, parameters).fetchall()


def generation_status(cache, *, session_id=None, turn_id=None):
    """Read recent attempts or the status of one exact session and Turn."""
    if (session_id is None) != (turn_id is None):
        raise ValueError("--session-id and --turn-id must be provided together")
    database = cache / "generation.sqlite"
    if session_id is None:
        return [dict(row) for row in _read_status_rows(database, """
            SELECT job_id, session_id, turn_id, status, updated_at
            FROM generation ORDER BY updated_at DESC LIMIT 20
        """)]

    key = (session_id, turn_id)
    evidence = _read_status_rows(cache / "events.sqlite", """
        WITH requested(session_id, turn_id) AS (VALUES (?, ?))
        SELECT turn_model.model, job.id AS job_id, EXISTS (
            SELECT 1 FROM event
            WHERE event.session_id = requested.session_id AND event.turn_id = requested.turn_id
              AND hook IN ('Stop', 'Interrupt')
        ) AS has_closing_hook
        FROM requested
        LEFT JOIN turn_model USING (session_id, turn_id)
        LEFT JOIN job ON job.session_id = requested.session_id AND job.turn_id = requested.turn_id
                     AND job.kind = 'turn'
    """, key)
    attempts = _read_status_rows(database, """
        SELECT job_id, status FROM generation WHERE session_id = ? AND turn_id = ?
        ORDER BY updated_at DESC LIMIT 1
    """, key)
    turn = evidence[0] if evidence else {"model": None, "job_id": None, "has_closing_hook": False}
    job_id = turn["job_id"]
    if attempts:
        job_id, status = attempts[0]
    elif job_id is not None:
        status = "queued"
    elif turn["has_closing_hook"]:
        status = "awaiting_terminal"
    else:
        return None
    return {"session_id": session_id, "turn_id": turn_id, "status": status,
            "model": turn["model"], "job_id": job_id}


def _set_status(cache, job, status):
    with closing(_open_status(cache)) as connection, connection:
        connection.execute("UPDATE generation SET status = ?, updated_at = ? WHERE job_id = ?",
                           (status, time.time(), job["id"]))


def process_turn(cache, session_id, turn_id, generator=None):
    scope = active_scope(cache)
    if scope is None or not (cache / "events.sqlite").is_file():
        return None
    journal = EventJournal(cache / "events.sqlite")
    job = journal.turn_job(session_id, turn_id)
    if job is None:
        return None
    pipeline = MemoryPipeline(cache / "formal.sqlite")
    with closing(_open_status(cache)) as connection, connection:
        connection.execute("BEGIN IMMEDIATE")
        previous = connection.execute("SELECT status, updated_at FROM generation WHERE job_id = ?",
                                      (job["id"],)).fetchone()
        if previous and previous["status"] in ("awaiting_evaluation", "approved", "rejected", "skipped"):
            return previous["status"]
        now = time.time()
        if previous and previous["status"] == "generating" and previous["updated_at"] > now - 600:
            return "generating"
        connection.execute("""INSERT INTO generation VALUES (?, ?, ?, ?, ?)
                              ON CONFLICT(job_id) DO UPDATE SET status = excluded.status,
                              updated_at = excluded.updated_at""",
                           (job["id"], session_id, turn_id, "generating", now))

    if generator is None:
        try:
            generator = ModelRoles(journal.turn_model(session_id, turn_id)).generate
        except ValueError:
            status = "blocked_source_model"
            _set_status(cache, job, status)
            return status

    try:
        events = journal.evidence(job)
        report = pipeline.process(job, events, scope, generator, None, None,
                                  lambda: {"general": None, "hidden": None})
        reports = cache / "reviews"
        reports.mkdir(exist_ok=True)
        output = reports / f"{job['id']}.md"
        temporary = reports / f"{job['id']}.{os.getpid()}.tmp"
        temporary.write_text(render_review(report), encoding="utf-8")
        temporary.replace(output)
        status = report["status"]
    except (ValueError, OSError, sqlite3.Error, TypeError, KeyError):
        status = "generation_failed"
    _set_status(cache, job, status)
    return status


def terminal_receipt(transcript, checkout, session_id, turn_id):
    """Read matching terminal metadata only, never retaining transcript content."""
    with transcript.open(encoding="utf-8-sig") as stream:
        first = stream.readline()
        if not first.endswith("\n"):
            return None
        header = json.loads(first)
        meta = header.get("payload", {})
        if header.get("type") != "session_meta" or meta.get("id") != session_id:
            return None
        cwd = meta.get("cwd")
        if not isinstance(cwd, str) or not Path(cwd).is_absolute() or not Path(cwd).resolve().is_relative_to(checkout):
            return None
        model = None
        for line in stream:
            if not line.endswith("\n"):
                break
            record = json.loads(line)
            payload = record.get("payload", {})
            if payload.get("turn_id") != turn_id or payload.get("root_turn_id") != turn_id:
                continue
            if record.get("type") == "turn_context" and isinstance(payload.get("model"), str):
                model = payload["model"]
            if record.get("type") == "event_msg":
                if payload.get("type") == "task_complete":
                    return "completed", model
                if payload.get("type") == "turn_aborted":
                    return "interrupted", model
    return None


def _session_log(value):
    if not isinstance(value, str) or not value:
        return None
    path = Path(value)
    if not path.is_absolute() or path.suffix != ".jsonl" or not path.name.startswith("rollout-"):
        return None
    root = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").resolve() / "sessions"
    path = path.resolve()
    return path if path.is_relative_to(root.resolve()) else None


def launch_watch(checkout, event, raw):
    if event["hook"] not in ("Stop", "Interrupt"):
        return
    transcript = _session_log(raw.get("transcript_path"))
    args = [sys.executable, "-B", "-m", "harness.memory.cli", "dispatch",
            event["session_id"], event["turn_id"]]
    if transcript is not None:
        args.extend(("--transcript", str(transcript)))
    options = {}
    if os.name == "nt":
        options["creationflags"] = subprocess.DETACHED_PROCESS
    else:
        options["start_new_session"] = True
    subprocess.Popen(args, cwd=checkout, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, **options)


def watch(checkout, cache, session_id, turn_id, transcript=None):
    if transcript is None:
        return process_turn(cache, session_id, turn_id)
    path = _session_log(str(transcript))
    if path is None:
        raise ValueError("unrecognized Codex session log")
    # Existing synchronous Stop checks may run for up to ten minutes.
    deadline = time.monotonic() + 660
    last_signature = None
    while time.monotonic() < deadline:
        try:
            stat = path.stat()
            signature = (stat.st_size, stat.st_mtime_ns)
            if signature == last_signature:
                time.sleep(0.5)
                continue
            receipt = terminal_receipt(path, checkout, session_id, turn_id)
            last_signature = signature
        except (OSError, ValueError):
            receipt = None
        if receipt is not None:
            outcome, model = receipt
            journal = EventJournal(cache / "events.sqlite")
            if model is not None:
                journal.observe_turn_model(session_id, turn_id, model)
            if journal.turn_job(session_id, turn_id) is None:
                journal.confirm_turn(session_id, turn_id, outcome)
            return process_turn(cache, session_id, turn_id)
        time.sleep(0.5)
    return None
