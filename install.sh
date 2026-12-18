#!/usr/bin/env sh
# Single-command cross-agent installer for sdlc-autopilot.
# Usage:
#   Project-level (run at root of any project):
#     curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh
#   Global (available across all projects):
#     curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --global
#   Update / Uninstall / IDE Rule Adapters:
#     ... | sh -s -- --update
#     ... | sh -s -- --uninstall
#     ... | sh -s -- --with-adapters

set -eu

REPO_URL="${SDLC_AUTOPILOT_REPO:-https://github.com/radixdt3522-Akash-Singh/sdlc-autopilot.git}"
BRANCH="${SDLC_AUTOPILOT_BRANCH:-main}"
SKILL_NAME="sdlc-autopilot"
MODE="project"
ACTION="install"
WITH_ADAPTERS=0

for arg in "$@"; do
  case "$arg" in
    --global|-g) MODE="global" ;;
    --project|-p) MODE="project" ;;
    --update|-u) ACTION="install" ;;
    --uninstall) ACTION="uninstall" ;;
    --with-adapters) WITH_ADAPTERS=1 ;;
    --help|-h)
      echo "Usage: install.sh [--project | --global] [--update | --uninstall] [--with-adapters]"
      exit 0
      ;;
  esac
done

if [ "$MODE" = "global" ]; then
  BASE_ROOT="$HOME"
  PRIMARY_DIR="$HOME/.claude/skills/$SKILL_NAME"
  LINK_TARGETS="
$HOME/.gemini/config/skills/$SKILL_NAME
$HOME/.gemini/skills/$SKILL_NAME
$HOME/.codex/skills/$SKILL_NAME
$HOME/.cursor/skills/$SKILL_NAME
$HOME/.agent/skills/$SKILL_NAME
"
else
  BASE_ROOT="$(pwd)"
  PRIMARY_DIR="$BASE_ROOT/.claude/skills/$SKILL_NAME"
  LINK_TARGETS="
$BASE_ROOT/.agent/skills/$SKILL_NAME
$BASE_ROOT/.gemini/skills/$SKILL_NAME
$BASE_ROOT/.codex/skills/$SKILL_NAME
$BASE_ROOT/.cursor/skills/$SKILL_NAME
"
fi

if [ "$ACTION" = "uninstall" ]; then
  echo "==> Uninstalling $SKILL_NAME ($MODE mode) from $BASE_ROOT"
  rm -rf "$PRIMARY_DIR"
  for target in $LINK_TARGETS; do
    [ -z "$target" ] && continue
    rm -rf "$target"
  done
  if [ "$MODE" = "project" ]; then
    rm -f "$BASE_ROOT/.cursor/rules/$SKILL_NAME.mdc"
  fi
  echo "==> Uninstalled $SKILL_NAME"
  exit 0
fi

TMP_DIR="$(mktemp -d)"
cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

echo "==> Installing $SKILL_NAME ($MODE mode) into $BASE_ROOT"

SCRIPT_DIR=""
if [ -n "${0:-}" ] && [ -f "$0" ]; then
  SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
fi

if [ -n "$SCRIPT_DIR" ] && [ -d "$SCRIPT_DIR/.claude/skills/$SKILL_NAME" ]; then
  SRC_SKILL_DIR="$SCRIPT_DIR/.claude/skills/$SKILL_NAME"
else
  if command -v git >/dev/null 2>&1; then
    git clone --depth 1 --branch "$BRANCH" "$REPO_URL" "$TMP_DIR/repo" >/dev/null 2>&1
    SRC_SKILL_DIR="$TMP_DIR/repo/.claude/skills/$SKILL_NAME"
  elif command -v curl >/dev/null 2>&1 && command -v tar >/dev/null 2>&1; then
    TAR_URL="${REPO_URL%.git}/archive/refs/heads/$BRANCH.tar.gz"
    curl -fsSL "$TAR_URL" | tar -xz -C "$TMP_DIR"
    SRC_SKILL_DIR="$(find "$TMP_DIR" -maxdepth 4 -type d -name "$SKILL_NAME" | head -n 1)"
  else
    echo "ERROR: git or curl+tar is required to install $SKILL_NAME." >&2
    exit 1
  fi
fi

if [ ! -d "$SRC_SKILL_DIR" ]; then
  echo "ERROR: Could not locate $SKILL_NAME in source." >&2
  exit 1
fi

mkdir -p "$(dirname "$PRIMARY_DIR")"
rm -rf "$PRIMARY_DIR"
cp -R "$SRC_SKILL_DIR" "$PRIMARY_DIR"
chmod +x "$PRIMARY_DIR"/scripts/*.py "$PRIMARY_DIR"/scripts/*.sh

for target in $LINK_TARGETS; do
  [ -z "$target" ] && continue
  mkdir -p "$(dirname "$target")"
  rm -rf "$target"
  if ln -s "$PRIMARY_DIR" "$target" 2>/dev/null; then
    :
  else
    cp -R "$PRIMARY_DIR" "$target"
  fi
done

if [ "$WITH_ADAPTERS" -eq 1 ] && [ "$MODE" = "project" ]; then
  mkdir -p "$BASE_ROOT/.cursor/rules"
  cat <<'EOF' > "$BASE_ROOT/.cursor/rules/sdlc-autopilot.mdc"
---
description: End-to-end SDLC Autopilot workflow. Trigger when the user gives a product/feature requirement to build end-to-end.
alwaysApply: false
---
Read and follow `.claude/skills/sdlc-autopilot/SKILL.md` strictly, loading only the reference file for the active phase in `.sdlc/state.json`.
EOF

  mkdir -p "$BASE_ROOT/.github"
  if [ ! -f "$BASE_ROOT/.github/copilot-instructions.md" ]; then
    cat <<'EOF' > "$BASE_ROOT/.github/copilot-instructions.md"
# Copilot Instructions

When asked to build a product or feature end-to-end with `sdlc-autopilot`, read and follow `.claude/skills/sdlc-autopilot/SKILL.md`.
EOF
  fi
  echo "    Adapters: .cursor/rules/sdlc-autopilot.mdc, .github/copilot-instructions.md"
fi

echo "==> Installed $SKILL_NAME successfully!"
echo "    Primary: $PRIMARY_DIR"
echo "    Linked for: Claude Code, Antigravity, Gemini CLI, Codex, Cursor"
echo ""
echo "Try prompting your agent:"
echo "  \"Use sdlc-autopilot: I want an expense tracker app.\""
