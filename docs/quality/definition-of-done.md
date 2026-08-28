# Definition of Done

A task is complete only when all applicable items are true.

## Build quality

- TypeScript/typecheck passes.
- Lint/format checks pass if configured.
- Unit tests pass.
- Relevant Playwright tests pass.
- Production build passes for tasks touching the web app.

## Scope quality

- The task acceptance criteria are satisfied.
- No required behavior is left as TODO, placeholder, mock or commented pseudo-code.
- Later-roadmap features were not implemented unless needed to complete the current task cleanly.

## Domain quality

- Millimeter/world-coordinate invariants remain intact.
- Persisted state does not use canvas pixels.
- Furniture definition is not conflated with placement.
- User-confirmed measurements are not silently altered.
- New domain mutations are undoable when the undo system exists.
- Geometry changes have deterministic unit tests.

## UX quality

- User-facing Japanese copy is plain language.
- Core interaction works with mouse; touch implications are handled for touch-enabled features.
- Focus/keyboard behavior is not obviously broken.
- Error/warning copy explains what the user can do next.

## Documentation quality

Update source-of-truth docs only when behavior/architecture changes. Do not duplicate the same rule across many documents.

## Completion report

Codex should report:

1. What changed.
2. Key files changed.
3. Verification actually run and results.
4. Any remaining risks or explicitly deferred items.

Do not claim a test ran if it did not.
