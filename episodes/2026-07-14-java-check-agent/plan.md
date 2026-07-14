# Plan

- Vendor the existing Codex Alibaba Java skills into `.agents/skills/common/java-*`.
- Add `checking-java-syntax-style` as the InventoryFlow router skill.
- Add `harness/hooks/java-syntax-style-agent.ps1` for deterministic Java checks and compile invocation.
- Wire the Java agent into syntax, pre-commit, stop, and functional hook flows.
- Document the standard source and verification command.
- Validate skills, hooks, and a negative Java style scenario.
