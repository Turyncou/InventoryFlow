---
name: karpathy-guidelines
description: InventoryFlow-wide engineering guardrails for coding-agent behavior. Use before non-trivial implementation or refactoring to surface assumptions, keep changes surgical, avoid speculative complexity, and define verifiable success criteria.
license: MIT
---

# Karpathy Guidelines

Behavioral guardrails derived from public observations about common LLM coding pitfalls.

## InventoryFlow Responsibility Boundary

This is a cross-cutting behavior guardrail, not a role agent. It does not own requirements analysis, architecture, implementation, testing, review, Git integration, or frontend design. Route those responsibilities to the existing project agents and skills in `AGENTS.md`.

Apply it before non-trivial edits and when a previous failure shows an assumption, scope, or verification problem. Do not activate a persona, imitate a person, or change the response language. Keep the user in control of ambiguous or high-impact decisions.

For project workflow, combine it with `clarifying-requirements`, `writing-implementation-plans`, `test-driven-development`, and `verification-before-completion`; do not duplicate their checklists here.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.
