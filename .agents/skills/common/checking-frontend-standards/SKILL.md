---
name: checking-frontend-standards
description: Use when creating, editing, or reviewing InventoryFlow browser UI and frontend files.
---

# Checking Frontend Standards

Use this skill for every `TurFro` implementation, test, review, and UI
acceptance stage.

## Required Context

- `docs/references/frontend-development-standard.md`
- `docs/stable/project-direction.md`
- `docs/domain/domain-rules.md`
- `.agents/agents/frontend-development-agent.md`
- `.agents/agents/ui-acceptance-agent.md`
- `docs/engineering/verification.md`

The local standard source is `D:\Ivy\GQ\lyf\Project\2f3cf-main`. Use the
repository summary for routine checks and consult the source when a rule is
ambiguous.

## Checks

1. Run `powershell -NoProfile -ExecutionPolicy Bypass -File harness/hooks/frontend-standards-agent.ps1`.
2. If `frontend/package.json` exists, run its available `lint`, `typecheck`,
   `test`, and `build` scripts.
3. Run browser acceptance with Playwright when a runner exists.
4. Run axe or an equivalent accessibility check and capture desktop/mobile
   evidence before the UI MR.
5. Report skipped checks explicitly; do not call a visual feature ready with
   undocumented frontend verification gaps.

## Output

Report changed surfaces, standard violations, package checks, browser and
accessibility evidence, responsive viewports, and remaining risks.
