# Codex operating guide for RoomFit

Last reviewed against OpenAI public guidance: 2026-08-28.

## Why this repository is structured this way

OpenAI's current guidance favors a short `AGENTS.md` that acts as a map into structured repository documentation instead of a giant instruction manual. Long-running coding work benefits from bounded issue-like tasks with concrete file paths, acceptance criteria and verification.

RoomFit therefore keeps:

- persistent high-priority invariants in `AGENTS.md`,
- detailed source-of-truth knowledge under `docs/`,
- bounded work units in `tasks/`,
- reusable procedures in Codex Skills.

## Task sizing

Prefer a task that is understandable as one pull request or issue and has independently verifiable acceptance criteria. If a task begins touching unrelated modules or requires speculative future architecture, split it before continuing.

Codex should be allowed to inspect the repository and run tests, but the task should define what counts as done.

## Skills

A Codex skill is a folder with a required `SKILL.md` containing YAML frontmatter with `name` and `description`, plus Markdown instructions. Supporting `scripts/`, `references/`, and `assets/` are optional. `agents/openai.yaml` is recommended for UI-facing skill metadata.

This kit includes repository-local skill folders in `.codex/skills/` and an installer that copies them to `${CODEX_HOME:-~/.codex}/skills`. After installing new global skills, restart Codex.

Keep skills lean. Their metadata is always discoverable; the body should load only when relevant, and bulky reference material should remain outside the skill or in referenced resources.

## Prompt style

Use issue/PR-style prompts:

- name the task file,
- name relevant source-of-truth docs,
- state non-goals,
- require tests and verification,
- require an honest completion report.

Avoid repeating every repository invariant in each prompt; that belongs in `AGENTS.md`.

## Parallel agents

Parallelize only after interfaces are stable enough to reduce merge conflict and semantic drift. Good independent lanes after the domain/geometry foundation are stable include:

- 2D renderer/UI work,
- inventory UI,
- persistence adapters,
- 3D renderer,
- focused QA/review.

Avoid parallel agents independently redesigning the geometry/domain interface.

## Review loop

A recommended loop per task:

1. Implement with `$roomfit-task-execution`.
2. Run required checks.
3. Review with `$roomfit-code-review`.
4. Fix accepted findings and add regression tests.
5. Move completed execution plans/tasks only after verification evidence exists.

## Official references

- OpenAI, “How OpenAI uses Codex”: https://openai.com/business/guides-and-resources/how-openai-uses-codex/
- OpenAI, “Harness engineering: leveraging Codex in an agent-first world”: https://openai.com/index/harness-engineering/
- OpenAI, “Unrolling the Codex agent loop”: https://openai.com/index/unrolling-the-codex-agent-loop/
- OpenAI Skills / Skill Creator examples: https://github.com/openai/skills
- OpenAI Codex repository examples: https://github.com/openai/codex
- OpenAI Developers: https://developers.openai.com/

These external docs evolve. Re-check them before changing Codex-specific configuration or distribution conventions.
