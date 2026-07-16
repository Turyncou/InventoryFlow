# MR Review Policy

MR review is not one generic checklist. The MR agent must classify the source
and target branches first, then apply the matching review responsibility.

## Reused Review Patterns

- GitHub PR review practice: review changed files deliberately, leave concrete
  comments, and approve or request changes with a summary.
- GitHub Copilot review practice: apply repository-specific instructions from
  the target branch when reviewing a PR.
- Google code review practice: protect long-term code health by checking
  design, complexity, tests, readability, and maintainability.
- CodeRabbit-style PR review practice: provide an actionable walkthrough,
  issue list, pre-merge checks, and risk-focused suggestions.

## Mandatory Standards And CI Gate

The MR agent must check whether the MR changes Java code, tests, build files,
CI configuration, hooks, or harness verification rules.

When Java code or tests change, the MR cannot be approved unless the review
contains explicit evidence for:

- Java syntax and coding-style verification through
  `.agents/skills/common/checking-java-syntax-style/SKILL.md` or the project
  hook command in `docs/engineering/verification.md`;
- the relevant Maven test command for the changed module;
- Alibaba Java Development Manual compliance for the changed code category.

When build files, dependencies, CI configuration, hooks, or verification
scripts change, the MR cannot be approved unless the review contains explicit
evidence that the affected build, CI, or hook path was executed or a concrete
blocker explains why it could not run.

Missing standards or CI evidence is a `blocker` for development MRs and a
release risk that prevents recommending a release MR. The MR agent may not
replace this gate with a general statement such as "looks compliant"; it must
name the command, skill, hook, or documented blocker.

## MR Types

### Development MR: `work/* -> feature/*`

Use this for implementing a feature. The review focuses on the feature code.

Required checks:

- MR was opened because the branch is ready for review, not merely because a
  Codex conversation ended;
- implementation scope on the work branch is complete enough for review;
- source and target branches use the same `TurInv-###` or `TurFro-###` task number;
- the task number belongs to exactly one feature branch;
- if this is a second work branch for the feature, the source branch ends with
  `-extra`;
- requirement and acceptance criteria alignment;
- changed code readability, naming, structure, and local complexity;
- maintainability risks such as duplication, unclear boundaries, oversized
  methods/classes, brittle conditionals, or hidden coupling;
- mandatory standards and CI gate evidence when Java, build, CI, hook, or
  verification files change;
- Alibaba Java coding and design standards when Java code changes;
- InventoryFlow invariants, state transitions, idempotency, ledger integrity,
  and concurrency risks when domain behavior changes;
- tests for the changed behavior and meaningful negative cases;
- security, error handling, logging, and data access risks;
- no unrelated refactor or branch-policy bypass.

The MR must not be approved unless the source `work/*` branch implements a
complete, reviewable feature slice with tests and acceptance evidence for that
slice. After approval and merge, the merged `work/*` branch must be deleted
locally and remotely.

### Test MR: `test/* -> feature/*`

Use this for feature-stage test automation, functional acceptance, or UI
acceptance work. The review focuses on whether the test branch proves the
feature is ready for release.

Required checks:

- tests or acceptance checks map to the feature acceptance criteria;
- negative, regression, and edge cases are meaningful for the changed behavior;
- UI acceptance includes evidence only when UI behavior changed;
- no production behavior is changed unless explicitly part of the test harness;
- branch cleanup is planned after merge.

### Release Bugfix MR: `bugfix/* -> release/*`

Use this for fixing bugs found after the feature has entered release. The
review focuses on root cause and regression safety.

Required checks:

- bugfix branch uses the same `TurInv-###` or `TurFro-###` task number as the
  target feature branch;
- bug is reproduced or clearly attributed;
- fix is minimal and inside the release boundary;
- regression test or explicit verification evidence exists;
- no new feature scope is introduced;
- affected acceptance criteria are rechecked;
- the merged `bugfix/*` branch is deleted locally and remotely after merge.

### Release MR: `feature/* -> release/*`

Use this when a feature is ready to enter a release. The review focuses on the
feature's impact on the whole release, not only line-level code.

Required checks:

- feature scope is complete and matches the owning `feature/*` branch;
- feature branch task number represents exactly this feature;
- all development and bugfix MRs for the feature have passed review;
- feature-stage test, functional acceptance, and UI acceptance when applicable
  have passed after the final `work/* -> feature/*` merge;
- mandatory standards and CI gate evidence from the development MRs is present
  and still applies to the release diff;
- functional acceptance, UI acceptance when applicable, and self-learning
  review are complete;
- release impact is described: APIs, database, configuration, dependencies,
  operations, migration, compatibility, security, performance, and rollback;
- cross-feature conflicts and shared invariants are checked;
- known risks, skipped checks, and release notes are explicit.

### Protected MR: `release/* -> master`

Agents may prepare context only. The user decides whether this merge happens.

The agent may summarize release evidence, unresolved risks, and verification
coverage, but must not push or merge into `master` or `main`.

## Finding Format

Report findings first, ordered by severity:

```text
Severity: blocker | high | medium | low
File/area:
Issue:
Why it matters:
Suggested fix:
Evidence:
```

Prefer concrete findings over generic commentary. If no issue is found, say so
and identify remaining test or release risk.

## Development MR Maintainability Rubric

For `work/* -> feature/*` and `bugfix/* -> feature/*`, classify each category:
`pass`, `concern`, or `blocker`.

| Category | Review Questions |
| --- | --- |
| Readability | Can a maintainer understand the main path without reconstructing hidden state? Are names precise? |
| Simplicity | Is the solution smaller than the problem? Are branches, loops, and abstractions justified? |
| Boundaries | Are controller, service, repository, domain, DTO, and UI responsibilities separated? |
| Duplication | Is duplicated logic intentional and harmless, or should it be shared? |
| Testability | Can the behavior be tested without brittle timing, global state, or external services? |
| Failure Behavior | Are errors, retries, idempotency, and rollback paths explicit? |
| Locality | Does the change avoid unrelated refactors and surprise cross-module coupling? |

Request changes when maintainability is `blocker` or when two or more
`concern` items affect the same future maintenance path.

## InventoryFlow-Specific Review Map

Use changed paths and behavior to choose the review lens:

| Area | Extra Checks |
| --- | --- |
| `app/**/controller/**` | API contract, validation, status codes, DTO exposure, auth assumptions. |
| `app/**/service/**` | transaction boundary, idempotency, invariant preservation, concurrency. |
| `app/**/repository/**` or SQL | indexes, locking, query scope, pagination, N+1 risks. |
| order state code | legal transitions and rejection of illegal transitions. |
| inventory code | freeze/release/deduction balance and no overselling. |
| payment code | callback idempotency, duplicate notifications, audit records. |
| frontend code | user flow, error states, accessibility, visual regressions, API integration. |
| harness code | branch safety, hook visibility, Codex policy, episode evidence. |

## Release Impact Template

For `feature/* -> release/*`, include:

```md
## Release Impact

- Feature scope:
- User-visible behavior:
- API/database/config changes:
- Compatibility or migration:
- Security/privacy impact:
- Performance and concurrency impact:
- Operations and rollback:
- Cross-feature interactions:
- Verification coverage:
- Known risks:
- Release recommendation:
```

Do not recommend merging a release MR when release impact is unknown for an
area touched by the feature.

## Task Number Blockers

Request changes when any of the following is true:

- A work or bugfix branch uses a different task prefix or number from the target feature.
- A task number is reused for two unrelated feature branches.
- A feature creates more than two work branches without explicit user approval.
- A second work branch does not use the `-extra` suffix.

## MR Timing Blockers

Request changes when any of the following is true:

- The MR is opened only as an end-of-conversation ritual.
- The work branch still has unresolved implementation, verification, acceptance,
  or self-learning work that is required for the feature slice.
- The MR description cannot state what scope is complete and what evidence
  proves it.
