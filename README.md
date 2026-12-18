# `sdlc-autopilot`

**Turn a plain-language idea into a tested, secure, documented, deployment-ready project—with verified phase gates and zero lost context.**

`sdlc-autopilot` is a reusable, stack-agnostic Agent Skill (`v1.2.0`) that guides AI coding agents through the **entire 11-phase Software Development Lifecycle (Phases 0–10)**—pausing for your approval only at defined decision gates while automating planning, coding, testing, security audits, CI/CD, documentation, and release readiness.

Works across **Claude Code, Antigravity, Cursor, Gemini CLI, Codex, Windsurf, Cline, and GitHub Copilot**.

---

## The Real Problems It Solves

| Common AI Coding Problem | How `sdlc-autopilot` Solves It |
|---|---|
| **Jumping straight into code** and building the wrong thing | Enforces **Phase 0 (Intake)** and **Phase 1 (Requirements)** with focused clarifying questions (max ~8) and a formal PRD before a single line of code is written. |
| **Inventing requirements silently** | Prohibits guessing: asks when ambiguous, or records explicit `[ASSUMPTION-XXX]` tags that you review at Gate 1. |
| **Context loss across sessions** | Persists progress, approvals, decisions, and open questions in `.sdlc/state.json` plus a human-readable `.sdlc/journal.md`, with `scripts/resume.py` for instant session handoff. |
| **Skipping tests, security, or docs** | Every phase has script-verified exit criteria (`scripts/check_gate.py`), ≥ 80% coverage checks (`coverage_report.py`), secret/dependency/license scans, and a `pre-push` git hook. |
| **Broken traceability** ("Did we actually build what we agreed on?") | Enforces `REQ-XXX` → `TASK-XXX` → `TC-XXX` traceability in `check_gate.py` and generates a live `docs/sdlc/DASHBOARD.md`. |
| **Trashing existing codebases** | **Brownfield Mode** (`references/brownfield.md`) audits existing conventions, logs tech debt, writes characterization tests first, and plans incremental refactors. |
| **Token bloat** from huge prompts | Uses **progressive disclosure**: `SKILL.md` is ~100 lines and instructs the agent to load *only* the reference file for the active phase. |

---

## Key Benefits

- **Predictable, Production-Grade Output:** Every project ships with a PRD, ADRs, API spec, test plan, security review, CI/CD pipeline, Dockerfile, observability plan, runbook, `README.md`, and `CHANGELOG.md`.
- **Control Without Micromanagement:** Choose your autonomy level (`full-auto`, `guided`, or `step-by-step`) in Phase 0.
- **Stack-Agnostic + Deep Stack Playbooks:** Works for web, mobile, backend APIs, monorepos, and CLIs—with dedicated playbooks for Next.js, Node/Express, Django/FastAPI, Spring Boot, Go, Rust, Flutter, SwiftUI, and React Native (Expo).
- **Guardrails, Not Just Prompts:** Deterministic Python & shell scripts verify gates, state integrity, test coverage, secrets, and copyleft licenses.

---

## Features

- **11 Enforced SDLC Phases (0–10)** with **3 Mandatory Approval Gates** (PRD, Architecture, UI/UX).
- **3 Autonomy Modes:** `full-auto` (gates only), `guided` (gates + milestone check-ins), `step-by-step` (every phase).
- **9 Stack Playbooks:** `nextjs`, `node-express`, `django-fastapi`, `springboot`, `go-api-cli`, `rust-axum`, `flutter`, `swiftui-ios`, `react-native-expo`.
- **Brownfield Mode:** Codebase audit, tech-debt report, characterization tests first, incremental refactor plan.
- **Sub-Agent Role Guides (`roles/`):** `product-manager`, `architect`, `designer`, `developer`, `qa`, `security`, `devops`.
- **Automated Verification Scripts (`scripts/`):**
  - `init_state.py` — Initializes `.sdlc/state.json`, `.sdlc/journal.md`, and `docs/sdlc/`.
  - `resume.py` — Prints a concise handoff briefing for a new session.
  - `check_gate.py` — Verifies phase artifacts, `Must` requirement traceability, `--verify-state` gate integrity, `--check-commits` (Conventional Commits), and `--traceability-report`.
  - `install_hooks.sh` — Installs a `.git/hooks/pre-push` hook that blocks pushes if state integrity fails.
  - `run_checks.sh` — Auto-detects Node/pnpm monorepo/Python/Go/Rust and runs lint, typecheck, test, and build.
  - `coverage_report.py` — Enforces coverage thresholds (default `80%`) across JS/TS, Python, and Go.
  - `security_scan.sh` & `license_check.sh` — Scans for tracked `.env`/hardcoded secrets, dependency vulnerabilities, and GPL/AGPL licenses.
  - `change_request.py` — Re-opens an earlier phase cleanly and logs mid-flight scope changes.
  - `dashboard.py` — Generates `docs/sdlc/DASHBOARD.md` with Mermaid progress and traceability matrix.
  - `sync_issues.py` — Syncs `TASK-*` items to GitHub Issues (`--apply`).
  - `doctor.py` — Diagnoses local tooling, `.sdlc/state.json`, and git hooks.
- **16 Ready-to-Use Templates (`templates/`):** PRD, User Stories, ADR, API Spec, Test Plan, Risk Register, Cost Estimate, DB Checklist, Observability, Runbook, k6 & Lighthouse perf configs, CI workflow, Dockerfile, `.env.example`, Dependabot, HTML Prototype, and Retrospective.
- **Compliance Packs (`references/compliance.md`):** GDPR, India DPDP Act basics, privacy policy/terms starters, cookie consent, and WCAG 2.1 AA accessibility statements.
- **Built-in Evals & Worked Example:** `evals/` suite (verified in CI) and a complete worked example in `examples/todo-app/`.

---

## One-Command Installation

Run at the **root of any project**:

### macOS / Linux
```bash
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh
```

### Windows PowerShell
```powershell
irm https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.ps1 | iex
```

### Installer Options
```bash
# Install globally (available in every project)
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --global

# Also generate rule adapters for Cursor (.mdc), Windsurf, Cline, and GitHub Copilot
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --with-adapters

# Update to the latest version and view CHANGELOG
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --update

# Uninstall from the current project
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --uninstall
```

---

## Quickstart: What to Tell Your Agent

Once installed, prompt your AI coding agent in plain language:

**Start a new project:**
```text
Use sdlc-autopilot: I want an expense tracker app where users can log daily expenses by category, set monthly budgets, and export CSV reports.
```

**Start with a specific autonomy mode (`full-auto`, `guided`, or `step-by-step`):**
```text
Use sdlc-autopilot in guided mode: Build a multi-tenant REST API for invoice management with JWT auth.
```

**Add a feature to an existing codebase (Brownfield Mode):**
```text
Use sdlc-autopilot: Add role-based team workspaces to this existing repository.
```

**Resume in a new chat session:**
```text
Resume sdlc-autopilot using scripts/resume.py and continue from .sdlc/state.json.
```

**Request a mid-flight change:**
```text
Change request: We also need recurring weekly expenses. Use sdlc-autopilot's change_request.py to update the affected phase, PRD, and tests.
```

---

## SDLC Phase Overview

| Phase | Name | Gate | Key Outputs (`docs/sdlc/` & repo) |
|---|---|---|---|
| **0** | Intake | No | `.sdlc/state.json`, `.sdlc/journal.md`, `docs/sdlc/intake.md` |
| **1** | Requirements Gathering | **YES** | `PRD.md` (`REQ-*`, MoSCoW), `user-stories.md` (`US-*`, Given/When/Then) |
| **2** | Architecture & Tech Stack | **YES** | `architecture.md`, `API-spec.md`, `ADRs/`, `db-checklist.md`, `cost-estimate.md` |
| **3** | UI/UX Design | **YES** | `ui-ux.md` (flows, wireframes, tokens, WCAG AA, states), `prototype/` |
| **4** | Planning | No | `plan.md` (`TASK-*` ↔ `REQ-*` traceability, DoD), `risk-register.md` |
| **5** | Development | No | Feature branches, Conventional Commits, validated code, migrations |
| **6** | Testing | No | `test-plan.md`, unit/integration/E2E tests, ≥ 80% coverage, k6/Lighthouse |
| **7** | Security & Quality Review | No | `security-review.md` (OWASP Top 10, `security_scan.sh`, `license_check.sh`) |
| **8** | CI/CD & Deployment | No | CI workflow, `Dockerfile`, `.env.example`, `deployment.md`, `observability.md`, `runbook.md` |
| **9** | Documentation | No | Root `README.md`, `CHANGELOG.md`, `user-guide.md`, synced API/arch docs |
| **10** | Release & Maintenance | No | `release-checklist.md`, SemVer tag, `backlog-v2.md`, `retro.md` |

---

## Supported IDEs & Agents

- **Claude Code** (`.claude/skills/sdlc-autopilot` + `.claude-plugin/plugin.json`)
- **Antigravity** (`.agent/skills/sdlc-autopilot` / `~/.gemini/config/skills/`)
- **Gemini CLI** (`.gemini/skills/sdlc-autopilot`)
- **Codex** (`.codex/skills/sdlc-autopilot`)
- **Cursor** (`.cursor/skills/` + optional `.cursor/rules/sdlc-autopilot.mdc`)
- **Windsurf, Cline & GitHub Copilot** (via `--with-adapters`)

---

## Repository Structure

```text
.
├── VERSION                          # Semantic version (1.2.0)
├── CHANGELOG.md                     # Release history
├── LICENSE                          # MIT License
├── install.sh / install.ps1         # Cross-platform single-command installers
├── .claude-plugin/plugin.json       # Plugin marketplace manifest
├── .github/workflows/ci.yml         # Automated CI validation & evals
├── evals/                           # Deterministic + Promptfoo skill evals
├── examples/todo-app/               # Complete worked SDLC artifact example
└── .claude/skills/sdlc-autopilot/
    ├── SKILL.md                     # Lean orchestrator (~100 lines)
    ├── references/                  # Phase guides (01–10), brownfield, compliance, stacks/
    ├── roles/                       # Sub-agent role definitions
    ├── templates/                   # 16 SDLC, infra, perf, and ops templates
    └── scripts/                     # 11 verification, security, resume & sync scripts
```

---

## Contributing & License

- Run `python3 evals/run_evals.py` before opening a PR to verify all phase gates and scripts pass.
- Released under the [MIT License](LICENSE).
