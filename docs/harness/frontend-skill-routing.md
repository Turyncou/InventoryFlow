# Frontend Skill Routing

InventoryFlow uses a staged frontend skill pipeline. Only one skill owns each decision class; later stages review the output of earlier stages.

The cross-cutting `karpathy-guidelines` skill runs before any non-trivial frontend change. It checks assumptions, scope, simplicity, and verification goals, but it does not make frontend decisions.

## Responsibility Matrix

| Stage | Skill | Owns | Does not own |
| --- | --- | --- | --- |
| Explore | `ui-ux-pro-max` | Product type, style direction, density, tokens, typography, interaction concepts, charts | Code edits, final audits, framework migration |
| Implement | `frontend-design` | React/Vite components, CSS, motion, responsive composition, working states | Final performance or standards approval |
| Polish | `impeccable` | Existing-page critique, hierarchy, copy, responsive polish, visual cleanup | Initial style selection, automatic stack migration |
| React review | `vercel-react-best-practices` | Rendering, effects, async flow, bundle and client performance | Visual design and accessibility sign-off |
| Web review | `web-design-guidelines` | Semantics, keyboard, focus, labels, reduced motion, overflow, browser-visible hazards | Visual redesign and automatic fixes |
| Project gate | `checking-frontend-standards` | Repository conventions, typecheck, tests, build and project-specific checks | Product design decisions |

## Required Order

For a new page, run Explore, record accepted decisions in `docs/design/`, then Implement. For an existing page, start with Polish only after confirming the current design direction. Run React review and Web review after edits, then run the project gate and browser acceptance.

Conflicting recommendations are resolved by this order: project standards, accepted feature design, business usability, accessibility, performance, then visual preference. No skill may introduce Tailwind or shadcn/ui into the current plain-CSS stack without a separate approved requirement.

## Durable Outputs

Keep reusable design decisions in `docs/design/`. Keep acceptance evidence in the feature episode. Runtime files under `.impeccable/`, generated caches, and temporary screenshots are not project knowledge.
