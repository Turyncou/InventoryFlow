# Frontend Web Guidelines Digest

This local digest is the project review baseline for `web-design-guidelines`.

## Accessibility

- Use semantic landmarks, headings in logical order, real buttons and links.
- Every control needs an accessible name; form fields need visible labels and associated errors.
- Keyboard users must reach every action, see focus, and operate dialogs, menus, tabs, and tables without a pointer.
- Do not use color alone for status. Maintain readable contrast and provide text or icon labels.
- Respect `prefers-reduced-motion`; essential information must not depend on animation.

## Interaction and Responsive Behavior

- Provide visible loading, success, empty, disabled, and error states.
- Keep touch targets usable on small screens and avoid hover-only actions.
- Preserve content at narrow widths; do not introduce unexplained horizontal scrolling or clipped controls.
- Keep focus and selection stable after async updates. Use confirmation for destructive inventory or order actions.

## Performance and Media

- Reserve media dimensions to avoid layout shifts, lazy-load noncritical media, and avoid unnecessary large assets.
- Prefer compositor-friendly transforms and opacity for motion; avoid repeated layout reads and writes.
- Keep tables and lists usable with realistic data volumes; virtualize only when evidence requires it.

## Review Output

Report findings as `file:line`, with severity, user impact, and a concrete correction. This digest complements the project gate; it does not replace typecheck, tests, build, or Playwright acceptance.
