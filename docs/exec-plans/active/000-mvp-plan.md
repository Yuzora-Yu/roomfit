# MVP execution plan

## Goal

Reach a trustworthy local-first 2D floor planner with furniture inventory, placement, rotation, nearest clearances, collision feedback, persistence and undo/redo; then add derived 3D.

## Sequence

1. `000-bootstrap-workspace.md`
2. `010-domain-foundation.md`
3. `020-geometry-walls.md`
4. `030-room-detection.md`
5. `040-measurements.md`
6. `050-2d-editor-shell.md`
7. `060-wall-drawing-and-editing.md`
8. `070-furniture-inventory.md`
9. `080-placement-drag-rotate.md`
10. `090-distance-and-collision.md`
11. `100-local-persistence.md`
12. `110-undo-redo.md`
13. `120-openings.md`
14. `130-layout-variants.md`
15. `140-derived-3d.md`
16. `150-measurement-conflicts.md`
17. `160-mobile-measurement-mode.md`

## Gates

Do not proceed to 2D interaction before core wall/room geometry tests are stable.

Do not proceed to 3D before placement/world-coordinate state and persistence are stable.

Do not implement a sophisticated constraint solver before the app has explicit measurement provenance and conflict-state UX.
