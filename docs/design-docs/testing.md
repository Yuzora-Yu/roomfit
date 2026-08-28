# Testing strategy

## Test pyramid

### 1. Geometry/domain unit tests — highest priority

Pure functions and commands must be tested without rendering libraries.

Required classes:
- length and coordinate transforms
- room loop detection
- rotated rectangle footprint
- collisions
- nearest distance
- wall thickness behavior
- placement rotation invariants
- measurement conflict logic when introduced

### 2. Component/interaction tests

Test selection, inspectors, input parsing and undo commands where renderer mocking remains reasonable.

### 3. Playwright E2E

Test a small set of critical journeys in a real browser.

## Golden fixtures

Use readable physical examples instead of random-only tests.

Example:

```text
Room interior: 4000 x 3000mm
Furniture: 1000 x 500mm
Furniture left edge: 600mm from interior left wall
Expected left clearance: 600mm
```

Include a fixture where wall thickness would expose a centerline-distance bug.

## E2E critical journeys

1. Create rectangle room, enter dimensions, reload, values remain.
2. Create furniture 1980x920, place it, rotate 90°, dimensions remain 1980x920.
3. Move furniture, undo, redo.
4. Return furniture to inventory, verify item still exists, undo.
5. Zoom/pan, reload, world dimensions remain unchanged.
6. Selected furniture displays a known clearance from a known wall.

## Test integrity

- Never loosen expected numeric values to mask a geometry regression.
- Use tolerances only where floating-point calculations require them.
- A visual snapshot is not enough evidence for physical correctness.
- Every bug in geometry should add a regression test before or with the fix.
