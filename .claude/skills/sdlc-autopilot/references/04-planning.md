# Phase 4: Planning

**Gate:** No — Execute autonomously and advance once exit criteria pass.

## Entry Criteria
- `approvals.phase_3 == true` in `.sdlc/state.json`.
- `docs/sdlc/ui-ux.md` present.

## Execution Steps

### 1. Break Work into Epics, Tasks & Milestones (`docs/sdlc/plan.md`)
- Group work into logical **Milestones** (e.g., `M1: Foundation & Setup`, `M2: Core Features`, `M3: UI & Integration`, `M4: Hardening & Release`).
- Break each milestone into small, independently testable **Tasks** (`TASK-001`, `TASK-002`, ...) with:
  - Clear description and target files.
  - Size/effort estimate (`XS`, `S`, `M`, `L` — split anything `XL` into smaller tasks).
  - Dependencies (`blocked_by`).

### 2. Requirement Traceability Matrix
- Map **every** `TASK-*` to at least one `REQ-*` or `NFR-*` ID.
- Verify **every** `Must` requirement in `docs/sdlc/PRD.md` is covered by at least one task (enforced automatically by `check_gate.py --phase 4`). Flag and add tasks for any uncovered `REQ-*`.
- Optionally document key technical/schedule risks in `docs/sdlc/risk-register.md` using `templates/risk-register.md`.

### 3. Define Definition of Done (DoD)
Include an explicit DoD in `docs/sdlc/plan.md` requiring for every task:
- Code implemented on a feature branch with small Conventional Commits.
- Linter, formatter, and type checker pass with zero errors.
- Unit/integration tests written and passing for new/changed logic.
- No hardcoded secrets; inputs validated; errors handled and logged.

## Exit Criteria
1. `docs/sdlc/plan.md` exists with Milestones, `TASK-` IDs, Requirement Traceability Matrix, and Definition of Done.
2. Run `python3 <skill-dir>/scripts/check_gate.py --phase 4`.
3. Post a short status update (`Done`, `Next`, `Blockers`) and advance `current_phase` to `5`.
