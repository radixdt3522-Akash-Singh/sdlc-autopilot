# Brownfield Mode (Existing Codebase Track)

Use this guide whenever `.sdlc/state.json` has `"project_type": "existing"`.

## 1. Codebase Audit (Phase 0 & Phase 2)
- Inventory languages, frameworks, package managers, existing linters, CI configs, and test runners.
- Document existing conventions (naming, folder layout, error format) in `docs/sdlc/intake.md` and **follow them** instead of introducing competing patterns.

## 2. Tech Debt & Risk Report (`docs/sdlc/tech-debt.md`)
- Note tightly coupled modules, missing tests, outdated dependencies, or hardcoded config that affect the new requirement.
- Flag high-risk refactors in `docs/sdlc/risk-register.md`.

## 3. Characterization Tests First (Before Editing Existing Behavior)
- Before modifying legacy code without test coverage, write **characterization tests** that lock in current observed behavior.
- Run `scripts/run_checks.sh` to establish a green baseline before feature work begins.

## 4. Incremental Refactor Plan
- Prefer small, reversible PRs/commits (`refactor:` separate from `feat:`).
- Keep public APIs/schemas backward-compatible during transitions; use feature flags or additive migrations where needed.
