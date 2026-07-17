# InventoryFlow Frontend Development Standard

## Source

The source material is maintained outside this repository at:

```text
D:\Ivy\GQ\lyf\Project\2f3cf-main
```

It contains the Alibaba frontend development standard. This project keeps the
source location explicit and applies the following reviewable summary to
browser work:

## Required Practices

- Use semantic HTML and meaningful document structure.
- Use stable, descriptive names for classes, functions, state, and data keys.
- Keep CSS selectors reusable, scoped, and responsive; avoid unexplained magic
  values and unnecessary `!important`.
- Prefer `const`/`let`, small functions, explicit async error handling, and
  visible loading, empty, success, and failure states.
- Keep user-facing errors actionable and never expose secrets or stack traces.
- Escape or safely render untrusted content; do not use `eval`, `new Function`,
  `document.write`, `javascript:` URLs, or unsafe HTML injection.
- Preserve keyboard access, visible focus, accessible names, sufficient
  contrast, and layouts that remain usable on desktop and mobile.
- Keep frontend files and tests in the frontend package with predictable
  lowercase, hyphen-separated names unless the framework requires another
  convention.

The project frontend standards agent checks these rules and runs available
package scripts. The full source remains the authority when a rule is not
covered by this summary.
