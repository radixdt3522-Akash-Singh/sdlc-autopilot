# sdlc-autopilot

A reusable, stack-agnostic Agent Skill that drives the entire Software Development Lifecycle (SDLC) end-to-end from a plain-language requirement to a production-ready project, pausing for user approval only at defined gates.

## Features

- **11 Enforced Phases (0–10):** Intake, Requirements, Architecture, UI/UX, Planning, Development, Testing, Security Review, CI/CD & Deployment, Documentation, and Release & Maintenance.
- **Gate-Controlled Autonomy:** Pauses for user approval at Phase 1 (PRD), Phase 2 (Architecture), and Phase 3 (UI/UX); executes all other phases autonomously.
- **Resumable State:** Persists progress, approvals, artifacts, decisions, assumptions, and change logs in `.sdlc/state.json`.
- **Script-Verified Gates:** Uses `scripts/check_gate.py` to verify artifact existence and exit criteria before advancing phases.
- **Stack-Agnostic:** Adapts to existing codebases or new projects across Web, Mobile, Backend, and CLI stacks.
- **Progressive Disclosure:** `SKILL.md` stays lean and loads only the reference guide for the current phase.

## Installation

### Project-Level Installation (Recommended for teams)
Copy the `sdlc-autopilot` folder into your project's `.claude/skills/` directory:

```bash
mkdir -p .claude/skills
cp -r path/to/sdlc-autopilot .claude/skills/sdlc-autopilot
chmod +x .claude/skills/sdlc-autopilot/scripts/*.py .claude/skills/sdlc-autopilot/scripts/*.sh
```

### Global Installation (Available in all projects)
Copy the `sdlc-autopilot` folder into `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -r path/to/sdlc-autopilot ~/.claude/skills/sdlc-autopilot
chmod +x ~/.claude/skills/sdlc-autopilot/scripts/*.py ~/.claude/skills/sdlc-autopilot/scripts/*.sh
```

## Example Prompts

- *"Use sdlc-autopilot: I want an expense tracker app where users can log daily expenses by category, see monthly budgets, and export CSV reports."*
- *"Build a CLI tool in Go that watches a directory and syncs changes to S3. Follow sdlc-autopilot end to end."*
- *"We have an existing Express + React repo. Use sdlc-autopilot to add team workspaces with role-based permissions."*
- *"Resume sdlc-autopilot from `.sdlc/state.json` and continue to the next phase."*

## Directory Structure

```text
sdlc-autopilot/
├── SKILL.md                 # Core orchestrator
├── README.md                # This file
├── references/              # Phase-by-phase execution guides (01–10)
├── templates/               # Markdown and JSON templates for all SDLC artifacts
└── scripts/                 # State init, gate verification, lint/test/build, coverage
```
