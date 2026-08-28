---
name: roomfit-code-review
description: Perform a final correctness-focused review of RoomFit code changes against the active task, AGENTS.md invariants, geometry trust rules, persistence separation, undo behavior, and human-centered UI requirements. Use before merging a RoomFit task or when asked to audit a diff/branch.
---

# RoomFit code review

Read `AGENTS.md`, the active task, and `docs/quality/review-checklist.md`. Read geometry/UI source-of-truth docs only when touched by the diff.

Review for failure scenarios, not stylistic preferences.

Prioritize:

1. real-world dimensional correctness,
2. data loss or incorrect persistence,
3. measurement provenance/conflict handling,
4. furniture-vs-placement separation,
5. undo/redo determinism,
6. 2D/3D source-of-truth violations,
7. missing acceptance criteria/tests,
8. interaction/accessibility regressions.

Report findings as P0/P1/P2 with file path and line/range when possible, a concrete reproduction scenario, violated rule, and minimal fix direction.

Do not modify code unless explicitly asked. Do not manufacture findings. If the diff appears sound, say what you checked and which verification evidence is still missing.
