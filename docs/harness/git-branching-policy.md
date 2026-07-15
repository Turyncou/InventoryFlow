# Git Branching Policy

This repository forbids agent pushes to `master` and `main`.

## Required Branch Flow

Create a release branch from `master` when preparing a version:

```text
master -> release/<version>
```

Create feature branches from the release branch:

```text
release/<version> -> feature/<task-or-feature>
```

Create work branches from the feature branch:

```text
feature/<task-or-feature> -> work/<task-or-change>
```

Make code and harness changes only on `work/*` branches.

Do not create a `work/*` branch from another `work/*` branch. A `feature/*`
branch represents one functional stream; each implementation task inside that
stream gets its own `work/*` branch from the feature branch.

## Review Flow

After work is committed and pushed to `work/*`, open an MR from `work/*` into the matching `feature/*` branch.

Use the project MR review skill or review agent before merging. The MR must pass review and the verification commands in `docs/engineering/verification.md`.

After the feature is complete, run another code review and functional verification before opening a release MR from `feature/*` into the matching `release/*` branch.

## Master Protection

Only the user may decide whether `release/*` is merged into `master`.

Agents must not:

- Push directly to `master`.
- Push directly to `main`.
- Create a `work/*` branch from another `work/*` branch.
- Merge `release/*` into `master`.
- Bypass MR review by force-pushing or direct-merging protected branches.

## Commit Task Numbers

Use the next available `TurInv-###` task number for a new task. Reuse the same task number for additional commits or pushes that belong to the same task.
