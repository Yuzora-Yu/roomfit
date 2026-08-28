# Product specification

## Product definition

RoomFit is a real-dimension home-space simulator and furniture inventory. A user can roughly sketch a room, progressively record measured dimensions, converge to a trustworthy 2D floor plan, view a derived 3D representation, register owned or candidate furniture by width/depth/height, drag and rotate those items, and inspect remaining space.

## Primary value proposition

**「その家具、本当に置ける？」を実寸で答える。**

The application should help users make real-world decisions before moving furniture or buying it.

## Core journey

1. Sketch the room roughly.
2. Enter measurements when known.
3. Let the model become more accurate without requiring perfect initial input.
4. Add doors/windows where relevant.
5. Register furniture in a reusable inventory.
6. Drag furniture into the room and rotate it.
7. Show clearances to walls/furniture and warnings for obvious interference.
8. Save alternative layouts.
9. Derive a 3D view from the same source-of-truth model.

## Trust model

Every dimension must have provenance/state. At minimum support:

- unknown
- estimated
- system-derived
- measured/confirmed
- conflicting

Measured values are stronger than sketch shape. A measured value must not be silently rewritten to close geometry.

## User-facing mental model

Users are not editing a CAD model. They are:

- drawing a room,
- measuring it,
- placing furniture,
- checking whether enough space remains.

Expose technical concepts only in an optional precision mode.

## Furniture model

Furniture belongs to the user inventory, not to a room. Placement belongs to a layout variant. This enables reuse across rooms, homes and future moves.

Minimum registration fields:

- name
- width
- depth

Optional initially:

- height
- note
- photo
- manufacturer/product
- source URL
- category/status

## Important interactions

- One-click 90° rotation is first-class.
- Free rotation may exist, with cardinal-angle snapping.
- Furniture dimensions cannot be changed accidentally by drag handles.
- Dragging furniture out of a room is not equivalent to deleting it.
- Selecting furniture reveals nearest useful distances, not a screen full of dimensions.
- Distance labels may later become editable precision controls.

## Product principles

1. Start rough, become precise.
2. Respect explicit measurements.
3. Show the next useful action, not every possible tool.
4. Warn rather than block in most spatial conflicts.
5. Auto-save; do not make users manage save state.
6. Keep incomplete data usable.
7. Make 2D the editing authority; use 3D for comprehension and validation.
8. Optimize for confidence, not visual spectacle.
