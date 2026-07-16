# Task

User asked to adjust the MR agent so it checks not only design quality, but
also whether changes satisfy coding standards and CI constraints.

## Acceptance Criteria

- MR policy makes standards and CI evidence mandatory when relevant files
  change.
- MR agent output explicitly reports the gate result.
- Missing gate evidence prevents approval.

## Non-Goals

- Do not change Java product behavior.
- Do not implement a new checker script in this task.
