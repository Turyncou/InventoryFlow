# Local Reference Materials Standard

## Rule

Agents, skills, plans, and project standards must use repository-local
reference material during normal execution. Do not write an external URL as
the only way to reuse a method or claim.

External research is allowed during discovery. Before the result is used by a
project agent, either:

1. store a legally redistributable source file under `docs/references/`; or
2. write a concise project-owned Markdown summary under `docs/standards/` or
   `docs/references/`.

The summary must preserve source title, publisher or author, edition/date,
retrieval date, scope, key claims, adapted rules, and known limitations. Do not
copy copyrighted standards in full. Source names and bibliographic metadata are
enough; runtime agents must not be sent to browse the source.

## Agent Contract

When an agent needs external knowledge:

- search and assess authoritative material during research;
- reconcile it with InventoryFlow authority files and invariants;
- summarize only the reusable method and project-specific interpretation;
- reference the local Markdown path from the agent or skill;
- record the research decision in the episode context.

Do not add a naked URL, “read this page”, or “follow the linked guide” to an
agent, skill, requirement, or standard. Existing historical URLs should be
migrated when the file is next touched.

## Freshness

Local summaries are project snapshots, not universal authority. When a source
may have changed, repeat the research, update the local summary's edition and
retrieval date, and record the change. Do not silently replace an older rule;
state what changed and why.
