# Task 050 — 2D editor shell and viewport transform

## Goal
Create the primary 2D editing canvas with world↔screen transforms, zoom, pan and selection shell.

## Read
- `docs/design-docs/ux-ui.md`
- `docs/design-docs/architecture.md`
- `docs/design-docs/interaction-contracts.md`

## Scope
- Implement desktop app frame: header, left add/inventory region, central canvas, right inspector.
- Implement world-to-screen and screen-to-world transform adapter.
- Implement zoom/pan that affects viewport only.
- Add empty state and basic selection state shell.
- Ensure resize responsiveness.

## Non-goals
- No wall drawing yet.
- No furniture placement yet.
- No 3D.

## Acceptance criteria
- Zoom/pan never mutate world coordinates.
- A test can round-trip a known world point through viewport transforms.
- Main canvas remains usable across common desktop sizes.
- UI copy uses plain Japanese for user-visible labels.

## Verification
Run typecheck, unit tests, build and relevant Playwright smoke tests.
