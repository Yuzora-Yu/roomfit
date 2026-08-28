# Architecture

## Dependency direction

Use a TypeScript monorepo with strict dependency direction.

```text
apps/web
  -> packages/domain
  -> packages/geometry
  -> packages/persistence
  -> packages/ui (optional shared UI)

rendering/2d adapters -> domain + geometry
rendering/3d adapters -> domain + geometry
```

`packages/geometry` is the lowest-level spatial package and must remain UI/framework independent.

## Suggested workspace

```text
apps/
  web/
packages/
  domain/
  geometry/
  persistence/
  ui/
tests/
  geometry-fixtures/
  e2e/
```

The bootstrap task may adjust exact names if justified, but must preserve separation of concerns.

## Frontend direction

- React + TypeScript.
- A Canvas scene-graph library such as Konva/react-konva for 2D interaction.
- Three.js for 3D.
- A small explicit client state store such as Zustand.
- IndexedDB via a small wrapper such as Dexie for local-first persistence.
- Vitest for unit tests.
- Playwright for end-to-end interaction tests.

Select current stable versions during bootstrap and lock them. Avoid unnecessary frameworks.

## Source of truth

Persist domain state:

- vertices
- walls
- openings
- rooms or derivable room metadata
- measurements
- furniture definitions
- placements
- layout variants

Do not persist:

- Canvas pixels
- transient selection/hover state
- generated Three.js meshes
- view camera state unless explicitly useful as user preference

## 2D and 3D

2D and 3D are projections of the same domain model. A user move commits one placement mutation. Both renderers observe that mutation.

Never maintain separate authoritative 2D and 3D object positions.

## Backend

Do not add a backend for MVP unless a task explicitly introduces cloud sync. Local-first is intentional because it reduces architecture surface while proving core geometry/UX.

## Performance strategy

Start simple. During drag, compute only nearby/lightweight spatial feedback. Add spatial indices only when profiling justifies them.
