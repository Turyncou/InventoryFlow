# Task

Introduce layered documentation storage for InventoryFlow.

## User Request

Documentation should be stored by layer:

- stable layer: system architecture, module boundaries, dependency rules, data flow;
- standards layer: all kinds of standards;
- design layer: feature implementation design, progress, result, acceptance,
  and release status;
- plan layer: current iteration, TODOs, and analyzed user requirements.

## Acceptance Criteria

- Layered directories exist with clear ownership.
- New documentation has routing rules.
- Existing legacy paths remain compatible while migration is gradual.
- Harness navigation points agents to the new layered structure.

## Non-Goals

- Do not move every legacy document in one change.
- Do not change Java business behavior.
