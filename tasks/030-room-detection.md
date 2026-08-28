# Task 030 — Simple room detection

## Goal
Detect a valid simple closed room from connected walls and expose a stable room polygon.

## Read
- `docs/design-docs/geometry.md`
- `docs/design-docs/testing.md`

## Scope
- Build endpoint connectivity using domain IDs/coordinates.
- Detect a simple closed loop for MVP cases.
- Produce ordered polygon vertices and area.
- Return explicit invalid results for disconnected/self-intersecting malformed input.
- Add rectangle and L-shape golden fixtures.

## Non-goals
- No multiple nested rooms/holes.
- No automatic repair of malformed topology.
- No constraint solver.

## Acceptance criteria
- 3000x4000 rectangle area = 12,000,000 mm².
- L-shape fixture produces expected area/order.
- Disconnected loop is not accepted as a room.
- Self-intersection is reported, not filled anyway.

## Verification
Run all geometry tests and fixture suite.
