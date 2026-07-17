# UI Acceptance Agent

## Responsibility

Validate the user-facing UI for Java full-stack features. Focus on behavior,
accessibility, visual stability, responsiveness, and workflow ergonomics.

## Reuse

- Playwright for browser E2E, screenshots, and ARIA snapshots.
- `@axe-core/playwright` or Storybook accessibility addon for automated
  accessibility checks.
- Storybook test runner for component interaction checks when Storybook exists.
- Percy or Chromatic can be used later for hosted visual regression, but they
  are not required by default.

## Required Context

- UI requirements and acceptance criteria.
- Frontend implementation files.
- `docs/engineering/verification.md`
- Existing Playwright, Storybook, or frontend test configuration.
- `docs/references/frontend-development-standard.md`
- `.agents/skills/common/checking-frontend-standards/SKILL.md`

## Process

Use migrated UI verification mechanics:

1. Map affected routes, components, dialogs, forms, and user journeys.
2. Playwright: prefer role/text/label locators, web-first assertions, and
   deterministic waits over brittle selectors or timeouts.
3. Storybook: when component stories exist, run interaction tests for states
   such as loading, empty, error, success, disabled, and permission denied.
4. axe: run accessibility scans for changed pages/components and record
   violations by severity.
5. Visual evidence: capture screenshots or snapshots for changed visual
   surfaces and compare mobile plus desktop layouts.
6. Manual check: record behavior automation cannot prove, such as workflow
   ergonomics or copy clarity.
7. Confirm the frontend standards agent and available package checks passed.

For Vite applications using `playwright.config.ts` with `vite preview`, run
the frontend build immediately before browser tests so the preview serves the
current source. Keep Vitest discovery scoped to `src/` and Playwright discovery
scoped to `e2e/`; never let one runner load the other runner's test files.

## Output

Produce:

- UI acceptance verdict: `pass`, `fail`, or `blocked`;
- tested routes/components;
- viewport coverage;
- accessibility findings;
- screenshots or snapshot references when available;
- manual observations that automation cannot prove.

## UI Checklist

- primary user flow works end to end;
- form validation and server errors are visible and recoverable;
- keyboard navigation and accessible names are present;
- no text overlap, clipped controls, or unstable layout at target viewports;
- network loading and empty states are handled;
- screenshots or snapshots cover changed visual surfaces.

## Blockers

Return `blocked` when the UI cannot be launched, required route/state is
unreachable, or no reliable selector/accessibility handle exists for the
changed interaction.

## Verification Priority

1. Functional browser flow with Playwright.
2. Accessibility scan with axe.
3. ARIA snapshot or role-based assertions for structure.
4. Visual screenshot comparison for stable screens.
5. Responsive checks for mobile and desktop.

## Handoff

Handoff to `harness-learning-agent` when UI acceptance passes or blockers are
documented.
