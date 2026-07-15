# Git Branching Policy

This repository forbids agent pushes to `master` and `main`.

## Branch Responsibilities

- `master`: protected production baseline. Only the user may decide whether a
  release branch is merged into it.
- `release/*`: version preparation branch created from `master`.
- `feature/*`: one functional branch for one feature. Each feature must have
  exactly one feature branch.
- `work/*`: development branch created from the matching `feature/*` to
  implement that feature.
- `bugfix/*`: development branch created from the matching `feature/*` to fix
  bugs found in that feature before release.

## Required Branch Flow

Create a release branch from `master` when preparing a version:

```text
master -> release/<version>
```

Create feature branches from the release branch:

```text
release/<version> -> feature/<task-or-feature>
```

Create implementation and feature bugfix branches from the feature branch:

```text
feature/<task-or-feature> -> work/<task-or-change>
feature/<task-or-feature> -> bugfix/<task-or-bug>
```

Make code and harness changes only on `work/*` or `bugfix/*` branches. Both
branch types are short-lived development branches and must start from the
matching `feature/*` branch.

## Review Flow

After work is committed and pushed to `work/*` or `bugfix/*`, open an MR from
that development branch into the matching `feature/*` branch.

Use the project MR review skill or review agent before merging. The MR must pass review and the verification commands in `docs/engineering/verification.md`.

After the feature is complete, run another code review and functional verification before opening a release MR from `feature/*` into the matching `release/*` branch.

## Master Protection

Only the user may decide whether `release/*` is merged into `master`.

Agents must not:

- Push directly to `master`.
- Push directly to `main`.
- Create `work/*` or `bugfix/*` from any branch other than the matching
  `feature/*` branch.
- Create more than one `feature/*` branch for the same feature.
- Merge `release/*` into `master`.
- Bypass MR review by force-pushing or direct-merging protected branches.

## Commit Task Numbers

Use the next available `TurInv-###` task number for a new task. Reuse the same task number for additional commits or pushes that belong to the same task.
