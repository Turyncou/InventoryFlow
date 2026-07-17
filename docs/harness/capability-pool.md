# Harness Capability Pool

This registry keeps the project's durable agent capabilities coherent. It is
an index, not a replacement for the owning skill or agent file.

## Lifecycle

- `active`: one authoritative owner is useful and routed.
- `merged`: behavior was combined into another capability; keep the historical
  note but do not create a second owner.
- `retired`: no longer useful, safe, or specific to InventoryFlow.
- `signal`: evidence is insufficient for a durable change.

After every completed feature, the harness-learning agent audits affected
entries and records `keep`, `merge`, `refine`, `retire`, or `signal` in the
episode. Prefer refining or merging over adding a new skill.

## Active Capabilities

| Capability | Authoritative owner | Scope | Review result |
| --- | --- | --- | --- |
| Harness context routing | `.agents/skills/common/using-harness-map` | session and document routing | keep |
| Requirement development | `.agents/skills/common/start-requirement-development` | requirement-to-branch flow | keep |
| Verification before completion | `.agents/skills/common/verification-before-completion` | evidence before completion claims | keep |
| Self-learning and capability audit | `docs/harness/self-learning.md`, `.agents/agents/harness-learning-agent.md` | feature retrospection and pool maintenance | refine |
| PowerShell argument safety | `.agents/skills/common/using-powershell-safely` | shell, Git, path, and quoting safety | keep |
| Java syntax and style | `.agents/skills/common/checking-java-syntax-style` | Java compile and Alibaba checks | keep |
| Frontend standards | `.agents/skills/common/checking-frontend-standards` | browser source and package checks | keep |
| Production database verification | `docs/design/TurInv-031-production-db-lock-isolation-verification.md`, `app/src/test/java/com/turyn/inventoryflow/order/PostgreSqlOrderConcurrencyTests.java` | PostgreSQL lock and isolation evidence | keep |
| Server API load/stress baseline | `harness/testing/run-server-load-test.ps1`, `harness/testing/k6/server-load-test.js` | Conservative local smoke, load, and stress proof for core APIs | keep |
| Inventory invariants | `.agents/skills/inventoryflow/guarding-inventory-invariants` | stock, order, payment, ledger safety | keep |
| Inventory concurrency | `.agents/skills/inventoryflow/controlling-inventory-concurrency` | concurrent reservation behavior | keep |

## Audit Rules

1. Search existing capabilities before adding a skill or agent.
2. A capability must have one owner, one routing entry, and a verification
   method.
3. Merge overlapping instructions instead of making agents read both forever.
4. Retire stale entries only with evidence and a replacement or explanation.
5. Keep user preferences in `docs/harness/user-model.md`, not in capability
   definitions.
