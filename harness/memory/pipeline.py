"""Candidate staging, independent review and transactional memory revisions."""

import json
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

from harness.memory.checks import inspect_changes
from harness.memory.events import _canonical, _key
from harness.memory.retrieval import disclose


SCREENING = {"duplicate": False, "valuable": True, "pollution": False, "semantic_ok": True}
TERMINAL = {"approved", "rejected", "skipped"}


def _now():
    return datetime.now(timezone.utc).isoformat()


def _expiry(value):
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError("expires_at must be an ISO 8601 timestamp or null")
    date = datetime.fromisoformat(value)
    if date.tzinfo is None:
        raise ValueError("expires_at must include a timezone")
    return date.astimezone(timezone.utc).isoformat()


def _text(value, field, limit):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"invalid {field}")
    return value.strip()


def _validate_draft(draft, events):
    if not isinstance(draft, dict) or set(draft) != {
        "summary", "purpose", "evidence_refs", "expires_at", "screening"
    }:
        raise ValueError("invalid candidate fields")
    flags = draft["screening"]
    if not isinstance(flags, dict) or set(flags) != set(SCREENING) or any(
        type(value) is not bool for value in flags.values()
    ):
        raise ValueError("invalid candidate screening")
    refs = draft["evidence_refs"]
    known = {event["id"] for event in events}
    if not isinstance(refs, list) or not refs or any(
        not isinstance(ref, str) or ref not in known for ref in refs
    ) or len(refs) != len(set(refs)):
        raise ValueError("invalid candidate evidence references")
    return dict(draft, summary=_text(draft["summary"], "summary", 4000),
                purpose=_text(draft["purpose"], "purpose", 240),
                expires_at=_expiry(draft["expires_at"]))


def _validate_review(review):
    if not isinstance(review, dict) or set(review) != {
        "decision", "action", "target_id", "expected_revision", "reason"
    }:
        raise ValueError("invalid review fields")
    decision, action = review["decision"], review["action"]
    _text(review["reason"], "reason", 2000)
    if decision == "reject" and action is None:
        if review["target_id"] is None and review["expected_revision"] is None:
            return
    if decision == "approve":
        if action == "append" and review["target_id"] is None and review["expected_revision"] is None:
            return
        if action in ("update", "version", "delete", "invalidate", "revalidate") and isinstance(review["target_id"], str):
            revision = review["expected_revision"]
            if type(revision) is int and revision >= 1:
                return
    raise ValueError("invalid review action")


def _telemetry(events):
    tool_calls = [
        {"tool": event["tool_name"], "call_id": event["call_id"], "phase": event["hook"]}
        for event in events if event["hook"] in ("PreToolUse", "PostToolUse")
        and "tool_name" in event and "call_id" in event
    ]
    metrics = {key: {"status": "unknown", "numerator": None, "denominator": None}
               for key in ("generated_line_retention", "tool_correctness",
                           "skill_correctness", "syntax_error_line_ratio")}
    return {"tool_calls": tool_calls, "skills": None, "call_dependencies": None, "metrics": metrics}


class MemoryPipeline:
    def __init__(self, database, *, synthetic=False, read_only=False):
        self.database = database
        self.synthetic = synthetic
        self.read_only = read_only
        mode = "synthetic" if synthetic else "formal"
        if read_only:
            with closing(self._connect()) as db:
                row = db.execute("SELECT name FROM mode WHERE id = 1").fetchone()
                if row is None or row["name"] != mode:
                    raise ValueError("memory database mode mismatch")
            return
        with closing(self._connect()) as db, db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS mode (id INTEGER PRIMARY KEY CHECK (id = 1), name TEXT);
                CREATE TABLE IF NOT EXISTS candidate (
                    id TEXT PRIMARY KEY, body TEXT NOT NULL, report TEXT
                );
                CREATE TABLE IF NOT EXISTS memory (
                    id TEXT NOT NULL, revision INTEGER NOT NULL, version INTEGER NOT NULL,
                    scope TEXT NOT NULL, state TEXT NOT NULL, body TEXT NOT NULL,
                    candidate_id TEXT NOT NULL, changed_at TEXT NOT NULL,
                    PRIMARY KEY (id, revision)
                );
            """)
            db.execute("INSERT OR IGNORE INTO mode VALUES (1, ?)", (mode,))
            if db.execute("SELECT name FROM mode WHERE id = 1").fetchone()[0] != mode:
                raise ValueError("synthetic and formal storage must be separate")

    def _connect(self):
        if self.read_only:
            db = sqlite3.connect(self.database.resolve().as_uri() + "?mode=ro", uri=True)
        else:
            db = sqlite3.connect(self.database)
        db.row_factory = sqlite3.Row
        return db

    @staticmethod
    def _view(row, now):
        result = dict(row)
        result["body"] = json.loads(row["body"])
        expiry = result["body"]["expires_at"]
        if result["state"] == "active" and expiry is not None and expiry <= now:
            result["state"] = "expired"
        return result

    def _records(self, scope):
        with closing(self._connect()) as db:
            rows = db.execute("""
                SELECT * FROM memory AS m WHERE scope = ? AND revision = (
                    SELECT MAX(revision) FROM memory WHERE id = m.id
                ) ORDER BY changed_at DESC, id
            """, (scope,)).fetchall()
        now = _now()
        return [self._view(row, now) for row in rows]

    def active(self, scope):
        return [row for row in self._records(scope) if row["state"] == "active"]

    def history(self, memory_id):
        with closing(self._connect()) as db:
            rows = db.execute("SELECT * FROM memory WHERE id = ? ORDER BY revision",
                              (memory_id,)).fetchall()
        records = [self._view(row, _now()) for row in rows]
        for record, successor in zip(records, records[1:]):
            if record["state"] in ("active", "expired", "needs_review"):
                record["state"] = "superseded"
                record["superseded_at"] = successor["changed_at"]
        return records

    def _prior(self, candidate_id):
        with closing(self._connect()) as db:
            return db.execute("SELECT body, report FROM candidate WHERE id = ?",
                              (candidate_id,)).fetchone()

    def process(self, job, events, scope, generator, reviewer, transcript, run_suites, changes=()):
        if job["kind"] != "turn":
            raise ValueError("only Turn jobs can create memory candidates")
        scope = _text(scope, "scope", 120)
        checks = inspect_changes(list(changes))
        candidate_id = job["id"]
        prior = self._prior(candidate_id)
        if prior is None:
            draft = _validate_draft(disclose(generator, {
                "subject": job, "events": events, "scope": scope, "changes": checks["changes"],
            }, lambda: self.active(scope)), events)
            candidate = {
                "schema_version": 1, "candidate_id": candidate_id, "subject": job,
                "scope": scope, "evidence_bundle_id": _key([events, checks]),
                "payload": dict(draft, telemetry=_telemetry(events)),
            }
            with closing(self._connect()) as db, db:
                db.execute("INSERT OR IGNORE INTO candidate (id, body) VALUES (?, ?)",
                           (candidate_id, _canonical(candidate)))
            prior = self._prior(candidate_id)
        candidate = json.loads(prior["body"])
        if candidate["subject"] != job or candidate["scope"] != scope or candidate["evidence_bundle_id"] != _key([events, checks]):
            raise ValueError("candidate belongs to different evidence or scope")
        if prior["report"]:
            previous = json.loads(prior["report"])
            if previous["status"] in TERMINAL:
                return previous

        report = {"candidate": candidate, "candidate_sha256": _key(candidate),
                  "synthetic": self.synthetic, "suites": {}, "review": None,
                  "checks": {"format": "passed", "data_validity": "passed",
                             **checks}}
        draft = candidate["payload"]
        if draft["screening"] != SCREENING:
            return self._finish(report, "skipped")
        if draft["expires_at"] is not None and draft["expires_at"] <= _now():
            return self._finish(report, "rejected")
        if checks["file_existence"] == "failed" or checks["generated_code_syntax"] == "failed":
            return self._finish(report, "rejected")
        evaluations = run_suites()
        for name in ("general", "hidden"):
            result = evaluations.get(name)
            report["suites"][name] = (
                {field: result[field] for field in ("status", "suite_id", "suite_version", "suite_sha256")
                 if field in result} if result is not None else None
            )
        if any(result is None for result in report["suites"].values()):
            return self._finish(report, "awaiting_evaluation")
        if not self.synthetic:
            for result in report["suites"].values():
                version, digest = result.get("suite_version"), result.get("suite_sha256")
                name = result.get("suite_id")
                if (not isinstance(name, str) or not name or name.startswith("synthetic-")
                        or type(version) is not int or version < 1 or not isinstance(digest, str)
                        or len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest)):
                    raise ValueError("formal review requires versioned suite provenance")
            if report["suites"]["general"]["suite_id"] == report["suites"]["hidden"]["suite_id"]:
                raise ValueError("general and hidden suites must have distinct identities")
        if any(result.get("status") != "passed" for result in report["suites"].values()):
            return self._finish(report, "rejected")

        review = disclose(reviewer, {
            "candidate": candidate, "events": events, "transcript": transcript, "suites": evaluations,
        }, lambda: self._records(scope))
        _validate_review(review)
        report["review"] = review
        return self._finish(report, "approved" if review["decision"] == "approve" else "rejected")

    def _finish(self, report, status):
        candidate = report["candidate"]
        with closing(self._connect()) as db, db:
            db.execute("BEGIN IMMEDIATE")
            prior = db.execute("SELECT body, report FROM candidate WHERE id = ?",
                               (candidate["candidate_id"],)).fetchone()
            if prior is None or _key(json.loads(prior["body"])) != report["candidate_sha256"]:
                raise ValueError("candidate changed during review")
            if prior["report"]:
                old = json.loads(prior["report"])
                if old["status"] in TERMINAL:
                    return old
            report["status"] = status
            if status == "approved":
                try:
                    report["change"] = self._apply(db, candidate, report["review"])
                except ValueError as error:
                    report["status"], report["reason"] = "needs_reassessment", str(error)
            db.execute("UPDATE candidate SET report = ? WHERE id = ?",
                       (_canonical(report), candidate["candidate_id"]))
        return report

    def _apply(self, db, candidate, review):
        action, scope = review["action"], candidate["scope"]
        candidate_id = candidate["candidate_id"]
        draft = candidate["payload"]
        before = None
        now = _now()
        if draft["expires_at"] is not None and draft["expires_at"] <= now:
            raise ValueError("candidate expired before commit")
        if action == "append":
            for row in db.execute("""
                SELECT * FROM memory AS m WHERE scope = ? AND revision = (
                    SELECT MAX(revision) FROM memory WHERE id = m.id
                )
            """, (scope,)):
                existing = self._view(row, now)
                if existing["state"] == "active" and (
                    existing["body"]["summary"].casefold() == draft["summary"].casefold()
                ):
                    raise ValueError("an active memory already records this summary")
            memory_id, revision, version = candidate_id, 1, 1
        else:
            memory_id = review["target_id"]
            prior = db.execute("SELECT * FROM memory WHERE id = ? ORDER BY revision DESC LIMIT 1",
                               (memory_id,)).fetchone()
            if prior is None or prior["scope"] != scope or prior["revision"] != review["expected_revision"]:
                raise ValueError("review target is missing, out of scope, or changed")
            before = self._view(prior, now)
            if before["state"] == "deleted":
                raise ValueError("review target was deleted")
            revision = prior["revision"] + 1
            version = prior["version"] + (action == "version")
        if action == "revalidate" and before["state"] not in ("needs_review", "expired"):
            raise ValueError("only inactive memories can be revalidated")
        state = {"delete": "deleted", "invalidate": "needs_review"}.get(action, "active")
        body = draft
        if action == "delete":
            body = {"expires_at": None}
        elif action == "invalidate":
            body = before["body"]
        db.execute("INSERT INTO memory VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                   (memory_id, revision, version, scope, state, _canonical(body), candidate_id, now))
        return {"id": memory_id, "revision": revision, "version": version,
                "state": state, "before": before, "changed_at": now}


def render_review(report):
    candidate = report["candidate"]
    draft = candidate["payload"]
    review = report.get("review") or {}
    change = report.get("change") or {}
    suites = report["suites"]
    lines = [
        "# Memory review",
        "",
        f"- Candidate: {candidate['candidate_id']}",
        f"- Subject: {candidate['subject']['kind']} / {candidate['subject']['session_id']}",
        f"- Status: {report['status']}",
        f"- SHA-256: {report['candidate_sha256']}",
        f"- Scope: {candidate['scope']}",
        f"- General suite: {(suites.get('general') or {}).get('status', 'missing')}",
        f"- Hidden suite: {(suites.get('hidden') or {}).get('status', 'missing')}",
        f"- Action: {review.get('action') or 'none'}",
        f"- Revision: {change.get('revision', '-')} (version {change.get('version', '-')})",
        "",
        "## Candidate and evidence",
        "",
    ]
    for label, value in (
        ("Summary", draft["summary"]), ("Project purpose", draft["purpose"]),
        ("Evidence IDs", draft["evidence_refs"]), ("Checks", report["checks"]),
        ("Telemetry", draft.get("telemetry")),
        ("Review reason", review.get("reason") or report.get("reason")),
        ("Prior memory", (change.get("before") or {}).get("body")),
    ):
        lines.extend([f"**{label}**", "", *(
            "    " + line for line in json.dumps(value, ensure_ascii=False, indent=2).splitlines()
        ), ""])
    return "\n".join(lines).rstrip() + "\n"
