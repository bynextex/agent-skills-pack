#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/bynextex/agent-skills-pack.git"
TARGET_DIR="${1:-$HOME/.agents/skills}"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Cloning agent-skills-pack..."
git clone --depth 1 "$REPO_URL" "$TMP_DIR/repo" >/dev/null 2>&1

mkdir -p "$TARGET_DIR"
for skill in "$TMP_DIR/repo/plugin/skills/"*; do
  name="$(basename "$skill")"
  rm -rf "$TARGET_DIR/$name"
  cp -R "$skill" "$TARGET_DIR/$name"
  echo "Installed skill: $name -> $TARGET_DIR/$name"
done

echo "Done! All skills installed to $TARGET_DIR"
