#!/usr/bin/env bash
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TARGET_ROOT=${1:-"$HOME/.claude"}
SKILL_SOURCE="$SCRIPT_DIR/.claude/skills/run_multi"
SKILL_TARGET="$TARGET_ROOT/skills/run_multi"
AGENT_SOURCE_DIR="$SCRIPT_DIR/.claude/agents"
AGENT_TARGET_DIR="$TARGET_ROOT/agents"
TIMESTAMP=$(date +%Y%m%d-%H%M%S)

mkdir -p "$TARGET_ROOT/skills" "$AGENT_TARGET_DIR"

if [ -e "$SKILL_TARGET" ]; then
  BACKUP="$SKILL_TARGET.backup-$TIMESTAMP"
  echo "Backing up existing skill to $BACKUP"
  mv "$SKILL_TARGET" "$BACKUP"
fi

cp -R "$SKILL_SOURCE" "$SKILL_TARGET"
echo "Installed skill: $SKILL_TARGET"

for agent in "$AGENT_SOURCE_DIR"/run-multi-*.md; do
  target="$AGENT_TARGET_DIR/$(basename "$agent")"
  if [ -e "$target" ] && ! cmp -s "$agent" "$target"; then
    backup="$target.backup-$TIMESTAMP"
    echo "Backing up existing agent to $backup"
    cp "$target" "$backup"
  fi
  cp "$agent" "$target"
  echo "Installed agent: $target"
done

echo
echo "Done. Restart Claude Code if needed, then run:"
echo "  /run_multi --quick Say hello and name the team"
