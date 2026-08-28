#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

required = [
    "AGENTS.md",
    "README.md",
    "docs/product-specs/product.md",
    "docs/product-specs/mvp.md",
    "docs/design-docs/architecture.md",
    "docs/design-docs/geometry.md",
    "docs/design-docs/ux-ui.md",
    "docs/quality/definition-of-done.md",
    "prompts/00-bootstrap.md",
]
for rel in required:
    if not (ROOT / rel).is_file():
        errors.append(f"missing required file: {rel}")

agents = ROOT / "AGENTS.md"
if agents.exists():
    lines = agents.read_text(encoding="utf-8").splitlines()
    if len(lines) > 140:
        errors.append(f"AGENTS.md is too long for a map ({len(lines)} lines; keep <=140)")

required_task_headings = ["## Goal", "## Scope", "## Non-goals", "## Acceptance criteria", "## Verification"]
for task in sorted((ROOT / "tasks").glob("[0-9][0-9][0-9]-*.md")):
    text = task.read_text(encoding="utf-8")
    for heading in required_task_headings:
        if heading not in text:
            errors.append(f"{task.relative_to(ROOT)} missing heading {heading}")

skill_names: set[str] = set()
for skill_dir in sorted((ROOT / ".codex/skills").iterdir()):
    if not skill_dir.is_dir():
        continue
    skill = skill_dir / "SKILL.md"
    ui = skill_dir / "agents/openai.yaml"
    if not skill.is_file():
        errors.append(f"{skill_dir.relative_to(ROOT)} missing SKILL.md")
        continue
    text = skill.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{skill.relative_to(ROOT)} invalid YAML frontmatter block")
        continue
    front = m.group(1)
    name_match = re.search(r"^name:\s*(.+)$", front, re.M)
    desc_match = re.search(r"^description:\s*(.+)$", front, re.M)
    extra_keys = [
        line.split(":", 1)[0].strip()
        for line in front.splitlines()
        if ":" in line and line.split(":", 1)[0].strip() not in {"name", "description"}
    ]
    if not name_match or not desc_match:
        errors.append(f"{skill.relative_to(ROOT)} requires name and description")
    else:
        name = name_match.group(1).strip()
        if name in skill_names:
            errors.append(f"duplicate skill name: {name}")
        skill_names.add(name)
        if name != skill_dir.name:
            errors.append(f"skill folder/name mismatch: {skill_dir.name} vs {name}")
    if extra_keys:
        errors.append(f"{skill.relative_to(ROOT)} unexpected frontmatter keys: {extra_keys}")
    if not ui.is_file():
        errors.append(f"{skill_dir.relative_to(ROOT)} missing agents/openai.yaml")
    else:
        uit = ui.read_text(encoding="utf-8")
        if "display_name:" not in uit or "short_description:" not in uit or "default_prompt:" not in uit:
            errors.append(f"{ui.relative_to(ROOT)} missing recommended interface fields")
        if name_match and f"${name_match.group(1).strip()}" not in uit:
            errors.append(f"{ui.relative_to(ROOT)} default_prompt should mention ${name_match.group(1).strip()}")

if errors:
    print("RoomFit Codex kit validation FAILED", file=sys.stderr)
    for err in errors:
        print(f"- {err}", file=sys.stderr)
    sys.exit(1)

print(f"RoomFit Codex kit validation OK: {len(skill_names)} skills, "
      f"{len(list((ROOT/'tasks').glob('[0-9][0-9][0-9]-*.md')))} numbered tasks")
