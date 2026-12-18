# sdlc-autopilot

A reusable, stack-agnostic Agent Skill that drives the entire Software Development Lifecycle (SDLC) end-to-end from a plain-language requirement to a production-ready project, pausing for user approval only at defined gates.

Works with **any IDE or AI coding agent** (Claude Code, Antigravity, Cursor, Gemini CLI, Codex, GitHub Copilot, Windsurf, etc.).

## One-Command Install

### macOS / Linux (Run at the root of any project)

```bash
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh
```

### Windows PowerShell (Run at the root of any project)

```powershell
irm https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.ps1 | iex
```

### Installer Options

```bash
# Install globally (available in all projects)
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --global

# Include Cursor .mdc & GitHub Copilot instruction adapters
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --with-adapters

# Update an existing installation
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --update

# Uninstall from a project
curl -fsSL https://raw.githubusercontent.com/radixdt3522-Akash-Singh/sdlc-autopilot/main/install.sh | sh -s -- --uninstall
```

The installer places the skill in `.claude/skills/sdlc-autopilot` (or `~/.claude/skills/sdlc-autopilot` globally) and links it for `.agent/skills/`, `.gemini/skills/`, `.codex/skills/`, and `.cursor/skills/` so your IDE/agent picks it up automatically.

## What It Enforces (Phases 0–10)

| Phase | Name | Gate | Key Outputs |
|---|---|---|---|
| 0 | Intake | No | `.sdlc/state.json`, `docs/sdlc/intake.md` |
| 1 | Requirements Gathering | **YES** | `docs/sdlc/PRD.md`, `docs/sdlc/user-stories.md` |
| 2 | Architecture & Tech Stack | **YES** | `docs/sdlc/architecture.md`, `docs/sdlc/API-spec.md`, `docs/sdlc/ADRs/` |
| 3 | UI/UX Design | **YES** | `docs/sdlc/ui-ux.md`, `docs/sdlc/prototype/` |
| 4 | Planning | No | `docs/sdlc/plan.md` (traceability + DoD), `docs/sdlc/risk-register.md` |
| 5 | Development | No | Feature branches, Conventional Commits, code, migrations |
| 6 | Testing | No | `docs/sdlc/test-plan.md`, unit/integration/E2E, ≥ 80% coverage |
| 7 | Security & Quality Review | No | `docs/sdlc/security-review.md` (OWASP Top 10, `security_scan.sh`) |
| 8 | CI/CD & Deployment | No | CI workflow, `Dockerfile`, `.env.example`, `docs/sdlc/deployment.md`, `runbook.md` |
| 9 | Documentation | No | `README.md`, `CHANGELOG.md`, `docs/sdlc/user-guide.md` |
| 10 | Release & Maintenance | No | `docs/sdlc/release-checklist.md`, SemVer tag, `docs/sdlc/backlog-v2.md` |

## Example Prompts

- *"Use sdlc-autopilot: I want an expense tracker app where users can log daily expenses by category, see monthly budgets, and export CSV reports."*
- *"Build a CLI tool in Go that watches a directory and syncs changes to S3. Follow sdlc-autopilot end to end."*
- *"We have an existing Express + React repo. Use sdlc-autopilot to add team workspaces with role-based permissions."*
- *"Resume sdlc-autopilot from `.sdlc/state.json` and continue to the next phase."*

## Repository Structure

```text
.
├── install.sh                       # Single-command cross-agent installer (macOS/Linux)
├── install.ps1                      # Single-command installer (Windows PowerShell)
├── README.md                        # Repository overview & usage
├── LICENSE                          # MIT License
├── .github/workflows/ci.yml         # Automated self-test CI
└── .claude/skills/sdlc-autopilot/
    ├── SKILL.md                     # Lean orchestrator (<100 lines)
    ├── README.md                    # Skill documentation
    ├── references/                  # Phase guides (01–10)
    ├── templates/                   # PRD, stories, ADR, CI, Dockerfile, runbook, prototype, etc.
    └── scripts/                     # init_state, check_gate, change_request, run_checks, coverage_report, security_scan
```
