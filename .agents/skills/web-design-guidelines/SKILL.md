---
name: web-design-guidelines
description: Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices".
metadata:
  author: vercel
  version: "1.0.0"
  argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

Review files for compliance with Web Interface Guidelines.

## InventoryFlow Responsibility Boundary

This skill is the deterministic web-quality reviewer. Focus on semantic HTML, keyboard access, focus visibility, labels and errors, reduced motion, touch targets, responsive overflow, image dimensions, and browser-visible performance hazards. Report findings; do not redesign the visual language or rewrite components automatically.

Run it after implementation and before UI acceptance. Pair it with `checking-frontend-standards`; the latter remains authoritative for project-specific frontend rules. Use `impeccable` for visual polish and `vercel-react-best-practices` for React rendering and bundle performance.

## How It Works

1. Use the project-local guideline digest at `docs/standards/frontend-web-guidelines.md`
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in the fetched guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

The project-local digest is the review source so normal reviews do not depend on network access. Update it deliberately when the upstream guideline set changes; do not fetch remote content during an ordinary review.

Fetch fresh guidelines before each review:

```
https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md
```

Use WebFetch to retrieve the latest rules. The fetched content contains all the rules and output format instructions.

## Usage

When a user provides a file or pattern argument:
1. Fetch guidelines from the source URL above
2. Read the specified files
3. Apply all rules from the fetched guidelines
4. Output findings using the format specified in the guidelines

If no files specified, ask the user which files to review.
