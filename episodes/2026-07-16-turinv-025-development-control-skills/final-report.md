# Final Report

## Task

Provide project-level entries to control new goal-driven work and resume old
work.

## Context Used

Project routing, existing requirement-start skill, requirement exploration
agent, and conversation command policy.

## Files Changed

Two new skills and related navigation, catalog, progress, and command guidance.

## Verification

`git diff --check`, skill discovery checks, and Codex prompt-input checks
passed. Java tests were not rerun because no Java or build files changed.

## Failure Attribution

None.

## Remaining Risks

Automatic implementation still stops for unsafe branch choices, invariant
conflicts, or decisions that require the user.
