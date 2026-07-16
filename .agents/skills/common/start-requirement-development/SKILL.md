---
name: start-requirement-development
description: Use when a user wants to start development for a new requirement, feature, user story, or product behavior in InventoryFlow, especially when they expect Codex to choose or reuse release, feature, and work branches instead of manually running setup commands.
---

# Start Requirement Development

Use this repository-level skill as the InventoryFlow command-like entry for
starting requirement development. It turns a user-provided requirement into:
context refresh, branch selection, requirement plan creation, and handoff into
the role-agent workflow.

## Inputs

Required:

- Natural-language requirement description.

Optional:

- `extra work`: use a second work branch for the same feature.
- `no branch`: draft the requirement plan without switching or creating
  branches.

Do not require the user to name release, feature, work branch, task number,
task prefix, or feature slug. Infer them from project context unless ambiguity
is unsafe.

## Required Reads

Read these before running commands:

1. `AGENTS.md`
2. `docs/plans/development-progress.md`
3. `docs/harness/requirement-development-command.md`
4. `docs/harness/git-branching-policy.md`
5. `docs/harness/superpower-skill-integration.md`
6. Existing files under `docs/plans/requirements/`

## Workflow

1. Refresh startup context:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/collect-startup-context.ps1
```

2. Inspect current branch, local branches, and remote branches.
3. Compare the requirement with unfinished feature branches and requirement
   plans.
4. If one existing feature clearly matches, reuse that feature and create or
   switch to its matching `work/*` branch.
5. If no feature clearly matches, select the current or latest `release/*`
   branch, or let the startup script create `release/next` from `main` or
   `master` when no release branch exists.
6. Infer a stable English feature slug.
7. Run the startup script with the inferred values. Use `TurFro` for frontend
   UI/browser requirements and `TurInv` for backend, domain, harness, or shared
   platform work:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 `
  -Requirement "<requirement>"
```

Add `-FeatureBranch`, `-FeatureName`, `-ExtraWork`, or `-NoBranch` only when the
analysis justifies it. Add `-TaskPrefix TurFro` when a frontend requirement is
not obvious from the text but the intended work is browser-facing.

8. Report:

- task number;
- feature branch;
- work branch;
- requirement plan file;
- next role-agent stage.

9. Continue with requirement analysis using
   `docs/harness/superpower-skill-integration.md`.

## Branch Rules

- A `feature/*` branch represents one functional requirement and owns one task
  number. Use `TurInv-###` for backend/domain/harness/shared work and
  `TurFro-###` for frontend UI work.
- `work/*` branches are development branches under a feature and reuse the same
  task prefix and number.
- Use at most one normal work branch and one `-extra` work branch per feature
  unless the user explicitly approves more.
- Do not create `work/*` from another `work/*`.
- Do not push to `main` or `master`.

## Ambiguity Rules

Ask one concise clarification when:

- multiple unfinished features plausibly match the requirement;
- release branch choice is unsafe;
- the requirement is too vague to infer a feature slug or acceptance direction.

Otherwise proceed and make the inference explicit in the report.

## Compatibility

`@start-requirement` remains a project conversation shortcut documented in
`docs/harness/user-commands.md`. This repository-level skill is the preferred
Codex-discoverable entry point for the same workflow. Do not try to register a
native `/start-requirement` command for this project.
