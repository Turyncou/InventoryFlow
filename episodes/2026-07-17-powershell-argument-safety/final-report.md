# Final Report

## Task

Persist repeated PowerShell argument-boundary mistakes as harness capability.

## Context Used

Self-learning, harness evolution, learning signals, user model, and skill
routing documents.

## Files Changed

PowerShell safety skill, skill index, context map, user model, learning signal,
and this episode.

## Verification

Readback, replay construction, diff check, and branch-state checks passed.

## Failure Attribution

The agent lacked a durable PowerShell argument-boundary skill and composed
nested quoting in one interpolated command.

## Remaining Risks

The skill guides model behavior; the shell still reports malformed commands and
repository hooks remain the final commit-message authority.
