#!/usr/bin/env python3
"""Run skill eval cases against sdlc-autopilot scripts and reference playbooks."""

from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / ".claude" / "skills" / "sdlc-autopilot"
SCRIPTS = SKILL_DIR / "scripts"
EVALS_DIR = Path(__file__).resolve().parent


def run_eval(case_path: Path) -> None:
    case = json.loads(case_path.read_text(encoding="utf-8"))
    playbook = SKILL_DIR / case["expected_playbook"]
    assert playbook.exists(), f"{case['name']}: missing playbook {playbook}"

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        subprocess.run(
            [
                "python3",
                str(SCRIPTS / "init_state.py"),
                "--root",
                str(work),
                "--requirement",
                case["requirement"],
                "--project-name",
                case["name"],
                "--autonomy",
                "full-auto",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
        )

        # Phase 0
        (work / "docs" / "sdlc" / "intake.md").write_text(
            f"# Intake\n{case['requirement']}\n", encoding="utf-8"
        )
        subprocess.run(
            ["python3", str(SCRIPTS / "check_gate.py"), "--root", str(work), "--phase", "0", "--advance"],
            check=True,
            stdout=subprocess.DEVNULL,
        )

        # Phase 1 (must fail without approval, pass with --approve)
        prd_lines = [f"# PRD — {case['name']}"] + [
            f"| {req} | Core capability | Must | US-001 |" for req in case["must_reqs"]
        ]
        (work / "docs" / "sdlc" / "PRD.md").write_text("\n".join(prd_lines) + "\n", encoding="utf-8")
        (work / "docs" / "sdlc" / "user-stories.md").write_text(
            "# User Stories\n### US-001\nGiven / When / Then\n", encoding="utf-8"
        )

        res = subprocess.run(
            ["python3", str(SCRIPTS / "check_gate.py"), "--root", str(work), "--phase", "1", "--advance"],
            stdout=subprocess.DEVNULL,
        )
        assert res.returncode != 0, f"{case['name']}: Phase 1 should fail without approval"

        subprocess.run(
            ["python3", str(SCRIPTS / "check_gate.py"), "--root", str(work), "--phase", "1", "--approve", "--advance"],
            check=True,
            stdout=subprocess.DEVNULL,
        )

        # Phase 2
        state_path = work / ".sdlc" / "state.json"
        state = json.loads(state_path.read_text(encoding="utf-8"))
        state["stack"] = case["expected_stack"]
        state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
        (work / "docs" / "sdlc" / "architecture.md").write_text("# Architecture\n", encoding="utf-8")
        (work / "docs" / "sdlc" / "API-spec.md").write_text("# API Spec\n", encoding="utf-8")
        (work / "docs" / "sdlc" / "ADRs" / "ADR-001-stack.md").write_text("# ADR-001\n", encoding="utf-8")
        subprocess.run(
            ["python3", str(SCRIPTS / "check_gate.py"), "--root", str(work), "--phase", "2", "--approve", "--advance"],
            check=True,
            stdout=subprocess.DEVNULL,
        )

        # Phase 3 & 4 traceability
        (work / "docs" / "sdlc" / "ui-ux.md").write_text("# UI/UX\n", encoding="utf-8")
        subprocess.run(
            ["python3", str(SCRIPTS / "check_gate.py"), "--root", str(work), "--phase", "3", "--approve", "--advance"],
            check=True,
            stdout=subprocess.DEVNULL,
        )

        plan_lines = [f"# Plan"] + [f"- TASK-00{i+1} ({req}): Implement" for i, req in enumerate(case["must_reqs"])]
        (work / "docs" / "sdlc" / "plan.md").write_text("\n".join(plan_lines) + "\n", encoding="utf-8")
        subprocess.run(
            ["python3", str(SCRIPTS / "check_gate.py"), "--root", str(work), "--phase", "4", "--advance"],
            check=True,
            stdout=subprocess.DEVNULL,
        )

        # Resume & Dashboard
        subprocess.run(["python3", str(SCRIPTS / "resume.py"), "--root", str(work)], check=True, stdout=subprocess.DEVNULL)
        subprocess.run(["python3", str(SCRIPTS / "dashboard.py"), "--root", str(work)], check=True, stdout=subprocess.DEVNULL)
        assert (work / "docs" / "sdlc" / "DASHBOARD.md").exists()

    print(f"EVAL PASSED: {case['name']}")


def main() -> int:
    cases = sorted(EVALS_DIR.glob("*.json"))
    assert cases, "No eval cases found"
    for c in cases:
        run_eval(c)
    print(f"All {len(cases)} evals passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
