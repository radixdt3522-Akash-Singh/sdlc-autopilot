#!/usr/bin/env python3
"""Initialize .sdlc/state.json, .sdlc/journal.md, and docs/sdlc/ for a new sdlc-autopilot run."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def detect_project_type(root: Path) -> str:
    """Detect whether the target directory is a new or existing codebase."""
    ignore = {".sdlc", "docs", ".git", ".claude", ".agent", ".gemini", ".codex", ".cursor", ".DS_Store"}
    entries = [p.name for p in root.iterdir() if p.name not in ignore]
    return "existing" if entries else "new"


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize SDLC Autopilot state.")
    parser.add_argument("--requirement", required=True, help="Plain-language product requirement.")
    parser.add_argument("--project-name", default="", help="Optional project name.")
    parser.add_argument(
        "--project-type",
        choices=["new", "existing", "auto"],
        default="auto",
        help="Whether the repo is new or existing (default: auto).",
    )
    parser.add_argument(
        "--autonomy",
        choices=["full-auto", "guided", "step-by-step"],
        default="full-auto",
        help="Autonomy mode: full-auto (gates only), guided (milestones), or step-by-step.",
    )
    parser.add_argument("--root", default=".", help="Target project root directory (default: .).")
    parser.add_argument("--force", action="store_true", help="Overwrite existing .sdlc/state.json.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    sdlc_dir = root / ".sdlc"
    state_path = sdlc_dir / "state.json"
    journal_path = sdlc_dir / "journal.md"
    docs_dir = root / "docs" / "sdlc"

    if state_path.exists() and not args.force:
        print(f"ERROR: {state_path} already exists. Use --force to overwrite.")
        return 1

    template_path = Path(__file__).resolve().parent.parent / "templates" / "state.json"
    state = json.loads(template_path.read_text(encoding="utf-8"))

    now = datetime.now(timezone.utc).isoformat()
    project_type = detect_project_type(root) if args.project_type == "auto" else args.project_type

    state["project_name"] = args.project_name or root.name
    state["requirement"] = args.requirement.strip()
    state["project_type"] = project_type
    state["autonomy_mode"] = args.autonomy
    state["current_phase"] = 0
    state["created_at"] = now
    state["updated_at"] = now

    sdlc_dir.mkdir(parents=True, exist_ok=True)
    docs_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / "ADRs").mkdir(parents=True, exist_ok=True)

    state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")

    if not journal_path.exists() or args.force:
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        journal_path.write_text(
            f"# SDLC Session Journal\n\n---\n\n## Entries\n"
            f"- `{stamp}` — **Phase 0 (Intake):** Initialized `{state['project_name']}` "
            f"(`project_type={project_type}`, `autonomy_mode={args.autonomy}`).\n",
            encoding="utf-8",
        )

    print(
        f"Initialized {state_path} "
        f"(project_type={project_type}, autonomy_mode={args.autonomy}, current_phase=0)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
