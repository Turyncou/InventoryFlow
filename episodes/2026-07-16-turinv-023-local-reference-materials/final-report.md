# Final Report

## Task

Localize external reference material used by project agents and skills.

## Context Used

Harness routing, RAG rules, local standards, goal exploration agent, and
TurInv-021 discovery material.

## Files Changed

Local reference policy, requirements-engineering summary, agent and requirement
updates, navigation updates, and episode evidence. The policy intentionally
leaves approved RAG/MCP runtime sources as an exception.

## Verification

`git diff --check` and Codex prompt routing passed. Active agent and skill
materials contain no external URLs; reusable research is in local Markdown.
Java tests were not rerun because no Java or build files changed.

## Failure Attribution

None.

## Remaining Risks

Future external research must follow the localization policy before becoming a
runtime agent dependency.
