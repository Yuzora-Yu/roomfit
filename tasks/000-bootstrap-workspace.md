# Task 000 — Bootstrap workspace

## Goal
Create the minimal TypeScript monorepo/tooling foundation without implementing RoomFit domain behavior.

## Read
- `AGENTS.md`
- `docs/design-docs/architecture.md`
- `docs/quality/definition-of-done.md`

## Scope
- Initialize pnpm workspace and a simple task runner only if useful.
- Create `apps/web` React + TypeScript app.
- Create empty packages: `domain`, `geometry`, `persistence` and optional `ui`.
- Configure strict TypeScript, formatting/linting, Vitest and Playwright.
- Add root scripts for typecheck, test, build and e2e.
- Add a trivial smoke test in each package/app needed to prove wiring.
- Record chosen dependency versions in lockfile.

## Non-goals
- No walls, furniture, measurements or Three.js features.
- No backend, auth or cloud database.
- No design-system expansion beyond a minimal app shell.

## Acceptance criteria
- `pnpm install` succeeds.
- Root typecheck succeeds.
- Root unit test command succeeds.
- Web production build succeeds.
- A minimal Playwright smoke test can open the app.
- `packages/geometry` has no React/Konva/Three/DOM dependency.

## Verification
Run install, typecheck, unit tests, production build and the smoke E2E test.
