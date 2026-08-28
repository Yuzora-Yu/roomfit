# Task 020 — Geometry wall primitives

## Goal
Implement pure world-space primitives for vertices, wall length and wall polygons.

## Read
- `docs/design-docs/geometry.md`
- `docs/design-docs/domain-model.md`

## Scope
- Compute wall centerline length from vertices.
- Compute wall direction/unit normal robustly.
- Generate wall thickness polygon from centerline + thickness.
- Provide interior/exterior face helpers only with an explicit side parameter; do not guess room interior yet.
- Add viewport-independent geometry tests.

## Non-goals
- No room detection.
- No UI or Canvas coordinates.
- No constraint solving.

## Acceptance criteria
- 3m horizontal/vertical/diagonal length fixtures are exact within documented tolerance.
- Wall polygon thickness is correct.
- Zero-length wall is handled explicitly (reject/result error), not NaN propagation.
- Geometry package remains framework independent.

## Verification
Run geometry unit tests including edge cases.
