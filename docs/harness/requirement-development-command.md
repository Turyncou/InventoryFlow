# Requirement Development Command

Use this command to start development for a specific requirement with less
manual setup and less repeated context scanning.

## Command

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 `
  -Requirement "用户可以冻结库存并创建待支付订单" `
  -FeatureName "inventory-reservation" `
  -ReleaseBranch "release/0.1.0"
```

## What It Does

- Refreshes `.codex/cache/startup-context.md`.
- Allocates the next `TurInv-###` task number when `-TaskId` is not supplied.
- Creates or switches to `feature/<task-id>-<feature-name>`.
- Creates or switches to `work/<task-id>-<feature-name>`.
- Writes a requirement start file under `docs/plans/requirements/`.

It does not open an MR and does not merge to `feature/*`. MR timing is based on
feature readiness, not conversation boundaries.

## Parameters

- `-Requirement`: required natural-language requirement.
- `-FeatureName`: required stable feature name used for branch and plan naming.
- `-ReleaseBranch`: required when the feature branch does not already exist and
  the current branch is not `release/*`.
- `-TaskId`: optional explicit task number, for example `TurInv-013`.
- `-ExtraWork`: create or switch to the second allowed work branch using the
  `-extra` suffix.
- `-NoBranch`: only generate startup context and requirement plan; do not switch
  or create branches.
- `-AllowDirty`: allow running with local uncommitted changes.

## Branch Rules

The command treats `feature/*` as the functional unit and `work/*` as the
development branch. It refuses to create a new feature unless the base is a
`release/*` branch or `-ReleaseBranch` is supplied.

The task number belongs to the feature. The generated feature branch and work
branch both use the same task number:

```text
feature/TurInv-###-<feature-name>
work/TurInv-###-<feature-name>
work/TurInv-###-<feature-name>-extra
```

Use `-ExtraWork` only when a second work branch is genuinely needed. Do not
create a third work branch without explicit user approval.

Use `-NoBranch` when only drafting a requirement analysis and not starting
implementation yet.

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
