#!/usr/bin/env python3
"""Generate docs/sdlc/DASHBOARD.md with phase progress, Mermaid flow, and traceability matrix."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from check_gate import build_traceability_report

PHASE_NAMES = [
    "Intake",
    "Requirements",
    "Architecture",
    "UI/UX",
    "Planning",
    "Development",
    "Testing",
    "Security",
    "CI/CD",
    "Docs",
    "Release",
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate docs/sdlc/DASHBOARD.md.")
    parser.add_argument("--root", default=".", help="Project root directory (default: .).")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    state_path = root / ".sdlc" / "state.json"
    if not state_path.exists():
        print(f"ERROR: {state_path} not found.")
        return 1

    state = json.loads(state_path.read_text(encoding="utf-8"))
    completed = set(state.get("completed_phases", []))
    cur = state.get("current_phase", 0)
    approvals = state.get("approvals", {})

    rows = []
    for idx, name in enumerate(PHASE_NAMES):
        if idx in completed or cur == "completed":
            status = "Done"
        elif idx == cur:
            status = "In Progress"
        else:
            status = "Pending"
        gate = f"Approved={approvals.get(f'phase_{idx}', False)}" if idx in (1, 2, 3) else "-"
        rows.append(f"| {idx} | {name} | {status} | {gate} |")

    matrix = build_traceability_report(root)
    out_path = root / "docs" / "sdlc" / "DASHBOARD.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    content = f"""# SDLC Project Dashboard

**Project:** `{state.get('project_name')}`  
**Type:** `{state.get('project_type')}` | **Autonomy:** `{state.get('autonomy_mode', 'full-auto')}` | **Current Phase:** `{cur}`

## Phase Progress

```mermaid
flowchart LR
  P0["0 Intake"] --> P1["1 Req (Gate)"] --> P2["2 Arch (Gate)"] --> P3["3 UX (Gate)"] --> P4["4 Plan"] --> P5["5 Dev"] --> P6["6 Test"] --> P7["7 Sec"] --> P8["8 CI/CD"] --> P9["9 Docs"] --> P10["10 Release"]
```

| Phase | Name | Status | Gate |
|---|---|---|---|
{chr(10).join(rows)}

## Requirement Traceability Matrix

{matrix}
"""
    out_path.write_text(content, encoding="utf-8")
    print(f"Generated {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
