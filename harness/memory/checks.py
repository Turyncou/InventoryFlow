"""Deterministic checks over trusted, event-time snapshots."""

import ast
import hashlib
import json
from pathlib import PurePosixPath


def _status(values):
    if not values:
        return "unknown"
    if "failed" in values:
        return "failed"
    if "unknown" in values:
        return "unknown"
    return "passed"


def inspect_changes(changes):
    if not isinstance(changes, list):
        raise ValueError("changes must be a list")
    files, syntax, details = [], [], []
    for item in changes:
        if not isinstance(item, dict) or set(item) != {"path", "operation", "before", "after"}:
            raise ValueError("invalid snapshot format")
        name = item["path"]
        if not isinstance(name, str) or not name or "\\" in name or ":" in name:
            raise ValueError("expected a project-relative path")
        path = PurePosixPath(name)
        if path.is_absolute() or ".." in path.parts or not path.name:
            raise ValueError("expected a project-relative path")

        operation = item["operation"]
        before, after = item["before"], item["after"]
        if operation not in ("create", "modify", "delete") or any(
            value is not None and (not isinstance(value, str) or len(value) > 500_000)
            for value in (before, after)
        ):
            raise ValueError("invalid snapshot")
        conditions = {"create": (False, True), "modify": (True, True), "delete": (True, False)}
        found = (before is not None, after is not None)
        presence = "passed" if found == conditions[operation] else "failed"
        files.append(presence)
        check = "not_applicable" if after is None else "unknown"
        if after is not None and path.suffix in (".py", ".json"):
            try:
                if path.suffix == ".py":
                    ast.parse(after, filename=path.name)
                else:
                    json.loads(after)
                check = "passed"
            except (SyntaxError, ValueError):
                check = "failed"
        if check != "not_applicable":
            syntax.append(check)
        def digest(content):
            return hashlib.sha256(content.encode("utf-8")).hexdigest() if content is not None else None

        details.append({"path": name, "operation": operation, "existence": presence, "syntax": check,
                        "before_sha256": digest(before), "after_sha256": digest(after)})
    return {"file_existence": _status(files), "generated_code_syntax": _status(syntax),
            "changes": details}
