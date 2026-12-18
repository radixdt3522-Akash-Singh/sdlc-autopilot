# Phase 9: Documentation

**Gate:** No — Execute autonomously and advance once exit criteria pass.

## Entry Criteria
- `current_phase == 9` and Phase 8 CI/CD & deployment artifacts are complete.

## Execution Steps

### 1. Project README (`README.md`)
Using `templates/README.md`, write or update the root `README.md` with:
- Clear project summary, features, and tech stack.
- Prerequisites and step-by-step local setup (`install`, `.env`, `migrate`, `run`).
- How to run lint, tests, coverage, and build.
- Links to architecture, API docs, user guide, deployment guide, and changelog.

### 2. API & Architecture Docs
- Verify `docs/sdlc/API-spec.md` and `docs/sdlc/architecture.md` match the final implemented code (no stale endpoints, flags, or schemas).

### 3. User Guide (`docs/sdlc/user-guide.md`)
Write a clear end-user guide covering:
- Getting started / onboarding.
- Core workflows with examples (screenshots/CLI snippets/sample requests).
- Troubleshooting & FAQ.

### 4. Changelog (`CHANGELOG.md`)
Using `templates/CHANGELOG.md`, create or update `CHANGELOG.md` following **Keep a Changelog** and **SemVer**, including any mid-flight change requests.

## Exit Criteria
1. `README.md`, `CHANGELOG.md`, and `docs/sdlc/user-guide.md` exist and accurately reflect the implemented project.
2. Run `python3 <skill-dir>/scripts/check_gate.py --phase 9`.
3. Post a short status update (`Done`, `Next`, `Blockers`) and advance `current_phase` to `10`.
