---
name: evolving-harness
description: Use when changing harness workflow, context routing, Codex rules, skills, episode structure, or any process intended to make the harness improve over time.
---

# Evolving Harness

Use evidence before changing the harness.

## Required Context

Read:

1. `AGENTS.md`
2. `docs/harness/context-map.md`
3. `docs/harness/harness-evolution.md`
4. `docs/harness/episode-format.md`
5. The specific harness, skill, rule, or docs file being changed

## Process

1. Identify the growth signal from a user request, failed run, review finding, or episode.
2. Choose the smallest durable surface: docs, skill, Codex rule, config, script, or map entry.
3. Record the plan and expected verification in an episode when the persistence threshold is met.
4. Make the change on a `work/*` branch when Git work is involved.
5. Verify by reading changed files and running `codex debug prompt-input "<purpose>"` for Codex-facing changes.
6. Use MR review before promotion into feature or release branches.

## Guardrails

- Do not weaken sandbox, branch, or verification policy without explicit user approval.
- Do not promote a workaround into the harness unless there is evidence it will recur.
- Do not copy Claude Code instructions literally; translate them to Codex surfaces.
- Keep `AGENTS.md` short and navigational.

