# Requirement Development Command

Use this command to start development for a specific requirement with less
manual setup and less repeated context scanning.

## Command

Preferred repository-level skill entry:

```text
$start-requirement-development 用户可以冻结库存并创建待支付订单
```

Script entry:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 `
  -Requirement "用户可以冻结库存并创建待支付订单"
```

## What It Does

The preferred entry is a repository-level Codex skill, not a native slash
command. This gives InventoryFlow a project-specific command-like workflow
without conflicting with official `/` commands.

- Refreshes `.codex/cache/startup-context.md`.
- Reuses a supplied or similar existing `feature/*` branch when available.
- Otherwise selects the current or latest `release/*` branch and creates a new
  `feature/<task-id>-<feature-name>`.
- Allocates the next task number only when a new feature needs one. Backend,
  domain, harness, and shared work use `TurInv-###`; frontend UI work uses
  `TurFro-###`.
- Creates or switches to the matching `work/<task-id>-<feature-name>`.
- Writes a requirement start file under `docs/plans/requirements/`.

It does not open an MR and does not merge to `feature/*`. MR timing is based on
feature readiness, not conversation boundaries.

## Parameters

- `-Requirement`: required natural-language requirement.
- `-FeatureName`: optional stable feature name used for branch and plan naming.
  The model should infer this from the requirement when the user does not
  provide it.
- `-FeatureBranch`: optional existing `feature/*` branch selected by the model
  when the requirement is the same as or very similar to an unfinished feature.
- `-ReleaseBranch`: optional release branch override. When omitted, the command
  uses the current `release/*`, then the latest existing `release/*`, then
  creates `release/next` from `main` or `master` if no release branch exists.
- `-TaskId`: optional explicit task number, for example `TurInv-013` or
  `TurFro-001`.
- `-TaskPrefix`: optional task prefix override: `auto`, `TurInv`, or `TurFro`.
  The default `auto` infers `TurFro` for frontend/UI/browser requirements and
  `TurInv` otherwise.
- `-ExtraWork`: create or switch to the second allowed work branch using the
  `-extra` suffix.
- `-NoBranch`: only generate startup context and requirement plan; do not switch
  or create branches.
- `-AllowDirty`: allow running with local uncommitted changes.

## Branch Rules

The command treats `feature/*` as the functional unit and `work/*` as the
development branch. Users should normally provide only the requirement
description. The model is responsible for deciding whether the requirement
belongs to an existing unfinished feature or requires a new feature branch.

The task number belongs to the feature. The generated feature branch and work
branch both use the same task number:

```text
feature/<task-prefix>-###-<feature-name>
work/<task-prefix>-###-<feature-name>
work/<task-prefix>-###-<feature-name>-extra
```

Use `-ExtraWork` only when a second work branch is genuinely needed. Do not
create a third work branch without explicit user approval.

## Feature Reuse

Before creating a new feature, scan:

- local and remote `feature/*` branches;
- matching `work/*` branches and task numbers;
- existing requirement plans under `docs/plans/requirements/`;
- current iteration and progress documents.

If one existing feature clearly matches the new requirement and has not been
released, pass it with `-FeatureBranch` and create or switch to the matching
work branch. If multiple features are plausible, ask the user to choose. If no
existing feature clearly matches, infer a new `-FeatureName` and let the command
create a new feature from the current or latest release branch.

Use `-NoBranch` when only drafting a requirement analysis and not starting
implementation yet.

## Parallel Development Policy

The model may split one requirement into multiple feature branches only when the
features have no dependency, shared state mutation, or cross-feature contract
change. If one feature depends on another feature's data model, API, state
machine, ledger event, or verification result, develop them serially from the
latest release baseline.

Inside a single feature, agents may work in parallel on independent slices such
as service code, API tests, documentation, and review notes, but they must
merge through the owning `work/*` branch and use the same task prefix and
number.

## Output Files

Generated requirement starts are stored under:

```text
docs/plans/requirements/
```

These files are persistent planning artifacts. Keep them concise and update
them when acceptance criteria, design status, implementation result, or
verification evidence changes.

## MR Timing

Open an MR from `work/*` to `feature/*` only after the feature slice is ready:

- agreed scope is implemented;
- verification and functional acceptance are complete;
- self-learning review is recorded;
- known risks are explicit.

Do not use "the conversation is over" as a merge trigger.

## Superpower Skill Placement

After the command selects the task, feature branch, work branch, and plan file,
continue with `docs/harness/superpower-skill-integration.md`:

- requirement analysis and design use `superpowers:brainstorming`;
- implementation planning uses `superpowers:writing-plans`;
- behavior changes use `superpowers:test-driven-development`;
- completion and MR readiness use `superpowers:verification-before-completion`
  and `superpowers:requesting-code-review`.
