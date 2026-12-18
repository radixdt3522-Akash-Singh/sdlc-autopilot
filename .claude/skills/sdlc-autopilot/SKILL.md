---
name: sdlc-autopilot
description: Drives the entire software development lifecycle (SDLC) end-to-end from a plain-language requirement to a production-ready project, pausing for user approval only at defined gates. Use when the user gives a product or feature requirement and wants it built end to end.
---

# SDLC Autopilot

Orchestrates software delivery from plain-language intake (Phase 0) through release and maintenance (Phase 10). Keeps context lean via progressive disclosure: **read only the reference file for the current phase**.

## Non-Negotiable Rules

1. **Strict Phase Order:** Execute Phases `0` through `10` in order. Never skip a phase.
2. **Progressive Disclosure:** At the start of a phase, read *only* `references/<NN>-<phase>.md` for the active `current_phase` in `.sdlc/state.json`. Do not preload future phases.
3. **Verified Gates & Exit Criteria:** Never claim a phase is complete without running `scripts/check_gate.py --phase <N>` and observing exit code `0`.
4. **Pause Only at Gates:** Ask for user approval **only** at defined gates (Phase 1 PRD, Phase 2 Architecture, Phase 3 UI/UX) or when requirements are genuinely ambiguous. Otherwise work autonomously.
5. **No Invented Requirements:** If something is ambiguous in Phase 1, ask focused clarifying questions (max ~8 at a time). If the user is unavailable, record a labeled `[ASSUMPTION]` in `.sdlc/state.json` and `docs/sdlc/PRD.md`, and flag it at the gate.
6. **Persistent State:** Maintain `.sdlc/state.json` after every phase, approval, decision, open question, or change request so work can resume seamlessly in a new session.
7. **Artifact Discipline:** Save all SDLC documents under `docs/sdlc/` using consistent naming and traceable IDs (`REQ-001`, `US-001`, `ADR-001`, `TASK-001`, `TC-001`).
8. **Adapt to Existing Codebases:** In existing repositories, inspect and follow existing language, framework, linter, test, and folder conventions instead of imposing new ones.
9. **Stack-Agnostic Until Phase 2:** Apply the optional stack-specific guidance (web, mobile, backend, CLI) inside reference files only after the stack is chosen in Phase 2.
10. **Change Requests:** When requirements change mid-flight, re-open the earliest affected phase in `.sdlc/state.json`, update impacted artifacts (PRD, architecture, tasks, tests), and log the change in `.sdlc/state.json` (`change_log`) and `CHANGELOG.md`.
11. **Status Updates:** After completing each phase, report a concise 3-line status update: **Done**, **Next**, **Blockers**.

---

## Phase Map & Gates

| Phase | Name | Reference File | Key Artifacts (`docs/sdlc/` & repo) | Gate |
|---|---|---|---|---|
| 0 | Intake | *(inline below)* | `.sdlc/state.json`, `docs/sdlc/intake.md` | No |
| 1 | Requirements Gathering | `references/01-requirements.md` | `docs/sdlc/PRD.md`, `docs/sdlc/user-stories.md` | **YES** |
| 2 | Architecture & Tech Stack | `references/02-architecture.md` | `docs/sdlc/architecture.md`, `docs/sdlc/API-spec.md`, `docs/sdlc/ADRs/ADR-*.md` | **YES** |
| 3 | UI/UX Design | `references/03-ui-ux.md` | `docs/sdlc/ui-ux.md` (+ prototype/screens if applicable) | **YES** |
| 4 | Planning | `references/04-planning.md` | `docs/sdlc/plan.md` | No |
| 5 | Development | `references/05-development.md` | Feature branches, source code, migrations, `scripts/run_checks.sh` | No |
| 6 | Testing | `references/06-testing.md` | `docs/sdlc/test-plan.md`, automated tests, coverage ≥ 80% | No |
| 7 | Security & Quality Review | `references/07-security-review.md` | `docs/sdlc/security-review.md`, audit/secret-scan results | No |
| 8 | CI/CD & Deployment | `references/08-cicd-deployment.md` | CI workflow, `Dockerfile`/deploy config, `docs/sdlc/deployment.md` | No |
| 9 | Documentation | `references/09-documentation.md` | `README.md`, `CHANGELOG.md`, `docs/sdlc/user-guide.md`, API/arch docs | No |
| 10 | Release & Maintenance | `references/10-release-maintenance.md` | `docs/sdlc/release-checklist.md`, SemVer tag, `docs/sdlc/backlog-v2.md` | No |

*(Note: For pure backend/CLI projects with no user-facing UI, Phase 3 still runs as a lightweight CLI/UX flow & error/help-state spec so no phase is skipped.)*

---

## Execution Loop

### 1. Start or Resume
1. Check if `.sdlc/state.json` exists in the project root.
   - **If it exists:** Read `.sdlc/state.json`, announce the resumed `current_phase`, and jump to step 2.
   - **If it does not exist:** Execute **Phase 0 (Intake)**:
     1. Restate the user's requirement in 2–4 clear sentences.
     2. Scan the repository root to detect whether the project is `new` (empty/uninitialized) or `existing` (code, manifests, or git history present), noting any existing stack, conventions, linters, or test runners.
     3. Run:
        ```bash
        python3 .claude/skills/sdlc-autopilot/scripts/init_state.py \
          --requirement "<plain-language requirement>" \
          --project-type <new|existing>
        ```
        *(Adjust script path if the skill is installed globally at `~/.claude/skills/sdlc-autopilot/scripts/init_state.py`.)*
     4. Write `docs/sdlc/intake.md` with the restated requirement and repo scan summary.
     5. Run `check_gate.py --phase 0`, post the status update, and advance `current_phase` to `1`.

### 2. Per-Phase Execution (Phases 1–10)
For the active `current_phase` (`N`):
1. **Load Phase Guide:** Read `references/<NN>-<phase>.md` for phase `N` only.
2. **Verify Entry Criteria:** Confirm all prerequisite artifacts and approvals from phase `N - 1` exist.
3. **Execute Phase:** Follow the reference guide, instantiate relevant files from `templates/`, and run helper scripts (`scripts/run_checks.sh`, `scripts/coverage_report.py`) where required.
4. **Update State:** Record generated artifact paths, decisions, assumptions, and open questions in `.sdlc/state.json`.
5. **Verify Exit Criteria:** Run:
   ```bash
   python3 <skill-dir>/scripts/check_gate.py --phase <N>
   ```
   Fix any missing artifacts or failing checks before proceeding.
6. **Handle Gate (Phases 1, 2, 3 only):**
   - Present a concise summary of the phase artifacts, key decisions, and any `[ASSUMPTION]` items.
   - Ask the user for explicit approval to proceed.
   - **Stop and wait.** Once approved, set `approvals.phase_<N>` to `true` in `.sdlc/state.json` (and re-run `check_gate.py --phase <N> --require-approval` if needed).
7. **Status Update & Advance:** Output:
   - **Done:** What was completed and verified.
   - **Next:** Phase `N + 1` name and goal.
   - **Blockers:** `None` (or specific blocker).
   Update `current_phase` in `.sdlc/state.json` to `N + 1` (or `completed` after Phase 10).

---

## Script Reference

- `scripts/init_state.py` — Initializes `.sdlc/state.json` from `templates/state.json` and creates `docs/sdlc/`.
- `scripts/check_gate.py` — Validates required artifacts, `Must` requirement traceability, Conventional Commits (`--check-commits`), and gate approvals for `--phase <0..10>`.
- `scripts/change_request.py` — Re-opens an earlier phase in `.sdlc/state.json` and logs the change request.
- `scripts/run_checks.sh` — Auto-detects project stack (Node, Python, Go, Rust, etc.) and runs lint, typecheck, test, and build.
- `scripts/coverage_report.py` — Evaluates coverage output against the configured threshold (default `80%`).
- `scripts/security_scan.sh` — Scans for hardcoded secrets and runs ecosystem dependency audits.
