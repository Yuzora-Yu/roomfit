# Task 150 — Measurement conflicts

## Goal
Detect and explain a bounded class of incompatible confirmed measurements without silently modifying them.

## Read
- `docs/design-docs/geometry.md`
- `docs/product-specs/product.md`
- `docs/design-docs/ux-ui.md`

## Scope
- Start with simple orthogonal rectangle conflicts.
- Model conflict result separately from measurement values.
- Highlight affected measurements.
- Provide plain-language next-action UI.
- Add golden conflict fixture (e.g. opposing sides inconsistent under explicit right-angle/closure assumptions).

## Non-goals
- No general-purpose CAD solver.
- No automatic least-squares compromise of confirmed values.

## Acceptance criteria
- Conflicting confirmed values remain unchanged in storage.
- UI says what does not fit and what can be rechecked.
- User can defer resolution.
- Conflict tests are deterministic.

## Verification
Run geometry/domain tests and a focused UI/E2E scenario.
