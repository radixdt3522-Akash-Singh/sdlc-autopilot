# Skill Evals

## 1. Deterministic Script & Gate Evals (Runs in CI)
```bash
python3 evals/run_evals.py
```
Validates `init_state.py`, `check_gate.py`, gate blocking without approval, stack playbook existence, Phase 4 `REQ-*` traceability, `resume.py`, and `dashboard.py` across 4 sample requirements (`todo-app`, `rest-api`, `landing-page`, `mobile-app`).

## 2. Live LLM Behavioral Evals (Optional, requires Promptfoo + API key)
```bash
npx promptfoo@latest eval -c evals/promptfoo.yaml
```
Verifies that an LLM reading `SKILL.md` starts at Phase 0/1, asks clarifying questions, and does not skip ahead to coding or deployment.
