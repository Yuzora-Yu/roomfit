# Interaction contracts

These contracts are behavioral requirements, independent of renderer implementation.

## Select furniture

Given an unselected placed item, pointer/click selects it and shows contextual controls without moving it.

## Drag furniture

1. Pointer down selects.
2. Movement beyond threshold starts drag.
3. Domain position is previewed in world coordinates.
4. Snap may adjust preview position.
5. Collision/clearance feedback updates.
6. Pointer up commits exactly one placement-move command.
7. Undo returns to the pre-drag world position.

## Rotate furniture 90 degrees

- Placement rotation changes by +90° normalized to the chosen angle range.
- Furniture width/depth values do not mutate.
- Collision/clearance results recompute.
- Action is undoable.

## Return furniture to inventory

- Delete/deactivate Placement only.
- Furniture remains searchable in Inventory.
- Undo restores Placement.

## Change wall length

- Parse human input into millimeters.
- Create/update the measurement state.
- Apply the domain geometry operation.
- If a confirmed constraint conflict exists, preserve the confirmed input and surface the conflict rather than silently modifying another confirmed value.
- Re-render 2D and any derived 3D.

## Zoom/pan

- Changes viewport transform only.
- Persisting/reloading domain geometry produces identical physical coordinates regardless of viewport.

## Auto-save

- Local domain mutation is reflected immediately.
- Local persistence follows without requiring Save.
- UI exposes `保存済み`, `保存中…`, or offline state.
- Failed remote sync in a future phase must never discard local edits.

## Keyboard desktop defaults

- Arrow: 10mm nudge.
- Shift + Arrow: 100mm.
- Alt/Option + Arrow: 1mm precision nudge if platform/browser behavior allows safely.
- R: 90° rotate when focus is not inside an input.
- Escape: clear selection/cancel transient operation.
- Cmd/Ctrl+Z: undo.
- Cmd/Ctrl+Shift+Z: redo.

Keyboard shortcuts must not hijack text-field editing.
