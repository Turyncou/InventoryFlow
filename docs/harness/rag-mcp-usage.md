# RAG/MCP Usage

Use RAG/MCP when local project documents are insufficient or when an agent needs examples, prior decisions, or external project context indexed in the RAG backend.

## Recommended Flow

1. Use `rag_list_groups` to find the relevant retrieval group.
2. Use `rag_retrieve` with a focused query.
3. Record useful retrieved context in `episodes/.../context.md`.
4. Reconcile retrieved content with authority files in this repository.

## Rules

- Do not treat retrieved context as authoritative by itself.
- Do not use RAG output to override `docs/domain/invariants.md`.
- Prefer focused queries over broad ones.
- Include query text and useful chunk references in the episode context file.

## External Material Localization

RAG/MCP or web research is an acquisition step, not a runtime dependency for
agents. Before external findings become part of an agent, skill, plan, or
standard, store a permitted local source file or a concise Markdown summary in
the repository. Agents must reference the local path and must not instruct the
next model to open an external URL. Follow `docs/standards/local-reference-materials.md`.

## Good Query Examples

```text
inventory reservation conditional update optimistic locking Java Spring Boot
```

```text
payment callback idempotency unique payment number transaction boundary
```

```text
order status state machine illegal transition tests
```
