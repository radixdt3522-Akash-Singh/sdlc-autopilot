# Changelog

## [1.2.0] - 2026-12-18
### Added
- Additional stack playbooks: `go-api-cli.md`, `rust-axum.md`, and `react-native-expo.md`.
- `scripts/doctor.py` to diagnose project tooling, `.sdlc/state.json`, and git `pre-push` hook health.
- Monorepo guidance in `02-architecture.md` and `pnpm -r` workspace support in `run_checks.sh`.
- Plugin marketplace manifest (`.claude-plugin/plugin.json`).
- Live LLM behavioral eval config (`evals/promptfoo.yaml` and `evals/README.md`).

## [1.1.0] - 2026-12-18
### Added
- Autonomy modes (`full-auto`, `guided`, `step-by-step`) in `state.json` and `init_state.py`.
- Session handoff & resume: `scripts/resume.py` and `.sdlc/journal.md`.
- Real gate enforcement: `scripts/install_hooks.sh` (git `pre-push`) and `check_gate.py --verify-state`.
- Requirement traceability matrix (`check_gate.py --traceability-report`) and `scripts/dashboard.py` (`docs/sdlc/DASHBOARD.md`).
- Stack-specific playbooks under `references/stacks/` (`node-express`, `nextjs`, `flutter`, `swiftui-ios`, `django-fastapi`, `springboot`).
- Sub-agent role definitions under `roles/`, plus `references/brownfield.md` and `references/compliance.md`.
- Templates for observability, DB lifecycle, cost estimate, k6/Lighthouse perf tests, Dependabot, and retrospective.
- `scripts/security_scan.sh`, `scripts/license_check.sh`, `scripts/change_request.py`, and `scripts/sync_issues.py`.
- Skill `evals/` suite and `examples/todo-app/` worked example.
- Windsurf, Copilot, and Cline adapters in `install.sh`, plus `VERSION` and `--update` summary.

## [1.0.0] - 2026-12-18
### Added
- Initial `sdlc-autopilot` skill, 10 phase references, 9 templates, 4 helper scripts, `install.sh`, `install.ps1`, and CI workflow.
