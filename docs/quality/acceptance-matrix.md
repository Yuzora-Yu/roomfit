# Acceptance matrix

| Capability | Acceptance |
|---|---|
| Wall drawing | Connected wall segments are selectable domain objects, not just pixels. |
| Numeric wall length | Entered physical length is reflected in domain geometry and survives reload. |
| Zoom/pan | View changes do not mutate persisted physical dimensions. |
| Furniture registration | Name + width + depth creates reusable inventory item. |
| Placement | Inventory item can be placed without cloning/deleting the inventory definition. |
| 90° rotation | Placement orientation changes; furniture width/depth values remain unchanged. |
| Return to inventory | Placement disappears; inventory item remains; undo can restore placement. |
| Clearance | Known fixture returns expected millimeter gap to interior wall face. |
| Collision | Overlapping furniture/wall footprints are detected by world geometry. |
| Auto-save | Reload restores committed state. |
| Undo/redo | Move/rotate and other supported domain mutations invert deterministically. |
| Measurement provenance | Measured vs estimated/derived state remains distinguishable. |
| Conflict handling | Confirmed inconsistent values are surfaced, not silently averaged. |
| 3D view | Uses same placement/wall source of truth as 2D. |
| Layout variants | Shared geometry with independent placement sets. |
