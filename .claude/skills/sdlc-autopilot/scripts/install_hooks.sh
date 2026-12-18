#!/usr/bin/env sh
# Install a git pre-push hook that enforces SDLC state integrity and active phase gate checks.
set -eu

ROOT="${1:-.}"
cd "$ROOT"

if [ ! -d ".git" ]; then
  echo "ERROR: Not a git repository (.git not found in $(pwd))." >&2
  exit 1
fi

HOOK_PATH=".git/hooks/pre-push"
SKILL_SCRIPTS=".claude/skills/sdlc-autopilot/scripts"

cat <<EOF > "$HOOK_PATH"
#!/usr/bin/env sh
set -eu
if [ -f ".sdlc/state.json" ] && [ -f "$SKILL_SCRIPTS/check_gate.py" ]; then
  python3 "$SKILL_SCRIPTS/check_gate.py" --verify-state
fi
EOF

chmod +x "$HOOK_PATH"
echo "Installed SDLC gate enforcement hook at $HOOK_PATH"
