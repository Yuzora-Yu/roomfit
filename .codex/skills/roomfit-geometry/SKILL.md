---
name: roomfit-geometry
description: Implement or review RoomFit geometry, measurements, wall topology, room polygons, furniture footprints, placement rotation, collision, nearest clearances, wall thickness, or measurement constraints. Use whenever a change can affect real-world dimensions or spatial correctness.
---

# RoomFit geometry

Read `docs/design-docs/geometry.md`, `docs/design-docs/domain-model.md`, and `docs/design-docs/testing.md` before changing spatial behavior.

Rules:

- Treat world coordinates and physical dimensions as millimeters.
- Keep geometry code pure and renderer independent.
- Never use Canvas/DOM bounding boxes as physical collision truth.
- Measure room clearances to the interior wall surface, not wall centerline.
- Rotate Placement orientation without mutating Furniture width/depth.
- Treat rough sketch shape as weaker evidence than explicit measurements.
- Never silently modify a confirmed measurement to satisfy closure.
- Return explicit invalid/conflict results instead of NaN, hidden repairs, or visual-only fixes.

Workflow:

1. Express the case as a small world-space fixture.
2. Add/confirm a deterministic unit test before or with the implementation.
3. Implement the minimal geometry operation using explicit tolerances.
4. Test cardinal, rotated and degenerate cases relevant to the change.
5. If rendering disagrees with geometry, fix the adapter/rendering layer unless the domain result is actually wrong.

For bugs, always add a regression fixture reproducing the physical failure.
