#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_SRC="$SCRIPT_DIR/skills/frontend-craft"

TARGETS=(
  "$HOME/.gemini/config/skills/frontend-craft"
  "$HOME/.claude/skills/frontend-craft"
  "$HOME/.codex/skills/frontend-craft"
  "$HOME/.dsh/skills/frontend-craft"
)

for dest in "${TARGETS[@]}"; do
  mkdir -p "$dest"
  rsync -a --delete "$SKILL_SRC/" "$dest/"
  echo "Synced -> $dest"
done
