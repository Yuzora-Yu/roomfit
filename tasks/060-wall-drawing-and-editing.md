# Task 060 — Wall drawing and numeric editing

## Goal
Let users create connected walls in 2D and edit a wall length numerically.

## Read
- `docs/design-docs/geometry.md`
- `docs/design-docs/ux-ui.md`
- `docs/design-docs/interaction-contracts.md`

## Scope
- Add a simple wall-draw tool with straight segment creation.
- Snap near endpoints to create connectivity.
- Visually propose cardinal/90° alignment without overriding explicit dimensions.
- Render walls from domain geometry.
- Select a wall and open an in-context length editor.
- Commit world-space length changes through domain/geometry operations.

## Non-goals
- No freehand stroke recognition beyond simple segment input.
- No sophisticated solver/conflict resolution.

## Acceptance criteria
- Four connected walls can create the rectangle fixture visually and in domain state.
- Editing a wall to 3000mm changes domain length to 3000mm.
- Zoom level does not affect persisted length.
- Selection/measurement UI does not expose CAD jargon.

## Verification
Run geometry tests plus Playwright flow for drawing and editing a rectangle.
