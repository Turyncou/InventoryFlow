# Design Layer

This layer stores feature-level design and delivery evidence.

## Feature Design Folder Format

Use one folder per feature:

```text
docs/design/<feature-name>/
  requirements.md
  design.md
  progress.md
  implementation-result.md
  acceptance-result.md
  release-status.md
```

## Rules

- A `feature/*` branch should have one matching design folder when the feature
  is substantial.
- Development MRs update progress or implementation result when the change is
  meaningful.
- Feature-to-release MRs must update acceptance result and release status.
