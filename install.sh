#!/usr/bin/env sh
# Single-command installer for sdlc-autopilot.
# Usage:
#   Project-level (run at root of any project):
#     curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh
#   Global (available across all projects):
#     curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --global

set -eu

REPO_URL="${SDLC_AUTOPILOT_REPO:-https://github.com/radixdt3522-Akash-Singh/sdlc-autopilot.git}"
BRANCH="${SDLC_AUTOPILOT_BRANCH:-main}"
SKILL_NAME="sdlc-autopilot"
MODE="project"

for arg in "$@"; do
  case "$arg" in
    --global|-g) MODE="global" ;;
    --project|-p) MODE="project" ;;
    --help|-h)
      echo "Usage: install.sh [--project | --global]"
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

TMP_DIR="$(mktemp -d)"
cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

echo "==> Installing $SKILL_NAME ($MODE mode) into $BASE_ROOT"

# Support both local checkout execution and remote curl|sh execution.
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

# Link for other IDEs and agents (Antigravity, Gemini CLI, Codex, Cursor).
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

echo "==> Installed $SKILL_NAME successfully!"
echo "    Primary: $PRIMARY_DIR"
echo "    Linked for: Claude Code, Antigravity, Gemini CLI, Codex, Cursor"
echo ""
echo "Try prompting your agent:"
echo "  \"Use sdlc-autopilot: I want an expense tracker app.\""
