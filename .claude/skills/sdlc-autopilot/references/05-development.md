# Phase 5: Development

**Gate:** No — Execute autonomously, task by task, and advance once exit criteria pass.

## Entry Criteria
- `docs/sdlc/plan.md` present and `current_phase == 5`.

## Execution Steps

### 1. Project Bootstrap (New Projects) or Convention Sync (Existing)
- **New Project:** Initialize repository (`git init`), package manifest, linter, formatter, type checker, `.env.example`, `.gitignore`, and folder structure per `docs/sdlc/architecture.md`.
- **Existing Project:** Follow existing style guides, lint rules, and folder conventions.

### 2. Iterate Task by Task
For each `TASK-*` in `docs/sdlc/plan.md` (respecting dependencies):
1. **Branching:** Create/use a feature branch (e.g., `feat/task-001-auth` or `fix/...`). Merge back cleanly when the task meets DoD.
2. **Small Commits:** Commit incrementally using **Conventional Commits** (`feat:`, `fix:`, `refactor:`, `test:`, `chore:`, `docs:`).
3. **Engineering Standards:**
   - **Input Validation:** Validate all external inputs (request bodies, query params, CLI flags, env vars) at boundaries.
   - **Error Handling & Logging:** Use structured error handling and contextual logging (never swallow errors silently or leak stack traces to end users).
   - **Configuration & Secrets:** Read config from environment variables; document keys in `.env.example`; **never** hardcode secrets or commit `.env`.
   - **Database Migrations:** Use versioned migration scripts for all schema changes; never edit production schemas manually.
4. **Verify Task DoD:** Run `bash <skill-dir>/scripts/run_checks.sh` after each task to confirm lint, formatting, type checking, and unit tests pass.

### Optional Stack-Specific Guidance
- **Web:** Enforce accessible semantic HTML, responsive layout tokens, and client/server validation parity.
- **Mobile:** Handle offline/network-loss states, secure credential storage (Keychain/Keystore), and keyboard avoidance.
- **Backend:** Enforce parameterized queries/ORM, pagination defaults, idempotency keys where needed, and `/health` endpoint.
- **CLI:** Return standard exit codes (`0` success, non-zero on error), support `--help` and `--version`, and write errors to `stderr`.

## Exit Criteria
1. All `Must` tasks in `docs/sdlc/plan.md` are implemented and marked complete.
2. `bash <skill-dir>/scripts/run_checks.sh` passes (lint, typecheck, build/tests).
3. Run `python3 <skill-dir>/scripts/check_gate.py --phase 5 --check-commits`.
4. Post a short status update (`Done`, `Next`, `Blockers`) and advance `current_phase` to `6`.
