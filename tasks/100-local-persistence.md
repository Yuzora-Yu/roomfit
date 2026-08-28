# Task 100 — Local-first persistence and auto-save

## Goal
Persist committed RoomFit state locally and restore it after reload.

## Read
- `docs/design-docs/persistence.md`
- `docs/design-docs/architecture.md`

## Scope
- Add versioned IndexedDB persistence.
- Persist current project/floor, furniture, placements, walls and measurements implemented so far.
- Auto-save committed operations/state without a Save button.
- Show save status.
- Add repository abstraction so UI/domain do not depend directly on IndexedDB APIs.

## Non-goals
- No backend/cloud sync/auth.
- No complex migration history beyond establishing version 1.

## Acceptance criteria
- Reload restores a drawn room and placed furniture with identical world dimensions/positions.
- Screen pixel coordinates are absent from persisted domain state.
- Persistence failure can surface a recoverable status.

## Verification
Run persistence tests and Playwright reload scenario.
