"""Local journal for projected Codex lifecycle events and pending memory work."""

import hashlib
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from uuid import uuid4


_HOOK_FIELDS = {
    "SessionStart": ("turn_id", "source", "permission_mode"),
    "SessionEnd": ("reason",),
    "UserPromptSubmit": ("turn_id", "permission_mode"),
    "Stop": ("turn_id", "stop_hook_active"),
    "Interrupt": ("turn_id",),
    "PreToolUse": ("turn_id", "tool_use_id", "tool_name"),
    "PostToolUse": ("turn_id", "tool_use_id", "tool_name"),
    "PermissionRequest": ("turn_id", "tool_use_id", "tool_name", "permission_mode"),
    "SubagentStart": ("turn_id", "agent_id", "agent_type"),
    "SubagentStop": ("turn_id", "agent_id", "agent_type", "stop_hook_active"),
}
_SESSION_HOOKS = {"SessionStart", "SessionEnd", "SubagentStart", "PermissionRequest"}
_TURN_HOOKS = {"Stop", "Interrupt"}
_OUTCOMES = {"completed", "failed", "interrupted"}


def _identifier(value, field):
    if not isinstance(value, str) or not value or len(value) > 256:
        raise ValueError(f"missing or invalid {field}")
    if not value.isprintable() or value != value.strip():
        raise ValueError(f"invalid {field}")
    return value


def project_hook(raw):
    """Select metadata only. Prompts, tool arguments and transcripts stay out."""
    event_name = raw.get("hook_event_name")
    if not isinstance(event_name, str) or event_name not in _HOOK_FIELDS:
        raise ValueError("unsupported hook event")
    projected = {
        "hook": event_name,
        "session_id": _identifier(raw.get("session_id"), "session_id"),
    }
    for field in _HOOK_FIELDS[event_name]:
        value = raw.get(field)
        if value is None:
            continue
        if field == "stop_hook_active":
            if not isinstance(value, bool):
                raise ValueError("invalid stop_hook_active")
        else:
            _identifier(value, field)
        projected["call_id" if field == "tool_use_id" else field] = value
    if event_name not in {"SessionStart", "SessionEnd"}:
        _identifier(projected.get("turn_id"), "turn_id")
    if event_name in {"SubagentStart", "SubagentStop"}:
        _identifier(projected.get("agent_id"), "agent_id")
    if event_name in {"PreToolUse", "PostToolUse"}:
        _identifier(projected.get("call_id"), "tool_use_id")
    return projected


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _key(value):
    return hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


class EventJournal:
    def __init__(self, database: Path):
        self.database = database
        with closing(self._connect()) as connection:
            connection.executescript("""
                CREATE TABLE IF NOT EXISTS event (
                    seq INTEGER PRIMARY KEY,
                    id TEXT UNIQUE NOT NULL,
                    session_id TEXT NOT NULL,
                    turn_id TEXT,
                    hook TEXT NOT NULL,
                    metadata TEXT NOT NULL,
                    recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
                CREATE INDEX IF NOT EXISTS event_lookup ON event (session_id, turn_id, hook);
                CREATE TABLE IF NOT EXISTS turn_model (
                    session_id TEXT NOT NULL, turn_id TEXT NOT NULL, model TEXT NOT NULL,
                    PRIMARY KEY (session_id, turn_id)
                );
                CREATE TABLE IF NOT EXISTS terminal (
                    session_id TEXT NOT NULL,
                    turn_id TEXT NOT NULL,
                    outcome TEXT NOT NULL,
                    PRIMARY KEY (session_id, turn_id)
                );
                CREATE TABLE IF NOT EXISTS job (
                    seq INTEGER PRIMARY KEY,
                    id TEXT UNIQUE NOT NULL,
                    session_id TEXT NOT NULL,
                    kind TEXT NOT NULL,
                    turn_id TEXT,
                    trigger_event_id TEXT NOT NULL,
                    state_version INTEGER,
                    outcome TEXT,
                    UNIQUE (session_id, state_version)
                );
                CREATE TABLE IF NOT EXISTS session_history (
                    session_id TEXT NOT NULL, version INTEGER NOT NULL, event_id TEXT NOT NULL,
                    turn_id TEXT, transition TEXT NOT NULL, outcome TEXT,
                    PRIMARY KEY (session_id, version),
                    UNIQUE (session_id, event_id)
                );
            """)
            if connection.execute("PRAGMA user_version").fetchone()[0] == 0:
                self._migrate_session_history(connection)

    @staticmethod
    def _migrate_session_history(connection):
        with connection:
            connection.execute("BEGIN IMMEDIATE")
            if connection.execute("PRAGMA user_version").fetchone()[0] != 0:
                return
            connection.execute("""
                INSERT INTO session_history
                    (session_id, version, event_id, turn_id, transition, outcome)
                SELECT j.session_id, j.state_version, e.id, j.turn_id,
                    CASE WHEN j.outcome IS NOT NULL THEN 'TurnTerminated' ELSE e.hook END, j.outcome
                FROM job AS j JOIN event AS e ON e.id = j.trigger_event_id
                WHERE j.kind = 'session' AND j.state_version IS NOT NULL
                ON CONFLICT DO NOTHING
            """)
            connection.execute("PRAGMA user_version = 1")

    def _connect(self):
        connection = sqlite3.connect(self.database, timeout=5)
        connection.row_factory = sqlite3.Row
        return connection

    def record_hook(self, event):
        # Revalidate at the journal boundary so arbitrary input is never stored.
        raw = dict(event, hook_event_name=event.get("hook"), tool_use_id=event.get("call_id"))
        event = project_hook(raw)
        session_id = event["session_id"]
        turn_id = event.get("turn_id")
        hook = event["hook"]
        if hook == "UserPromptSubmit":
            self.start_turn(session_id, turn_id, event.get("permission_mode"))
            return

        with closing(self._connect()) as connection, connection:
            connection.execute("BEGIN IMMEDIATE")
            event_id = self._event_key(connection, event)
            inserted = connection.execute(
                """INSERT INTO event (id, session_id, turn_id, hook, metadata)
                   VALUES (?, ?, ?, ?, ?) ON CONFLICT(id) DO NOTHING""",
                (event_id, session_id, turn_id, hook, _canonical(event)),
            ).rowcount
            if inserted and hook in _SESSION_HOOKS:
                self._append_session(connection, session_id, turn_id, event_id, hook)
            if inserted and hook in _TURN_HOOKS:
                self._enqueue_terminal(connection, session_id, turn_id)

    def record_runtime(self, notification):
        """Record app-server completion from the client that owns the session."""
        if notification.get("method") != "turn/completed":
            raise ValueError("unsupported runtime notification")
        params = notification.get("params")
        turn = params.get("turn") if isinstance(params, dict) else None
        if not isinstance(turn, dict):
            raise ValueError("missing runtime turn")
        self.confirm_turn(params.get("threadId"), turn.get("id"), turn.get("status"))

    def confirm_turn(self, session_id, turn_id, outcome):
        """Accept a terminal observation from a correlated runtime adapter."""
        _identifier(session_id, "session_id")
        _identifier(turn_id, "turn_id")
        if outcome not in _OUTCOMES:
            raise ValueError("invalid turn outcome")
        with closing(self._connect()) as connection, connection:
            connection.execute("BEGIN IMMEDIATE")
            inserted = connection.execute(
                """INSERT INTO terminal VALUES (?, ?, ?)
                   ON CONFLICT(session_id, turn_id) DO NOTHING""",
                (session_id, turn_id, outcome),
            ).rowcount
            row = connection.execute(
                "SELECT outcome FROM terminal WHERE session_id = ? AND turn_id = ?",
                (session_id, turn_id),
            ).fetchone()
            if row["outcome"] != outcome:
                raise ValueError("conflicting terminal outcome")
            if inserted:
                self._record_session_state(connection, session_id, turn_id, "TurnTerminated", outcome)
            self._enqueue_terminal(connection, session_id, turn_id)

    def confirm_session_transition(self, session_id, source_event_id, outcome):
        """Resolve a captured approval or child stop using trusted client evidence."""
        _identifier(session_id, "session_id")
        _identifier(source_event_id, "source_event_id")
        rules = {"PermissionRequest": ("PermissionResolved", ("granted", "denied", "cancelled")),
                 "SubagentStop": ("SubagentCompleted", ("completed", "failed", "interrupted"))}
        with closing(self._connect()) as connection, connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT hook, turn_id, metadata FROM event WHERE id = ? AND session_id = ?",
                (source_event_id, session_id),
            ).fetchone()
            if row is None or row["hook"] not in rules:
                raise ValueError("no captured source event for the state change")
            hook, allowed = rules[row["hook"]]
            if outcome not in allowed:
                raise ValueError("invalid session transition outcome")
            event_id = _key([hook, session_id, source_event_id])
            details = dict(json.loads(row["metadata"]), hook=hook, outcome=outcome,
                           source_event_id=source_event_id)
            serialized = _canonical(details)
            existing = connection.execute("SELECT metadata FROM event WHERE id = ?",
                                          (event_id,)).fetchone()
            if existing is not None:
                if existing["metadata"] != serialized:
                    raise ValueError("conflicting session transition outcome")
                return
            connection.execute(
                "INSERT INTO event (id, session_id, turn_id, hook, metadata) VALUES (?, ?, ?, ?, ?)",
                (event_id, session_id, row["turn_id"], hook, serialized),
            )
            self._append_session(connection, session_id, row["turn_id"], event_id, hook, outcome)

    def start_turn(self, session_id, turn_id, permission_mode=None):
        _identifier(session_id, "session_id")
        _identifier(turn_id, "turn_id")
        with closing(self._connect()) as connection, connection:
            connection.execute("BEGIN IMMEDIATE")
            self._record_session_state(connection, session_id, turn_id, "TurnStarted",
                                       permission_mode=permission_mode)

    def session_history(self, session_id):
        return read_session_history(self.database, session_id)

    @classmethod
    def _record_session_state(cls, connection, session_id, turn_id, kind, outcome=None,
                              permission_mode=None):
        event_id = _key([kind, session_id, turn_id])
        data = {"hook": kind, "session_id": session_id, "turn_id": turn_id}
        if permission_mode is not None:
            data["permission_mode"] = _identifier(permission_mode, "permission_mode")
        inserted = connection.execute(
            """INSERT INTO event (id, session_id, turn_id, hook, metadata)
               VALUES (?, ?, ?, ?, ?) ON CONFLICT(id) DO NOTHING""",
            (event_id, session_id, turn_id, kind, _canonical(data)),
        ).rowcount
        if inserted:
            cls._append_session(connection, session_id, turn_id, event_id, kind, outcome)

    @staticmethod
    def _append_session(connection, session_id, turn_id, event_id, kind, outcome=None):
        connection.execute("""
            INSERT INTO session_history (session_id, version, event_id, turn_id, transition, outcome)
            VALUES (?, (SELECT COALESCE(MAX(version), 0) + 1 FROM session_history WHERE session_id = ?),
                    ?, ?, ?, ?)
        """, (session_id, session_id, event_id, turn_id, kind, outcome))

    def pending(self):
        with closing(self._connect()) as connection:
            return [
                dict(row) for row in connection.execute(
                    """SELECT id, session_id, kind, turn_id, trigger_event_id, state_version, outcome
                       FROM job WHERE kind = 'turn' ORDER BY seq"""
                )
            ]

    def observe_turn_model(self, session_id, turn_id, model):
        for field, value in (("session_id", session_id), ("turn_id", turn_id), ("model", model)):
            _identifier(value, field)
        with closing(self._connect()) as connection, connection:
            connection.execute(
                """INSERT INTO turn_model VALUES (?, ?, ?)
                   ON CONFLICT(session_id, turn_id) DO UPDATE SET model = excluded.model""",
                (session_id, turn_id, model),
            )

    def turn_model(self, session_id, turn_id):
        with closing(self._connect()) as connection:
            row = connection.execute(
                """SELECT model FROM turn_model WHERE session_id = ? AND (? IS NULL OR turn_id = ?)
                   ORDER BY rowid DESC LIMIT 1""",
                (session_id, turn_id, turn_id),
            ).fetchone()
        return row["model"] if row else None

    def turn_job(self, session_id, turn_id):
        with closing(self._connect()) as connection:
            row = connection.execute(
                """SELECT id, session_id, kind, turn_id, trigger_event_id, state_version, outcome
                   FROM job WHERE kind = 'turn' AND session_id = ? AND turn_id = ?""",
                (session_id, turn_id),
            ).fetchone()
        return dict(row) if row else None

    def evidence(self, job):
        with closing(self._connect()) as connection:
            rows = connection.execute(
                """SELECT event.id, event.metadata FROM event
                   JOIN event AS boundary ON boundary.id = ?
                   WHERE event.session_id = ? AND event.seq <= boundary.seq
                     AND (? = 'session' OR event.turn_id = ?)
                   ORDER BY event.seq""",
                (job["trigger_event_id"], job["session_id"], job["kind"], job["turn_id"]),
            ).fetchall()
        return [dict(json.loads(row["metadata"]), id=row["id"]) for row in rows]

    @staticmethod
    def _event_key(connection, event):
        hook = event["hook"]
        if hook == "PermissionRequest" and not event.get("call_id"):
            return _key([event, uuid4().hex])
        previous_boundary = {"SessionStart": "SessionEnd", "SessionEnd": "SessionStart"}.get(hook)
        if previous_boundary is None or event.get("turn_id") is not None:
            return _key(event)
        previous = connection.execute(
            """SELECT id FROM event WHERE session_id = ? AND hook = ?
               ORDER BY seq DESC LIMIT 1""",
            (event["session_id"], previous_boundary),
        ).fetchone()
        return _key([event, previous["id"] if previous else None])

    @classmethod
    def _enqueue_terminal(cls, connection, session_id, turn_id):
        matched = connection.execute(
            """SELECT event.id, terminal.outcome FROM terminal
               JOIN event USING (session_id, turn_id)
               WHERE terminal.session_id = ? AND terminal.turn_id = ?
                 AND event.hook IN ('Stop', 'Interrupt')
               ORDER BY event.seq DESC LIMIT 1""",
            (session_id, turn_id),
        ).fetchone()
        if matched:
            connection.execute(
                """INSERT INTO job (id, session_id, kind, turn_id, trigger_event_id, outcome)
                   VALUES (?, ?, 'turn', ?, ?, ?) ON CONFLICT(id) DO NOTHING""",
                (_key(["turn", session_id, ["terminal", turn_id]]), session_id, turn_id,
                 matched["id"], matched["outcome"]),
            )


def read_session_history(database, session_id):
    _identifier(session_id, "session_id")
    if not database.is_file():
        return []
    with closing(sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True)) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute("""
            SELECT h.version, h.event_id, h.turn_id, h.transition, h.outcome,
                   e.recorded_at, e.metadata
            FROM session_history AS h JOIN event AS e ON e.id = h.event_id
            WHERE h.session_id = ? ORDER BY h.version
        """, (session_id,)).fetchall()
    return [
        {"version": row["version"], "event_id": row["event_id"], "turn_id": row["turn_id"],
         "transition": row["transition"], "outcome": row["outcome"],
         "recorded_at": row["recorded_at"], "event": json.loads(row["metadata"])}
        for row in rows
    ]
