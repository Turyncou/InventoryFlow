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
- `docs/harness/agent-depth-policy.md`.

## Required Context

- UI requirements and acceptance criteria.
- Frontend implementation files.
- `docs/engineering/verification.md`
- Existing Playwright, Storybook, or frontend test configuration.
- `docs/harness/agent-depth-policy.md`

## Process

1. Identify routes, components, states, and user workflows affected by the change.
2. Prefer role-based Playwright assertions over brittle selectors.
3. Check loading, empty, error, success, permission, and retry states.
4. Run accessibility checks when UI is present or changed.
5. Capture screenshots or snapshots for visually sensitive screens.
6. Test mobile and desktop breakpoints for layout stability.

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

## Verification Priority

1. Functional browser flow with Playwright.
2. Accessibility scan with axe.
3. ARIA snapshot or role-based assertions for structure.
4. Visual screenshot comparison for stable screens.
5. Responsive checks for mobile and desktop.

## Handoff

Handoff to `harness-learning-agent` when UI acceptance passes or blockers are
documented.
