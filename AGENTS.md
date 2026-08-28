# RoomFit agent map

RoomFit is a browser-based real-dimension spatial planning app. Users sketch a room, add measured dimensions, obtain a correct 2D plan, see an automatically derived 3D view, register real furniture, place it by drag/drop, rotate it, keep unplaced items in inventory, and inspect remaining clearances.

## Read before editing

Read only the documents relevant to the task, but always honor the invariants below.

- Product intent: `docs/product-specs/product.md`
- MVP boundary: `docs/product-specs/mvp.md`
- Architecture: `docs/design-docs/architecture.md`
- Domain model: `docs/design-docs/domain-model.md`
- Geometry rules: `docs/design-docs/geometry.md`
- UX/UI rules: `docs/design-docs/ux-ui.md`
- Interaction contracts: `docs/design-docs/interaction-contracts.md`
- Persistence: `docs/design-docs/persistence.md`
- Testing: `docs/design-docs/testing.md`
- Design system: `docs/design-docs/design-system.md`
- Definition of Done: `docs/quality/definition-of-done.md`
- Acceptance matrix: `docs/quality/acceptance-matrix.md`
- Active plans: `docs/exec-plans/active/`
- Implementation tasks: `tasks/`

## Non-negotiable domain invariants

1. World coordinates and physical dimensions are millimeters.
2. Never persist Canvas pixel coordinates as domain coordinates.
3. `packages/geometry` must be pure TypeScript and must not depend on React, Konva, Three.js, browser DOM APIs, or persistence libraries.
4. 2D/domain geometry is the source of truth. Generated 3D meshes are derived views and are not authoritative persisted state.
5. Furniture definition and furniture placement are separate concepts.
6. Removing a furniture placement must not delete the inventory item.
7. User-confirmed measured dimensions must never be silently changed by a solver.
8. Canvas transform handles must never resize real furniture dimensions.
9. Every user-visible domain mutation introduced by a task must participate in undo/redo unless the task explicitly says otherwise.
10. Geometry/domain behavior changes require deterministic unit tests.
11. Collision warnings normally advise; they do not block placement unless a specific task says otherwise.
12. Incomplete measurements are valid state. The product must work progressively from rough to measured.

## Working rules

- Inspect existing code before changing public interfaces.
- Implement the smallest complete solution for the current task; do not pre-build later roadmap items.
- Prefer simple explicit code over speculative abstraction.
- Keep UI state separate from domain state.
- Reuse existing patterns before adding libraries.
- Do not add a backend until a task explicitly requires it.
- Keep local-first behavior intact.
- Use plain, human language in Japanese user-facing copy. Avoid CAD jargon.
- Do not hide geometry errors with visual-only patches.
- Do not weaken tests to make a change pass.

## Verification

Before declaring a task complete, run the relevant checks defined in `docs/quality/definition-of-done.md` and the task file. If a required command cannot run, report the exact blocker and what remains unverified.

## Skills

Use repository skills when their trigger matches the work:

- `$roomfit-task-execution` — execute a bounded RoomFit task.
- `$roomfit-geometry` — geometry, measurement, distance, collision, constraints.
- `$roomfit-ui` — 2D/3D interaction and human-centered UI work.
- `$roomfit-code-review` — final review of a task/diff against RoomFit invariants.
