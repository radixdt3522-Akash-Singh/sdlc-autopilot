#!/usr/bin/env sh
# Phase 7 helper: secret pattern scan + ecosystem dependency audit.
set -eu

ROOT="${1:-.}"
cd "$ROOT"

echo "==> Running security scan in $(pwd)"
FAILED=0

# 1. Check if .env is tracked in git.
if [ -d ".git" ] && command -v git >/dev/null 2>&1; then
  if git ls-files --error-unmatch .env >/dev/null 2>&1; then
    echo "FAIL: .env is tracked by git! Remove it from version control." >&2
    FAILED=1
  fi
fi

# 2. Scan source files for common hardcoded secret patterns (excluding .git, node_modules, .venv, docs/sdlc).
SECRET_REGEX='(AKIA[0-9A-Z]{16}|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----|ghp_[A-Za-z0-9]{36}|sk-[A-Za-z0-9]{20,})'
if command -v grep >/dev/null 2>&1; then
  MATCHES="$(grep -rnE "$SECRET_REGEX" . \
    --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=.venv \
    --exclude-dir=venv --exclude-dir=dist --exclude-dir=build \
    --exclude='security_scan.sh' 2>/dev/null || true)"
  if [ -n "$MATCHES" ]; then
    echo "FAIL: Potential hardcoded secret(s) detected:" >&2
    echo "$MATCHES" >&2
    FAILED=1
  else
    echo "--> Secret pattern scan: clean"
  fi
fi

# 3. Ecosystem dependency audit (best-effort based on installed tools).
if [ -f "package.json" ] && command -v npm >/dev/null 2>&1; then
  echo "--> Running npm audit --audit-level=high"
  npm audit --audit-level=high || FAILED=1
fi

if { [ -f "pyproject.toml" ] || [ -f "requirements.txt" ]; } && command -v pip-audit >/dev/null 2>&1; then
  echo "--> Running pip-audit"
  pip-audit || FAILED=1
fi

if [ -f "go.mod" ] && command -v govulncheck >/dev/null 2>&1; then
  echo "--> Running govulncheck ./..."
  govulncheck ./... || FAILED=1
fi

if [ -f "Cargo.toml" ] && command -v cargo >/dev/null 2>&1 && cargo audit --version >/dev/null 2>&1; then
  echo "--> Running cargo audit"
  cargo audit || FAILED=1
fi

if [ "$FAILED" -ne 0 ]; then
  echo "==> Security scan FAILED" >&2
  exit 1
fi

echo "==> Security scan PASSED"
