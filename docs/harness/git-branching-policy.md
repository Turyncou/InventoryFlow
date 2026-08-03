# Git Branching Policy

This repository forbids agent pushes to `master` and `main`.

## Branch Responsibilities

- `master`: protected production baseline. Only the user may decide whether a
  release branch is merged into it.
- `release/*`: version preparation branch created from `master`.
- `feature/*`: one functional branch for one feature. Each feature has exactly
  one task number and exactly one feature branch.
- `work/*`: development branch created from the matching `feature/*` to
  implement that feature. It uses the same task number as the feature branch.
- `work/*-extra`: optional second development branch for the same feature when
  parallel work is useful. More than two work branches need explicit approval.
- `test/*`: test or acceptance branch created from the matching `feature/*`.
- `bugfix/*`: release-fix branch created from the matching `release/*` after a
  feature has entered release.

## Task Number Ownership

A task number represents one feature. Do not allocate a new task number for
each push, commit, work branch, or implementation attempt.

Use task prefixes by feature area:

- `TurInv-###`: backend, domain, harness, release, and shared InventoryFlow
  platform work.
- `TurFro-###`: frontend UI, browser interaction, frontend API integration,
  visual design, and UI acceptance work.

Use this naming pattern:

```text
feature/<task-prefix>-###-<feature-name>
work/<task-prefix>-###-<feature-name>
work/<task-prefix>-###-<feature-name>-extra
test/<task-prefix>-###-<feature-name>-<test-name>
bugfix/<task-prefix>-###-<feature-name>-<bug-name>
```

## Required Branch Flow

Create a release branch from `master` when preparing a version:

```text
master -> release/<version>
```

Create feature branches from the release branch:

```text
release/<version> -> feature/<task-prefix>-###-<feature-name>
```

Create implementation and feature test branches from the feature branch:

```text
feature/<task-prefix>-###-<feature-name> -> work/<task-prefix>-###-<feature-name>
feature/<task-prefix>-###-<feature-name> -> work/<task-prefix>-###-<feature-name>-extra
feature/<task-prefix>-###-<feature-name> -> test/<task-prefix>-###-<feature-name>-<test-name>
```

Create release bugfix branches from the release branch:

```text
release/<version> -> bugfix/<task-prefix>-###-<feature-name>-<bug-name>
```

Make code and harness changes only on `work/*`, `test/*`, or `bugfix/*`
branches. These branches must start from the matching branch shown above.

## Review Flow

Do not open or merge an MR merely because a conversation ended or a work branch
was pushed. Open a development MR only when the branch implements a complete,
reviewable slice with verification and acceptance evidence.

Use the project MR review skill or review agent before merging. The MR must
pass review and the verification commands in `docs/engineering/verification.md`.

After development lands in `feature/*`, run the feature test stage:

- automated tests and CI constraints;
- functional acceptance;
- UI acceptance when UI changes exist;
- self-learning review for completed feature work.

If feature-stage testing finds a bug before release, create a new `work/*`
branch from the same `feature/*`, fix it, and merge it back through review.

After feature-stage checks pass, run release MR review before merging
`feature/*` into the matching `release/*` branch.

If a bug is found after a feature enters `release/*`, create `bugfix/*` from
that release branch and merge it back after bugfix review and regression checks.

After a branch is merged, delete merged `work/*`, `test/*`, `bugfix/*`, and
completed feature branches locally and remotely. Before deleting any branch,
verify its tip is contained in the target branch or document why it is obsolete
or patch-equivalent to an already merged branch.

## Release Documentation Synchronization

Every release MR must verify that the root `README.md` and
`docs/guide/index.html` still describe the released capabilities, current
release baseline, project goal entry point, development commands, and branch
workflow. Update both files in the same release cycle when the product,
harness, command surface, or release status changes. Documentation-only
updates follow the same work -> feature -> release flow and must not be
silently left on a short-lived branch. The detailed contract is in
`docs/harness/release-documentation.md`, and the release pre-push hook checks
the required files and baseline markers.

## Master Protection

Only the user may decide whether `release/*` is merged into `master`.

Agents must not:

- Push directly to `master`.
- Push directly to `main`.
- Create `work/*` or `test/*` from any branch other than the matching
  `feature/*` branch.
- Create `bugfix/*` from any branch other than the matching `release/*` branch.
- Create more than one `feature/*` branch for the same feature.
- Use a different task prefix or task number on a work, test, or bugfix branch
  than the owning feature branch.
- Create more than two work branches for one feature without explicit approval.
- Merge `release/*` into `master`.
- Bypass MR review by force-pushing or direct-merging protected branches.
- Keep merged short-lived branches after their target merge unless the user
  explicitly asks to preserve one for investigation.

## Commit Task Numbers

Use the next available task number for the relevant prefix only when starting a
new feature. Reuse the owning feature's task prefix and number for every
commit, push, work branch, test branch, bugfix branch, and MR that belongs to
that feature.

## Commit Types

Commit subjects must combine the project task number with a Conventional
Commits-style type:

```text
TurInv-013 feat "搭建最小可运行框架"
TurInv-014 docs "完善MR门禁规则"
TurInv-015 test "补充库存冻结验收测试"
TurInv-016 fix "修复支付回调重复处理"
TurFro-001 feat "搭建库存操作台前端"
TurFro-002 test "补充前端UI验收测试"
```

Allowed types:

- `feat`: feature implementation.
- `fix`: bug fix on `work/*` or release-stage fix on `bugfix/*`.
- `test`: test automation, functional acceptance, or UI acceptance.
- `docs`: documentation, policy, or agent instruction changes.
- `ci`: CI workflow, hook, or verification gate changes.
- `build`: build system, dependency, or wrapper changes.
- `refactor`: behavior-preserving structure changes.
- `style`: formatting-only changes.
- `perf`: performance-only changes.
- `chore`: repository maintenance with no behavior change.

The body must still include:

```text
原因:[改动原因]
改动:[改动说明]
影响:[改动的影响面]
```
