<div align="center">

# 🚀 `sdlc-autopilot`

**Turn a plain-language idea into a tested, secure, documented, deployment-ready project—with verified phase gates and zero lost context.**

[![CI](https://github.com/radixdt3522-Akash-Singh/sdlc-autopilot/actions/workflows/ci.yml/badge.svg)](https://github.com/radixdt3522-Akash-Singh/sdlc-autopilot/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/release-v1.2.0-2563eb?style=flat-square&logo=github)](https://github.com/radixdt3522-Akash-Singh/sdlc-autopilot/releases/tag/v1.2.0)
[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE)
[![Phases](https://img.shields.io/badge/SDLC_Phases-0--10-7c3aed?style=flat-square)](#sdlc-phase-overview)
[![Stack Agnostic](https://img.shields.io/badge/stack-agnostic-0ea5e9?style=flat-square)](#supported-tech-stacks)

[Quick Install](#-one-command-installation) •
[How It Works](#-how-the-autopilot-works) •
[Problems Solved](#-real-problems-it-solves) •
[What to Tell Your Agent](#-quickstart-what-to-tell-your-agent) •
[Worked Example](examples/todo-app/docs/sdlc/DASHBOARD.md)

</div>

---

## 🤖 Works With Any IDE & Coding Agent

<div align="center">

![Claude Code](https://img.shields.io/badge/Claude_Code-191919?style=for-the-badge&logo=anthropic&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Gemini_CLI_/_Antigravity-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)
![Cursor](https://img.shields.io/badge/Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white)
![GitHub Copilot](https://img.shields.io/badge/GitHub_Copilot-181717?style=for-the-badge&logo=githubcopilot&logoColor=white)
![OpenAI Codex](https://img.shields.io/badge/Codex-412991?style=for-the-badge&logo=openai&logoColor=white)
![Windsurf](https://img.shields.io/badge/Windsurf-09B6A2?style=for-the-badge&logo=codeium&logoColor=white)
![Cline](https://img.shields.io/badge/Cline-3B82F6?style=for-the-badge&logo=visualstudiocode&logoColor=white)

</div>

---

## 🧭 How the Autopilot Works

`sdlc-autopilot` enforces an **11-phase lifecycle (0–10)** where the agent only pauses for your approval at **3 defined gates** (or more often if you choose `guided` / `step-by-step` mode). Every transition is verified by scripts—not just promised by the LLM.

```mermaid
flowchart LR
  P0["0 Intake"] --> P1{"1 Requirements<br/>[GATE 1]"}
  P1 -->|Approved| P2{"2 Architecture<br/>[GATE 2]"}
  P2 -->|Approved| P3{"3 UI/UX<br/>[GATE 3]"}
  P3 -->|Approved| P4["4 Planning<br/>(Traceability)"]
  P4 --> P5["5 Development<br/>(Branches + Commits)"]
  P5 --> P6["6 Testing<br/>(>= 80% Cov)"]
  P6 --> P7["7 Security<br/>(OWASP + Licenses)"]
  P7 --> P8["8 CI/CD<br/>(Docker + Ops)"]
  P8 --> P9["9 Docs<br/>(README + Guide)"]
  P9 --> P10["10 Release<br/>(SemVer + Retro)"]
```

---

## 💡 Real Problems It Solves

| Common AI Coding Problem | How `sdlc-autopilot` Solves It |
|---|---|
| **Jumping straight into code** and building the wrong thing | Enforces **Phase 0 (Intake)** and **Phase 1 (Requirements)** with focused clarifying questions (max ~8) and a formal PRD before writing any code. |
| **Inventing requirements silently** | Prohibits guessing: asks when ambiguous, or records explicit `[ASSUMPTION-XXX]` tags that you review at Gate 1. |
| **Context loss across sessions** | Persists progress, approvals, decisions, and open questions in `.sdlc/state.json` + `.sdlc/journal.md`, with `scripts/resume.py` for instant handoff. |
| **Skipping tests, security, or docs** | Every phase has script-verified exit criteria (`check_gate.py`), ≥ 80% coverage checks, secret/dependency/license scans, and a git `pre-push` hook. |
| **Broken traceability** | Enforces `REQ-XXX` → `TASK-XXX` → `TC-XXX` traceability automatically and generates a live `docs/sdlc/DASHBOARD.md`. |
| **Trashing existing codebases** | **Brownfield Mode** (`references/brownfield.md`) audits conventions, logs tech debt, writes characterization tests first, and refactors incrementally. |
| **Token bloat** from huge prompts | Uses **progressive disclosure**: `SKILL.md` is ~100 lines and loads *only* the reference file for the active phase. |

---

## ✨ Key Benefits

- **Predictable, Production-Grade Output:** Every project ships with a PRD, ADRs, API spec, test plan, security review, CI/CD pipeline, Dockerfile, observability plan, runbook, `README.md`, and `CHANGELOG.md`.
- **Control Without Micromanagement:** Pick `full-auto` (gates only), `guided` (gates + milestones), or `step-by-step` (every phase) in Phase 0.
- **Guardrails, Not Just Prompts:** Deterministic Python & shell scripts verify gates, state integrity, test coverage, secrets, and copyleft licenses.
- **Zero-Friction Resume:** Close your laptop anytime—run `resume.py` in a fresh session and pick up at the exact task you left off.

---

## 🛠 Supported Tech Stacks

9 dedicated playbooks in `references/stacks/` (plus generic Web, Backend, Mobile, CLI, and Monorepo support):

<div align="center">

![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)
![Node.js](https://img.shields.io/badge/Node_/_Express-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
![FastAPI](https://img.shields.io/badge/Django_/_FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![Rust](https://img.shields.io/badge/Rust_/_Axum-000000?style=for-the-badge&logo=rust&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![SwiftUI](https://img.shields.io/badge/SwiftUI_iOS-F05138?style=for-the-badge&logo=swift&logoColor=white)
![React Native](https://img.shields.io/badge/Expo_/_RN-000020?style=for-the-badge&logo=expo&logoColor=white)

</div>

---

## ⚡ One-Command Installation

Run this at the **root of any project**:

### macOS / Linux
```bash
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh
```

### Windows PowerShell
```powershell
irm https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.ps1 | iex
```

<details>
<summary><b>More Installer Options (Global, IDE Rule Adapters, Update, Uninstall)</b></summary>

```bash
# Install globally once (available in every project)
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --global

# Include rule adapters for Cursor (.mdc), Windsurf, Cline, and GitHub Copilot
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --with-adapters

# Update to the latest version and print CHANGELOG
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --update

# Uninstall from the current project
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --uninstall
```

</details>

---

## 💬 Quickstart: What to Tell Your Agent

Once installed, prompt your AI coding agent in plain language:

```text
Use sdlc-autopilot: I want an expense tracker app where users can log daily expenses by category, set monthly budgets, and export CSV reports.
```

<details>
<summary><b>More Prompt Examples (Guided Mode, Brownfield, Resume, Change Request)</b></summary>

- **Choose an autonomy mode (`full-auto`, `guided`, `step-by-step`):**
  ```text
  Use sdlc-autopilot in guided mode: Build a multi-tenant REST API for invoice management with JWT auth.
  ```
- **Add a feature to an existing repo (Brownfield Mode):**
  ```text
  Use sdlc-autopilot: Add role-based team workspaces to this existing repository.
  ```
- **Resume in a new chat session:**
  ```text
  Resume sdlc-autopilot using scripts/resume.py and continue from .sdlc/state.json.
  ```
- **Request a mid-flight change:**
  ```text
  Change request: We also need recurring weekly expenses. Use sdlc-autopilot's change_request.py to update the affected phase, PRD, and tests.
  ```

</details>

---

## 📋 SDLC Phase Overview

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

## 🧰 Scripts, Templates & Repository Details

<details>
<summary><b>12 Automated Scripts (<code>.claude/skills/sdlc-autopilot/scripts/</code>)</b></summary>

| Script | Purpose |
|---|---|
| `init_state.py` | Initializes `.sdlc/state.json` (with `--autonomy`), `.sdlc/journal.md`, and `docs/sdlc/`. |
| `resume.py` | Prints a concise session handoff briefing from `state.json` and `journal.md`. |
| `check_gate.py` | Verifies artifacts, `Must` traceability, `--verify-state`, `--check-commits`, and `--traceability-report`. |
| `install_hooks.sh` | Installs `.git/hooks/pre-push` to enforce SDLC gate integrity automatically. |
| `run_checks.sh` | Auto-detects Node/pnpm monorepo/Python/Go/Rust and runs lint, typecheck, test, and build. |
| `coverage_report.py` | Enforces coverage thresholds (default `80%`) across JS/TS, Python, and Go. |
| `security_scan.sh` | Scans for tracked `.env`/hardcoded secrets and runs ecosystem dependency audits. |
| `license_check.sh` | Flags GPL/AGPL dependencies in commercial projects. |
| `change_request.py` | Re-opens an earlier phase cleanly and logs mid-flight scope changes. |
| `dashboard.py` | Generates `docs/sdlc/DASHBOARD.md` with Mermaid progress and traceability matrix. |
| `sync_issues.py` | Syncs `TASK-*` items from `plan.md` to GitHub Issues (`--apply`). |
| `doctor.py` | Diagnoses local tooling, `.sdlc/state.json`, and git `pre-push` hook health. |

</details>

<details>
<summary><b>16 Ready-to-Use Templates & 7 Sub-Agent Roles</b></summary>

- **Templates (`templates/`):** `PRD.md`, `user-stories.md`, `ADR.md`, `API-spec.md`, `test-plan.md`, `risk-register.md`, `cost-estimate.md`, `db-checklist.md`, `observability.md`, `runbook.md`, `perf-k6.js`, `lighthouserc.json`, `ci.yml`, `Dockerfile`, `.dockerignore`, `.env.example`, `dependabot.yml`, `prototype.html`, `retro.md`, `README.md`, `CHANGELOG.md`, `release-checklist.md`, `journal.md`, `state.json`.
- **Sub-Agent Roles (`roles/`):** `product-manager.md`, `architect.md`, `designer.md`, `developer.md`, `qa.md`, `security.md`, `devops.md`.
- **Compliance Packs (`references/compliance.md`):** GDPR, India DPDP Act basics, privacy/terms starters, cookie consent, WCAG 2.1 AA accessibility statement.

</details>

<details>
<summary><b>Repository Structure</b></summary>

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
    ├── templates/                   # SDLC, infra, perf, and ops templates
    └── scripts/                     # Verification, security, resume & sync scripts
```

</details>

---

## 🤝 Contributing & License

- Run `python3 evals/run_evals.py` before opening a PR to verify all phase gates, traceability, and scripts pass.
- Released under the [MIT License](LICENSE).
