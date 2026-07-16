# Verification

- `git diff --check`: passed. Git only reported expected LF-to-CRLF working
  tree warnings.
- `Select-String` confirmed the MR policy and MR agent definition include the
  mandatory standards and CI gate language.

No Java tests were run because this task only changes harness documentation and
agent review policy.
