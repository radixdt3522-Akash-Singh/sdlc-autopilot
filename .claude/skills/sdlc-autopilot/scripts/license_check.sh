#!/usr/bin/env sh
# Flag copyleft (GPL / AGPL) dependencies in commercial projects.
set -eu

ROOT="${1:-.}"
cd "$ROOT"

echo "==> Running dependency license check in $(pwd)"
FOUND=0
PATTERN='(AGPL|GPL-?[0-9]|GPLv[0-9])'

if [ -f "package-lock.json" ] && command -v grep >/dev/null 2>&1; then
  MATCHES="$(grep -inE "\"license\"[[:space:]]*:[[:space:]]*\"[^\"]*$PATTERN" package-lock.json || true)"
  if [ -n "$MATCHES" ]; then
    echo "WARN/FAIL: Potential GPL/AGPL dependency in package-lock.json:" >&2
    echo "$MATCHES" >&2
    FOUND=1
  fi
fi

if { [ -f "pyproject.toml" ] || [ -f "requirements.txt" ]; } && command -v pip-licenses >/dev/null 2>&1; then
  MATCHES="$(pip-licenses 2>/dev/null | grep -iE "$PATTERN" || true)"
  if [ -n "$MATCHES" ]; then
    echo "WARN/FAIL: Potential GPL/AGPL Python dependency:" >&2
    echo "$MATCHES" >&2
    FOUND=1
  fi
fi

if [ -f "go.mod" ] && command -v go-licenses >/dev/null 2>&1; then
  MATCHES="$(go-licenses report ./... 2>/dev/null | grep -iE "$PATTERN" || true)"
  if [ -n "$MATCHES" ]; then
    echo "WARN/FAIL: Potential GPL/AGPL Go dependency:" >&2
    echo "$MATCHES" >&2
    FOUND=1
  fi
fi

if [ "$FOUND" -ne 0 ]; then
  echo "==> License check FAILED (review copyleft dependencies)" >&2
  exit 1
fi

echo "==> License check PASSED (no GPL/AGPL flags detected)"
