# Task 140 — Derived 3D view

## Goal
Add a simple 3D view generated from the same domain geometry and placements as 2D.

## Read
- `docs/design-docs/architecture.md`
- `docs/product-specs/mvp.md`
- `docs/design-docs/ux-ui.md`

## Scope
- Integrate Three.js renderer.
- Generate wall/floor meshes from domain geometry.
- Render furniture as dimensionally correct simple primitives/category placeholders.
- Add 2D / Split / 3D switch.
- Keep selection identity synchronized where practical.

## Non-goals
- No photoreal materials, asset marketplace or precision 3D drag.

## Acceptance criteria
- Moving/rotating furniture in 2D updates 3D from the same Placement.
- 3D meshes/positions are not authoritative persisted state.
- Furniture primitive respects width/depth/height; missing height is visibly/default-state handled, not falsely marked measured.

## Verification
Run build/tests and Playwright smoke test that a known placement appears consistently in 2D and 3D.
