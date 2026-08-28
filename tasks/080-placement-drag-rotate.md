# Task 080 — Furniture placement, drag and rotate

## Goal
Place inventory furniture at real scale, drag it and rotate it without mutating physical dimensions.

## Read
- `docs/design-docs/interaction-contracts.md`
- `docs/design-docs/geometry.md`
- `docs/design-docs/ux-ui.md`

## Scope
- Drag/click inventory item into current layout or provide an equivalent accessible add action.
- Render rectangular footprint at world scale.
- Select and drag placed furniture.
- Add first-class `↻ 90°` action.
- Add cardinal snap for any free rotation implementation.
- Implement `所持品へ戻す` as Placement removal only.

## Non-goals
- No resize handles.
- No arbitrary furniture polygons.
- No collision system beyond any minimal visual boundary needed for dragging.

## Acceptance criteria
- 1980x920 item remains 1980x920 after 90° rotation.
- Drag commits world-coordinate Placement position.
- Returning to inventory keeps Furniture.
- Re-adding creates a new Placement referencing the same Furniture.

## Verification
Run geometry/domain tests and Playwright place/drag/rotate/return flow.
