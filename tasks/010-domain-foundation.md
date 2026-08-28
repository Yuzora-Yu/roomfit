# Task 010 — Domain foundation

## Goal
Define stable domain types and unit conventions before renderer implementation.

## Read
- `docs/design-docs/domain-model.md`
- `docs/design-docs/architecture.md`

## Scope
- Add branded/documented millimeter and angle conventions as appropriate.
- Define Project, Floor, Vertex, Wall, Measurement, Furniture, Placement and LayoutVariant domain types.
- Add runtime validation/serialization only if the existing stack already has a small suitable library; otherwise keep it typed and explicit.
- Add factories/helpers that create valid default objects without renderer knowledge.
- Add tests proving Furniture and Placement are separate and dimensions remain immutable under placement-only operations.

## Non-goals
- No geometry calculations beyond trivial helpers.
- No IndexedDB implementation.
- No UI.

## Acceptance criteria
- Domain package has no React/Konva/Three dependencies.
- Physical dimensions are named/stored in millimeters.
- Placement contains position/orientation, not copied furniture dimensions.
- Domain tests pass.

## Verification
Run domain unit tests and dependency/type checks.
