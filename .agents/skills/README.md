# InventoryFlow Skills

Skills are split into two groups.

```text
.agents/skills/
  common/          # Portable engineering workflow skills
  inventoryflow/   # InventoryFlow-specific domain skills
```

## Common Skills

Common skills are reusable across projects. They can be replaced by upstream/community versions if the same workflow is preferred.

| Skill | Use |
| --- | --- |
| `common/using-harness-map` | Start work by reading `AGENTS.md` and routing to the right docs. |
| `common/clarifying-requirements` | Convert vague requests into requirements, acceptance criteria, and non-goals. |
| `common/writing-implementation-plans` | Create executable implementation plans before code changes. |
| `common/test-driven-development` | Add or change behavior with tests first. |
| `common/checking-java-syntax-style` | Run Java syntax, compile, and Alibaba-style coding checks. |
| `common/java-coding-standards` | Full Alibaba Java programming rules. |
| `common/java-design-standards` | Full Alibaba Java design rules. |
| `common/java-exception-logging` | Full Alibaba Java exception and logging rules. |
| `common/java-mysql-database` | Full Alibaba MySQL/database rules. |
| `common/java-project-structure` | Full Alibaba Java project-structure rules. |
| `common/java-security-standards` | Full Alibaba Java security rules. |
| `common/java-unit-testing` | Full Alibaba Java unit-testing rules. |
| `common/systematic-debugging` | Investigate root cause before fixing failures. |
| `common/verification-before-completion` | Verify before claiming work is complete. |
| `common/episode-reporting` | Record meaningful agent runs as episodes. |
| `common/rag-context-curation` | Use RAG/MCP context without blindly trusting it. |
| `common/evolving-harness` | Improve harness docs, skills, rules, and routing from episode evidence. |
| `common/start-requirement-development` | Start a requirement by selecting/reusing release, feature, and work branches. |
| `common/explore-and-start-development` | Read the persisted project direction, select a positive-value requirement, and begin its implementation flow without arguments. |
| `common/continue-project-work` | Resume unfinished work from progress, requirement, test, acceptance, or MR evidence. |
| `common/using-powershell-safely` | Preserve argument boundaries and verify PowerShell commands, especially Git messages and nested quoting. |

## InventoryFlow Skills

InventoryFlow skills are project-bound and should not be copied to another project without adaptation.

| Skill | Use |
| --- | --- |
| `inventoryflow/guarding-inventory-invariants` | Preserve stock and ledger invariants. |
| `inventoryflow/controlling-inventory-concurrency` | Prevent overselling under concurrent order creation. |
| `inventoryflow/ensuring-payment-idempotency` | Make payment callbacks idempotent. |
| `inventoryflow/designing-order-state-machine` | Enforce legal order state transitions. |
| `inventoryflow/auditing-inventory-ledger` | Keep inventory ledger records complete and explainable. |
