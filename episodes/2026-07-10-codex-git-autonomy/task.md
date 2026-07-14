# Task

Configure the current project so Codex may autonomously run `git add`, `git commit`, and `git push`.

## Acceptance Criteria

- Use project-level `.codex/config.toml`.
- Allow autonomous Git staging, committing, and pushing.
- State the required commit message format:

```text
TurInv-[任务号] "本次改动说明"

原因:[改动原因]
改动:[改动说明]
影响:[改动的影响面]
```

## Non-Goals

- Do not change Java application behavior.
- Do not commit or push the current work without a task number.

