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
- Creates or switches to `feature/<feature-name>`.
- Creates or switches to `work/<task-id>-<feature-name>`.
- Writes a requirement start file under `docs/plans/requirements/`.

## Parameters

- `-Requirement`: required natural-language requirement.
- `-FeatureName`: required stable feature name used for branch and plan naming.
- `-ReleaseBranch`: required when the feature branch does not already exist and
  the current branch is not `release/*`.
- `-TaskId`: optional explicit task number, for example `TurInv-013`.
- `-WorkName`: optional custom work branch suffix.
- `-NoBranch`: only generate startup context and requirement plan; do not switch
  or create branches.
- `-AllowDirty`: allow running with local uncommitted changes.

## Branch Rules

The command treats `feature/*` as the functional unit and `work/*` as the
development branch. It refuses to create a new feature unless the base is a
`release/*` branch or `-ReleaseBranch` is supplied.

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
