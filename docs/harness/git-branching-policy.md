# Git Branching Policy

This repository forbids agent pushes to `master` and `main`.

## Branch Responsibilities

- `master`: protected production baseline. Only the user may decide whether a
  release branch is merged into it.
- `release/*`: version preparation branch created from `master`.
- `feature/*`: one functional branch for one feature. Each feature must have
  exactly one task number and exactly one feature branch.
- `work/*`: development branch created from the matching `feature/*` to
  implement that feature. It uses the same task number as the feature branch.
- `bugfix/*`: development branch created from the matching `feature/*` to fix
  bugs found in that feature before release. It uses the same task number as
  the feature branch.

## Task Number Ownership

A task number represents one feature. Do not allocate a new `TurInv-###` for
each push, commit, work branch, or implementation attempt.

Use this naming pattern:

```text
feature/TurInv-###-<feature-name>
work/TurInv-###-<feature-name>
work/TurInv-###-<feature-name>-extra
bugfix/TurInv-###-<feature-name>-<bug-name>
```

The `feature/*` branch owns the task number. All `work/*` and `bugfix/*`
branches for that feature reuse the same task number.

Normally a feature should use one `work/*` branch. If parallel implementation is
really useful, create at most one additional `work/*` branch and add the
`-extra` suffix. More than two work branches for one feature require explicit
user approval.

## Required Branch Flow

Before creating a new feature branch, inspect existing unmerged `feature/*`
branches, related `work/*` branches, requirement plans, and current iteration
state. If the user's requirement belongs to an existing unfinished feature,
create or switch to a matching `work/*` branch from that feature instead of
creating another `feature/*` branch.

Create a release branch from `master` when preparing a version:

```text
master -> release/<version>
```

Create feature branches from the release branch:

```text
release/<version> -> feature/TurInv-###-<feature-name>
```

Create implementation and feature bugfix branches from the feature branch:

```text
feature/TurInv-###-<feature-name> -> work/TurInv-###-<feature-name>
feature/TurInv-###-<feature-name> -> work/TurInv-###-<feature-name>-extra
feature/TurInv-###-<feature-name> -> bugfix/TurInv-###-<feature-name>-<bug-name>
```

Make code and harness changes only on `work/*` or `bugfix/*` branches. Both
branch types are short-lived development branches and must start from the
matching `feature/*` branch.

## Review Flow

Do not open or merge an MR merely because a conversation ended or a work branch
was pushed. A `work/*` or `bugfix/*` branch should remain open while the feature
work is still in progress.

Open an MR from the development branch into the matching `feature/*` branch
only when the feature slice on that branch is ready for review:

- implementation is complete for the agreed scope;
- required tests or verification commands have passed or skipped checks are
  explicitly justified;
- functional acceptance evidence exists;
- self-learning review is complete for feature work;
- known risks and remaining work are documented.

Use the project MR review skill or review agent before merging. The MR must pass review and the verification commands in `docs/engineering/verification.md`.

After the feature is complete, run another code review and functional verification before opening a release MR from `feature/*` into the matching `release/*` branch.

After a feature branch has fully implemented its feature and has been merged
into the matching `release/*` branch, delete its merged `work/*` and `bugfix/*`
branches locally and remotely to prevent branch growth. Before deleting a
development branch, verify that its tip is already contained in the owning
`feature/*` branch or the target `release/*` branch. Do not delete branches with
unmerged commits.

## Master Protection

Only the user may decide whether `release/*` is merged into `master`.

Agents must not:

- Push directly to `master`.
- Push directly to `main`.
- Create `work/*` or `bugfix/*` from any branch other than the matching
  `feature/*` branch.
- Create more than one `feature/*` branch for the same feature.
- Use a different `TurInv-###` task number on a work or bugfix branch than the
  owning feature branch.
- Create more than two work branches for the same feature without explicit user
  approval.
- Merge `release/*` into `master`.
- Bypass MR review by force-pushing or direct-merging protected branches.
- Keep merged `work/*` or `bugfix/*` branches after their feature has been
  released unless the user explicitly asks to preserve one for investigation.

## Commit Task Numbers

Use the next available `TurInv-###` task number only when starting a new
feature. Reuse the owning feature's task number for every commit, push, work
branch, bugfix branch, and MR that belongs to that feature.
