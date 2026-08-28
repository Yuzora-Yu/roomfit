# Task 120 — Doors and windows

## Goal
Attach basic real-dimension doors/windows to walls.

## Read
- `docs/design-docs/domain-model.md`
- `docs/design-docs/ux-ui.md`
- `docs/design-docs/geometry.md`

## Scope
- Add opening domain type if not already present.
- Add door/window to selected wall.
- Edit width, height and wall offset.
- Render simple 2D door/window symbols.
- For doors, represent hinge/swing semantics and optionally derive a swing polygon.

## Non-goals
- No manufacturer libraries.
- No complex multi-panel doors/windows.

## Acceptance criteria
- Opening stays attached to its wall when the wall geometry changes within supported edits.
- Physical offset/width persist in mm.
- Door swing data is semantic, not only a rendered arc.

## Verification
Run domain/geometry tests and a basic Playwright add/edit opening flow.
