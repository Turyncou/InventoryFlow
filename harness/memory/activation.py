"""Worktree-local activation and access to the formal memory store."""

import json
import os
import tempfile

from harness.memory.pipeline import MemoryPipeline


def _scope(value):
    if not isinstance(value, str) or not value or value != value.strip() or len(value) > 120:
        raise ValueError("invalid formal memory scope")
    if not value.isprintable():
        raise ValueError("invalid formal memory scope")
    return value


def active_scope(cache):
    try:
        config = json.loads((cache / "activation.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    if not isinstance(config, dict) or set(config) != {"version", "scope"} or config["version"] != 1:
        raise ValueError("invalid memory activation configuration")
    return _scope(config["scope"])


def activate(cache, scope):
    scope = _scope(scope)
    cache.mkdir(parents=True, exist_ok=True)
    MemoryPipeline(cache / "formal.sqlite")
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=cache, delete=False) as stream:
        temporary = stream.name
        json.dump({"version": 1, "scope": scope}, stream)
        stream.write("\n")
    try:
        os.replace(temporary, cache / "activation.json")
    finally:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
