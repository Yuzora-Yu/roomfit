# Review checklist

Review changed behavior, not code style alone.

## P0 — must fix

- Data loss/corruption.
- Physical dimensions or coordinates become incorrect.
- Confirmed measurements are silently changed.
- Inventory furniture is deleted when only a placement should be removed.
- 2D and 3D develop separate authoritative state.
- Persistence stores screen pixels as physical coordinates.
- Security/privacy issue exposing home data beyond intended local scope.

## P1 — should fix before merge

- Geometry result incorrect for a supported case.
- Undo/redo produces different physical state.
- Reload changes geometry/placement.
- Wall thickness handled incorrectly in clearance.
- Drag/rotation action commits multiple unwanted history entries.
- Required acceptance criterion missing.
- Important touch/keyboard interaction unusable.

## P2 — fix or track

- Confusing copy or unnecessary CAD jargon.
- Visual feedback inconsistent with domain state.
- Maintainability issue likely to cause near-term defects.
- Performance issue visible in expected MVP-size projects.

## Review output

For each finding provide:
- severity
- file and line/range when possible
- concrete failure scenario
- why it violates a RoomFit rule
- minimal recommended fix direction

Do not invent findings merely to produce a list. If no substantive issue is found, say so and identify what was verified.
