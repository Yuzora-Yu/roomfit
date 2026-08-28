---
name: roomfit-task-execution
description: Execute a bounded RoomFit implementation task from `tasks/` while preserving repository invariants, limiting scope, adding acceptance tests, running verification, and reporting what actually passed. Use for feature implementation, bug fixes, refactors, or task-file work in the RoomFit repository.
---

# RoomFit task execution

1. Read `AGENTS.md`.
2. Read the requested task file and only the source-of-truth docs it links.
3. Inspect existing code before changing interfaces or adding dependencies.
4. Restate the task internally as: goal, required behavior, non-goals, acceptance criteria, verification.
5. Implement the smallest complete change that satisfies the task. Do not pre-build later tasks.
6. Add deterministic tests for domain/geometry behavior and focused E2E coverage when the task requires user interaction.
7. Run the task verification plus applicable Definition of Done checks.
8. Fix regressions caused by the change; do not weaken tests.
9. Finish with a concise report: changes, key files, verification run/results, remaining risks/deferred items.

If task instructions conflict with RoomFit invariants in `AGENTS.md`, stop the conflicting implementation choice and preserve the invariant. If the product docs themselves conflict, call out the exact conflict rather than inventing a new rule.
