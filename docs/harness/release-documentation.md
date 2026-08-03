# Release Documentation Contract

Every `feature/* -> release/*` merge must leave the project description current.
The release MR is incomplete until the following repository-owned documents are
reviewed:

- `README.md`: project identity, released capabilities, local and portable
  startup commands, verification commands, current release baseline, and
  explicit production boundaries.
- `docs/guide/index.html`: the same release identity and user-facing workflow
  in the self-contained visual guide.
- `docs/plans/development-progress.md`: current release, completed features,
  active work, handoff notes, and latest verification evidence.
- `docs/stable/project-capability-catalog.md`: capability status and evidence
  links for every feature that reached the release.

## Required Review

Before the release MR, compare the changed feature with these documents:

1. Add newly released capabilities and remove no historical implemented entry.
2. Update commands, ports, runtime dependencies, and verification results.
3. Update release/version labels and current project goal when they changed.
4. Keep limitations visible; local tests must not be described as production
   capacity proof.
5. Keep README and the visual guide aligned on the project identity and release
   baseline.

The release pre-push hook checks that the two user-facing documents exist,
contain the current `release/<version>` label, and retain the core project and
workflow markers. Human MR review remains responsible for semantic accuracy.
