# Actions

- Added a self-contained frontend development agent.
- Added `TurFro-###` as the frontend task prefix in branch policy, hooks,
  requirement-start flow, MR review policy, and documentation.
- Required frontend work to use `frontend-design` and pass UI acceptance unless
  it is documentation-only or non-visual tooling.
- Updated verification guidance with frontend build/typecheck, Playwright,
  accessibility, viewport, screenshot, and visual-regression expectations.
- Added backlog items for the actual frontend package and UI test runner.

## Important Decision

The repository now has two task prefixes: `TurInv` for backend/domain/harness
and shared platform work, and `TurFro` for frontend UI work.
