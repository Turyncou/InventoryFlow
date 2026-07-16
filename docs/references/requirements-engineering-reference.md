# Requirements Engineering Reference

## Purpose

This is the project-local reference used by the goal-oriented requirements
exploration and requirements-analysis agents. It is a concise adaptation of
established requirements-engineering practice, not a reproduction of any
copyrighted publication.

## Source Register

| Source | Publisher / author | Edition or date | Local use |
| --- | --- | --- | --- |
| ISO/IEC/IEEE 29148, Systems and software engineering - Life cycle processes - Requirements engineering | ISO, IEC, IEEE | 2018 edition; confirmed current in 2024; revision work noted in 2026 | lifecycle activities and required information items |
| Impact Mapping | Gojko Adzic and the Impact Mapping community | method reference snapshot, retrieved 2026-07-16 | goal-to-deliverable value chain |
| NASA Systems Engineering Handbook, Requirements Management section | NASA | current web reference snapshot, retrieved 2026-07-16 | bidirectional traceability and verification evidence |
| Guide to Writing Requirements, section on requirement characteristics | INCOSE Requirements Working Group | 2023 update | clear, singular, condition-based, verifiable statements |
| On the Measurement of Inventory Record Inaccuracy | emlyon business school research summary | 2025 research record | market/scenario signal for inventory accuracy and reconciliation |

## Adapted Method

### 1. Goal decomposition

Start with the project goal, then identify measurable outcomes, actors,
behavior changes, capabilities, and candidate deliverables. A deliverable
without a supported outcome is not a requirement candidate.

### 2. Impact map

For each candidate, answer:

- Goal: why does this matter?
- Actor: who can cause, prevent, or consume the outcome?
- Impact: what observable behavior should change?
- Deliverable: what product or engineering change may cause that impact?

This prevents a backlog from becoming a list of attractive but unconnected
features.

### 3. Value gate

Assess market or industry problem value, project engineering value, evidence
quality, complexity, dependencies, risk, and cost of deferral. For InventoryFlow
the gate does not estimate current project revenue or commercial ROI.

### 4. Requirement quality

Each requirement should be singular, unambiguous, necessary, feasible,
traceable, and verifiable. Separate functional behavior from quality
constraints such as performance, availability, security, and usability.

Use this shape when a trigger exists:

```text
WHEN <condition or event> THE SYSTEM SHALL <observable response>.
```

Use Given/When/Then scenarios for stateful, concurrent, failure, security, and
operator-visible behavior.

### 5. Traceability

Maintain links inside the repository:

```text
goal -> impact -> requirement -> design -> code -> test -> acceptance -> release
```

The project capability catalog is the global index. Detailed evidence remains
in requirement plans, design documents, test results, acceptance reports, and
episodes.

## Known Limitations

This reference summarizes methods and does not replace domain invariants,
security rules, Java standards, or user decisions. Market claims require
candidate-specific research and must not be inferred from this summary alone.
