# Geometry specification

## Coordinate system

- Physical world values are millimeters.
- Choose one documented 2D axis convention and keep it consistent.
- Viewport transforms map world millimeters to screen pixels and back.
- Zoom changes the viewport transform, never domain dimensions.

## Wall representation

A wall is defined by two vertices plus thickness and height. The user-facing measurable room boundary is the interior wall surface, not automatically the wall centerline.

## Rough drawing

Rough input is evidence of intent, not authoritative geometry.

Allowed normalization:

- straightening a stroke into a segment,
- connecting close endpoints,
- proposing cardinal/90-degree alignment.

Do not let a rough sketch override a later confirmed measurement.

## Room detection

MVP supports simple closed wall loops. Room detection should:

1. Build connectivity from wall endpoints.
2. Identify valid closed cycles without relying on pixel coincidence.
3. Reject/self-report malformed loops such as disconnected endpoints or self-intersections.
4. Produce a stable polygon ordering.

Do not hide invalid topology by rendering a filled polygon anyway.

## Furniture footprint

MVP furniture is a rectangle centered or anchored using a documented convention. Rotation produces an oriented rectangle polygon in world space. The furniture definition dimensions remain unchanged when placement rotation changes.

## Collision

MVP collision classes:

- furniture vs wall interior boundary/polygon
- furniture vs furniture footprint
- optional opening/swing zones when implemented

Use geometry intersection, not DOM/Canvas bounding boxes.

## Nearest clearance

For selected rectangular furniture, report useful distances from furniture edges toward nearby walls/furniture. Cardinal unrotated cases must be exact and deterministic.

For arbitrary rotation, prefer a mathematically defined shortest/normal projection distance. If a distance is ambiguous, omit it rather than show a misleading number.

## Wall thickness

Distances inside a room use the interior wall face. Tests must catch implementations that accidentally measure to centerline.

## Numeric behavior

- Persist intended physical values as integer millimeters.
- Intermediate calculations may use floating point.
- Normalize/round at domain boundaries deliberately.
- Avoid exact floating-point equality for computed angles/coordinates.

## Constraints and conflicts

Initial implementation may use local rules. Later constraint solving may enforce:

- measured wall length
- explicit angle
- perpendicular/parallel hints
- endpoint coincidence
- room closure

Priority:

1. confirmed user measurements
2. explicit user angle/geometry assertions
3. opening placement constraints
4. inferred right angles/cardinal alignment
5. sketch appearance

A solver must return a conflict when confirmed constraints cannot coexist. It must not silently compromise confirmed measurements using least-squares adjustment.

## Golden geometry fixtures

Maintain deterministic fixtures for at least:

- 3000 x 4000 rectangle
- L-shaped room
- nearly-90-degree sketch normalization
- rotated furniture
- two-furniture gap
- wall-thickness clearance
- door swing zone when implemented
- conflicting rectangle measurements when solver work begins
