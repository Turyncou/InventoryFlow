# Task

## User Request

Add fixed startup workflow for faster project development. When Codex starts in
the project, it should gather system information, installed tools, directory
structure, and existing project tools. Durable project tool knowledge should be
persisted and improved when useful.

## Acceptance Criteria

- Provide a startup command that refreshes local context before launching Codex.
- Persist durable project tool information in a stable document.
- Keep volatile system and machine data out of Git.
- Document when to improve the collector and inventory.

## Non-Goals

- Do not rely on unsupported Codex lifecycle hook events.
- Do not commit local machine snapshots.
- Do not change Java application behavior.
