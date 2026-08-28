# RoomFit Codex Starter Kit

This bundle is intended to be unpacked at the root of a new RoomFit repository before asking Codex to implement the product.

## What this kit does

It gives Codex a durable project map, product constraints, geometry rules, UX rules, acceptance criteria, task specs, reusable skills, and bootstrap prompts. It intentionally does **not** ship a generated application. The first implementation task asks Codex to create the workspace only after reading the rules.

## Start here

1. Unzip this folder into the repository root.
2. Open the repository in Codex.
3. Optionally install the bundled skills globally with:

   ```bash
   ./scripts/install-codex-skills.sh
   ```

   Then restart Codex. The skills also remain in `.codex/skills/` so they travel with the repository.
4. Give Codex the contents of `prompts/00-bootstrap.md`, or simply say:

   > Read AGENTS.md and prompts/00-bootstrap.md. Implement only task 000. Verify everything before you finish.

5. Continue task-by-task. Do not ask Codex to build the whole app in one prompt.

## Recommended execution pattern

- Treat `AGENTS.md` as a map, not the full manual.
- One task per Codex run whenever practical.
- Require tests for geometry/domain changes.
- Run the review skill after each meaningful task.
- Keep generated 3D as a view of the 2D/domain source of truth.
- Never silently alter user-confirmed measurements.

## Repository knowledge hierarchy

1. `AGENTS.md` — always-read map and invariants.
2. `docs/product-specs/` — product intent and MVP boundaries.
3. `docs/design-docs/` — architecture, geometry, UI, persistence and data model.
4. `docs/quality/` — Definition of Done, acceptance and review rules.
5. `tasks/` — bounded implementation units.
6. `.codex/skills/` — reusable procedures Codex can invoke when relevant.

## Technology direction

The starter assumes a TypeScript-first browser application with React, a Canvas scene graph for 2D, Three.js for 3D, IndexedDB for local-first persistence, and a pure TypeScript geometry package. Exact dependency versions should be selected at bootstrap from current stable releases and then locked.

## Important product idea

RoomFit is not a decorative floor-plan app. Its promise is:

> If the room and furniture are measured correctly, the remaining space shown by RoomFit should be trustworthy in the real world.

That trust is the main product asset.
