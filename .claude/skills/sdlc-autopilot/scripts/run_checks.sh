#!/usr/bin/env sh
# Stack-agnostic runner for lint, typecheck, test, and build.
set -eu

ROOT="${1:-.}"
cd "$ROOT"

echo "==> Running project quality checks in $(pwd)"
RAN_ANY=0

if [ -f "package.json" ]; then
  RAN_ANY=1
  if command -v pnpm >/dev/null 2>&1 && [ -f "pnpm-workspace.yaml" ]; then
    for script in lint typecheck test build; do
      if node -e "const p=require('./package.json'); process.exit(p.scripts && p.scripts['$script'] ? 0 : 1)" 2>/dev/null; then
        echo "--> pnpm -r --if-present run $script"
        pnpm -r --if-present run "$script"
      fi
    done
  elif command -v npm >/dev/null 2>&1; then
    for script in lint typecheck test build; do
      if node -e "const p=require('./package.json'); process.exit(p.scripts && p.scripts['$script'] ? 0 : 1)" 2>/dev/null; then
        echo "--> npm run $script"
        npm run "$script"
      fi
    done
  else
    echo "WARN: package.json found but npm/pnpm is not installed" >&2
    exit 1
  fi
fi

if [ -f "pyproject.toml" ] || [ -f "requirements.txt" ]; then
  RAN_ANY=1
  if command -v ruff >/dev/null 2>&1; then
    echo "--> ruff check ."
    ruff check .
  fi
  if command -v mypy >/dev/null 2>&1 && [ -f "pyproject.toml" ]; then
    echo "--> mypy ."
    mypy .
  fi
  if command -v pytest >/dev/null 2>&1; then
    echo "--> pytest"
    pytest
  fi
fi

if [ -f "go.mod" ]; then
  RAN_ANY=1
  echo "--> go vet ./..."
  go vet ./...
  echo "--> go test ./..."
  go test ./...
  echo "--> go build ./..."
  go build ./...
fi

if [ -f "Cargo.toml" ]; then
  RAN_ANY=1
  echo "--> cargo clippy --all-targets"
  cargo clippy --all-targets -- -D warnings
  echo "--> cargo test"
  cargo test
  echo "--> cargo build"
  cargo build
fi

if [ "$RAN_ANY" -eq 0 ]; then
  echo "No recognized project manifest (package.json, pyproject.toml, go.mod, Cargo.toml) found; skipping."
fi

echo "==> Quality checks passed"
