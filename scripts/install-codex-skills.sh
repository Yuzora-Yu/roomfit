#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE="$ROOT/.codex/skills"
CODEX_HOME_DIR="${CODEX_HOME:-$HOME/.codex}"
DEST="$CODEX_HOME_DIR/skills"

mkdir -p "$DEST"

for skill_dir in "$SOURCE"/*; do
  [[ -d "$skill_dir" ]] || continue
  name="$(basename "$skill_dir")"
  target="$DEST/$name"
  if [[ -e "$target" ]]; then
    echo "skip: $name already exists at $target" >&2
    continue
  fi
  cp -R "$skill_dir" "$target"
  echo "installed: $name -> $target"
done

echo "Restart Codex to pick up newly installed skills."
