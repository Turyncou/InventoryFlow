# Documentation Layers

InventoryFlow documentation is stored by stability and purpose. New durable
documents should use the layered structure below instead of adding more files
directly under legacy topic folders.

## Stable Layer: `docs/stable/`

Long-lived project truth that should change rarely:

- system architecture diagrams;
- module boundaries and dependency rules;
- data flow and state transition maps;
- domain model facts that constrain implementation.

Use this layer before changing architecture, domain invariants, or cross-module
contracts.

## Standards Layer: `docs/standards/`

Rules that govern how work is performed:

- coding, testing, security, CI, and review standards;
- branch and MR workflow;
- hook and verification policy;
- harness operating rules.

Use this layer when deciding whether an implementation or workflow is allowed.

## Design Layer: `docs/design/`

Feature-level design and delivery evidence:

- implementation design for a specific feature;
- development progress;
- implementation result;
- acceptance result;
- release or rollout status.

Use this layer to understand how a feature was designed and delivered.

## Plan Layer: `docs/plans/`

Current and future work:

- current iteration plan;
- backlog and TODOs;
- analyzed user requirements before implementation starts;
- open decisions and sequencing.

Use this layer to choose what to build next.

## Legacy Compatibility

Existing `docs/domain/`, `docs/engineering/`, and `docs/harness/` files remain
valid compatibility entry points until migrated. When a legacy document changes
substantially, prefer moving or splitting its durable content into the matching
layer and updating navigation.
