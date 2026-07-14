# Task

Add a repository restriction that agents must not push code to `master`.

## Acceptance Criteria

- Agents must not push to `master` or `main`.
- Version release work starts from `master` into `release/*`.
- Feature work starts from `release/*` into `feature/*`.
- Actual changes happen on `work/*` branches created from `feature/*`.
- Work branches are submitted through MR and checked by a review skill or review agent before merge.
- Completed feature work receives another code review and functional verification before a release MR.
- Only the user decides whether `release/*` merges into `master`.

## Non-Goals

- Do not implement a remote hosting branch-protection rule.
- Do not push or merge branches as part of this policy update.

