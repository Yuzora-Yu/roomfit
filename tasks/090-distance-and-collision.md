# Task 090 — Clearance and collision engine

## Goal
Provide trustworthy real-world spatial feedback for selected furniture.

## Read
- `docs/design-docs/geometry.md`
- `docs/design-docs/testing.md`
- `docs/design-docs/ux-ui.md`

## Scope
- Compute furniture oriented rectangle polygon.
- Detect furniture/furniture overlap.
- Detect furniture/wall overlap for supported room geometry.
- Compute useful nearest clearances to interior wall faces and nearby furniture.
- Display selected-item clearances and non-blocking warnings.
- Add wall-thickness regression fixture.

## Non-goals
- No full free-space path planning.
- No clearance-rule envelopes yet.

## Acceptance criteria
- Known 600mm fixture reports 600mm clearance to interior wall surface.
- Rotated item overlap detection works.
- Centerline-vs-interior-face bug is covered by test.
- Warnings do not silently move furniture.

## Verification
Run full geometry test suite and a Playwright clearance display scenario.
