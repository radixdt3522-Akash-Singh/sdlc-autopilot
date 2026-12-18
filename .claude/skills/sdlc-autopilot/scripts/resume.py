#!/usr/bin/env python3
"""Print a concise session handoff briefing from .sdlc/state.json and .sdlc/journal.md."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

PHASE_NAMES = {
    0: "Intake",
    1: "Requirements Gathering",
    2: "Architecture & Tech Stack",
    3: "UI/UX Design",
    4: "Planning",
    5: "Development",
    6: "Testing",
    7: "Security & Quality Review",
    8: "CI/CD & Deployment",
    9: "Documentation",
    10: "Release & Maintenance",
    "completed": "Completed",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Resume briefing for sdlc-autopilot.")
    parser.add_argument("--root", default=".", help="Project root directory (default: .).")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    state_path = root / ".sdlc" / "state.json"
    if not state_path.exists():
        print("No .sdlc/state.json found. Start with Phase 0 (Intake).")
        return 1

    state = json.loads(state_path.read_text(encoding="utf-8"))
    cur = state.get("current_phase", 0)
    phase_label = PHASE_NAMES.get(cur, str(cur))
    stack = state.get("stack", {})
    stack_str = ", ".join(v for v in [stack.get("language"), stack.get("framework"), stack.get("database")] if v) or "Not selected yet"

    print("=== SDLC Autopilot Resume Briefing ===")
    print(f"Project:       {state.get('project_name')} ({state.get('project_type', 'new')})")
    print(f"Autonomy Mode: {state.get('autonomy_mode', 'full-auto')}")
    print(f"Current Phase: {cur} — {phase_label}")
    print(f"Completed:     {state.get('completed_phases', [])}")
    print(f"Stack:         {stack_str}")
    print(f"Approvals:     {state.get('approvals', {})}")

    open_q = state.get("open_questions", [])
    print(f"Open Questions ({len(open_q)}): {open_q[:3] if open_q else 'None'}")

    journal_path = root / ".sdlc" / "journal.md"
    if journal_path.exists():
        lines = [ln.strip() for ln in journal_path.read_text(encoding="utf-8").splitlines() if ln.strip().startswith("- ")]
        if lines:
            print(f"Last Journal:  {lines[-1]}")

    if cur == "completed":
        print("Next Action:   All phases completed. Ready for release/retrospective.")
    else:
        print(f"Next Action:   Read references/{int(cur):02d}-*.md (or Phase 0) and continue Phase {cur}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
