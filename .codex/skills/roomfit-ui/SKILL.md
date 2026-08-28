---
name: roomfit-ui
description: Design, implement, or review RoomFit user interfaces and interactions for the 2D canvas, 3D view, furniture inventory, measurement input, drag/drop, rotation, inspectors, mobile measurement mode, warnings, and accessibility. Use for any user-facing RoomFit frontend work.
---

# RoomFit UI

Read `docs/design-docs/ux-ui.md`, `docs/design-docs/interaction-contracts.md`, and `docs/design-docs/design-system.md`.

Product stance:

- Make the app feel like measuring and arranging a home, not operating CAD.
- Keep the central canvas visually dominant.
- Left side is for things to add; right side is for the selected object's properties/actions.
- Reveal controls contextually. Do not build a permanent toolbar of every possible operation.
- Use plain Japanese user-facing copy; avoid CAD jargon.
- Show measurement status with text/icon as well as color.
- Make `↻ 90°` a first-class furniture action.
- Never show resize handles that can accidentally change real furniture dimensions.
- Warnings explain consequence and next action; most do not block placement.
- Mobile uses bottom sheets/guided measurement flow rather than a squeezed desktop layout.

Interaction work must preserve world/domain state separation. Viewport zoom/pan and pointer coordinates are adapters, not persisted geometry.

Before finishing, verify keyboard focus, touch implications, empty/loading/error states, and at least the critical happy path in a real browser when available.
