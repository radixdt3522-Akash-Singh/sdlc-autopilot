# Phase 10: Release & Maintenance

**Gate:** No — Final verification and handover.

## Entry Criteria
- `current_phase == 10` and Phase 9 documentation is complete.

## Execution Steps

### 1. Complete Release Checklist (`docs/sdlc/release-checklist.md`)
Using `templates/release-checklist.md`:
- Verify every pre-release item (`Must` requirements, `run_checks.sh`, coverage ≥ 80%, security review, CI config, docs).
- Choose the **SemVer** release version (e.g., `v1.0.0` for initial production release, or `v0.1.0` if scoped as MVP) and update `CHANGELOG.md` and package manifest version.

### 2. Handover Notes, Known Issues & v2 Backlog (`docs/sdlc/backlog-v2.md`)
Document:
- **Handover Notes:** How to operate, monitor, and roll back the system.
- **Known Issues:** Any non-blocking limitations or edge cases.
- **v2 Backlog:** Deferred `Should` / `Could` items from `docs/sdlc/PRD.md` plus future improvements.
- **Post-Release Retrospective (`docs/sdlc/retro.md`):** Use `templates/retro.md` to capture what went well, what to improve, and lessons for future runs.

### 3. Final Verification
- Run `bash <skill-dir>/scripts/run_checks.sh` one final time.
- Run `python3 <skill-dir>/scripts/check_gate.py --phase 10`.
- Mark `current_phase` as `"completed"` (and append `10` to `completed_phases`) in `.sdlc/state.json`.

## Exit Criteria
1. `docs/sdlc/release-checklist.md` and `docs/sdlc/backlog-v2.md` exist.
2. Final `run_checks.sh` and `check_gate.py --phase 10` pass.
3. Deliver final summary to the user with version, key artifacts, and next steps.
