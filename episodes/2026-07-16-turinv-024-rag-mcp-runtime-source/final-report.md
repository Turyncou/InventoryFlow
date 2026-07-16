# Final Report

## Task

Preserve RAG/MCP as an approved runtime knowledge source.

## Context Used

Local-reference policy, RAG/MCP usage guidance, and user correction.

## Files Changed

Policy, RAG/MCP guidance, prior episode wording, and this episode.

## Verification

`git diff --check` passed. The corrected policy distinguishes RAG/MCP runtime
retrieval from ordinary web research. Java tests were not rerun because no Java
or build files changed.

## Failure Attribution

TurInv-023 treated RAG/MCP as ordinary web research and over-localized it.

## Remaining Risks

RAG/MCP results still require reconciliation with project authority files.
