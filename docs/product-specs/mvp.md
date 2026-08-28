# MVP boundary

## MVP goal

A user can create one floor, draw a measurable room, register furniture, place and rotate it at real scale, inspect useful remaining distances, and retain state across reloads.

## MVP required

### Floor plan
- Create a project and floor.
- Draw connected wall segments in 2D.
- Normalize rough strokes/segments into straight walls.
- Detect a simple closed room polygon.
- Edit wall length numerically in millimeters internally.
- Zoom and pan without changing world geometry.

### Measurements
- Record measured vs estimated state.
- Display unknown/estimated/measured status.
- Never silently overwrite a confirmed measurement.

### Openings
- Add basic doors and windows on walls.
- Store door/window offset and size.
- Draw simple 2D representations.

### Furniture
- Create reusable inventory items.
- Required: name, width, depth; height optional.
- Drag inventory item into a layout.
- Drag placed furniture.
- Rotate by 90°.
- Support cardinal snapping for free rotation if free rotation is included.
- Return a placement to inventory without deleting furniture.

### Spatial feedback
- Detect simple furniture/wall and furniture/furniture overlap.
- Display nearest useful clearances for selected furniture.
- Use interior wall surface, not wall centerline, as the room-side distance surface.

### Product quality
- Undo/redo for implemented domain mutations.
- Auto-save to local persistence.
- Reload restores state.
- Mouse and touch behaviors are considered.
- Plain-language Japanese UI copy.

## MVP not required

- Photoreal rendering
- AI layout generation
- LiDAR/AR
- Bluetooth laser devices
- Product URL extraction
- Multi-user collaboration
- Full building-code validation
- Delivery-path/move-in simulation
- Arbitrary furniture polygons
- Backend/cloud sync
- DXF/BIM compatibility

## MVP 1.5

- Derived 3D view
- Split 2D/3D view
- Furniture height/default height state
- Layout variants
- Notes/photos
- Better measurement completeness indicator

## MVP 2

- Constraint conflict explanations
- Measurement assistant
- Clearance rules and door swing interference
- Corridor/free-space checks
- Mobile measurement mode
- Layout comparison
