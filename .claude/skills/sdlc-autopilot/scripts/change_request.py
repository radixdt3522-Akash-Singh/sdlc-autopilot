#!/usr/bin/env python3
"""Re-open an earlier SDLC phase for a mid-flight change request and log it in state.json."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Log a change request and re-open the affected phase.")
    parser.add_argument("--phase", type=int, required=True, choices=range(1, 11), help="Earliest affected phase (1-10).")
    parser.add_argument("--reason", required=True, help="Summary of the requested change.")
    parser.add_argument("--root", default=".", help="Project root directory (default: .).")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    state_path = root / ".sdlc" / "state.json"
    if not state_path.exists():
        print(f"ERROR: {state_path} not found.")
        return 1

    state = json.loads(state_path.read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc).isoformat()
    prev_phase = state.get("current_phase")

    state["current_phase"] = args.phase
    state["completed_phases"] = [p for p in state.get("completed_phases", []) if p < args.phase]

    approvals = state.setdefault("approvals", {})
    for gated in (1, 2, 3):
        if gated >= args.phase:
            approvals[f"phase_{gated}"] = False

    state.setdefault("change_log", []).append(
        {
            "timestamp": now,
            "previous_phase": prev_phase,
            "reopened_phase": args.phase,
            "reason": args.reason.strip(),
        }
    )
    state["updated_at"] = now

    state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    print(f"Re-opened phase {args.phase} (was {prev_phase}) and logged change request.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
