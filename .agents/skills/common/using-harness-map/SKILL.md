---
name: using-harness-map
description: Use when starting work in a repository with AGENTS.md, docs maps, project-specific harness files, or unclear task routing.
---

# Using Harness Map

Before acting, read `AGENTS.md` and route the task through its map.

## Steps

1. Read `AGENTS.md`.
2. Identify task type: requirements, implementation, debugging, harness workflow, RAG/MCP context, or documentation.
3. Read the mapped docs before editing.
4. If mapped docs conflict, use the authority order in `AGENTS.md`.
5. For non-trivial work, create/update an episode using the project episode format.

## Stop Conditions

Stop and ask or report a conflict when:

- The requested change violates an authority file.
- A required mapped file is missing and no safe fallback exists.
- The task type is ambiguous enough to affect implementation.

