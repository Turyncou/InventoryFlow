# Verification

- `git diff --check`: passed. Git only reported expected LF-to-CRLF working
  tree warnings.
- `Select-String` confirmed the MR policy and MR agent definition include the
  mandatory standards and CI gate language.
- `git merge-base --is-ancestor work/TurInv-013-minimum-runnable-framework
  release/0.1.0`: passed before cleanup.
- `git merge-base --is-ancestor origin/work/TurInv-013-minimum-runnable-framework
  origin/release/0.1.0`: passed before cleanup.
- Deleted merged TurInv-013 development branch locally and remotely.
- Commit-message hook accepted a valid typed subject:
  `TurInv-014 docs "完善分支与提交规范"`.
- Commit-message hook rejected an untyped subject:
  `TurInv-014 "缺少类型"`.

No Java tests were run because this task only changes harness documentation and
agent review policy.
