# Task 110 — Undo and redo

## Goal
Make core domain mutations reversible and predictable.

## Read
- `docs/design-docs/interaction-contracts.md`
- `docs/design-docs/persistence.md`

## Scope
- Introduce command/history abstraction appropriate to current state architecture.
- Cover furniture move, 90° rotate, placement removal/re-add and wall length change.
- Ensure a drag commits one history entry, not one per pointermove.
- Wire Cmd/Ctrl+Z and Cmd/Ctrl+Shift+Z without hijacking focused inputs.

## Non-goals
- No persistent long-term version history.

## Acceptance criteria
- Move A→B, undo returns exactly A, redo returns exactly B.
- 90° rotate undo restores prior rotation without mutating furniture dimensions.
- Return-to-inventory undo restores the Placement.
- Text input native undo is not broken by global shortcuts.

## Verification
Run command unit tests and Playwright undo/redo flows.
