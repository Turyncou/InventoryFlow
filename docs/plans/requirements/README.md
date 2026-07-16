# Requirement Starts

This folder stores generated planning files created when a requirement
development flow begins.

Use:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File harness/startup/start-requirement-development.ps1 `
  -Requirement "..." `
  -FeatureName "..." `
  -ReleaseBranch "release/<version>"
```

Each file should stay concise and should be updated as the requirement gains
acceptance criteria, design status, implementation result, and verification
evidence.

The global navigation for all requirements and implemented capabilities is
`docs/stable/project-capability-catalog.md`. Keep completed capabilities in
that catalog; do not remove them when their feature plan is finished.
