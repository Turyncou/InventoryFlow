"""Opt-in metadata capture. This hook never calls a model or approves a tool call."""

import json
import os
import sqlite3
import sys
from pathlib import Path

from harness.memory.activation import active_scope
from harness.memory.dispatch import launch_watch
from harness.memory.events import EventJournal, project_hook


_MAX_INPUT = 8 * 1024 * 1024


def run(stdin, stderr, enabled, database, after_capture=None):
    if not enabled:
        return 0
    try:
        data = stdin.read(_MAX_INPUT + 1)
        if len(data) > _MAX_INPUT:
            raise ValueError("input exceeds limit")
        raw = json.loads(data)
        if not isinstance(raw, dict):
            raise ValueError("expected a JSON object")
        event = project_hook(raw)
    except ValueError:
        print("[InventoryFlow memory] Failure reason: invalid or unsupported event metadata.",
              file=stderr)
        return 0

    try:
        database.parent.mkdir(parents=True, exist_ok=True)
        EventJournal(database).record_hook(event)
        if after_capture is not None:
            after_capture(event, raw)
    except (OSError, sqlite3.Error, ValueError):
        print("[InventoryFlow memory] Failure reason: local event journal unavailable.",
              file=stderr)
    return 0


def capture(stdin, stderr, cache):
    try:
        scope = active_scope(cache)
    except (OSError, ValueError):
        print("[InventoryFlow memory] Failure reason: unreadable activation configuration.", file=stderr)
        return 0
    enabled = scope is not None or os.environ.get("INVENTORYFLOW_MEMORY_CAPTURE") == "metadata"
    checkout = Path(__file__).resolve().parents[2]
    after_capture = (lambda event, raw: launch_watch(checkout, event, raw)) if scope else None
    return run(stdin, stderr, enabled, cache / "events.sqlite", after_capture)


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    raise SystemExit(capture(sys.stdin.buffer, sys.stderr, root / ".codex" / "cache" / "project-memory"))
