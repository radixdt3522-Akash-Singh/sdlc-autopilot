#!/usr/bin/env python3
"""Check project environment, SDLC state, hooks, and available tooling."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path


def check_tool(name: str) -> str:
    return shutil.which(name) or "NOT FOUND"


def main() -> int:
    parser = argparse.ArgumentParser(description="Diagnose sdlc-autopilot environment and project health.")
    parser.add_argument("--root", default=".", help="Project root directory (default: .).")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    print(f"=== SDLC Autopilot Doctor ({root}) ===")
    print(f"python3:   {sys.version.split()[0]}")
    for tool in ("git", "node", "npm", "go", "cargo", "docker", "gh"):
        print(f"{tool + ':':10} {check_tool(tool)}")

    state_path = root / ".sdlc" / "state.json"
    if state_path.exists():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
            print(f"state:     OK (phase={state.get('current_phase')}, autonomy={state.get('autonomy_mode')})")
        except json.JSONDecodeError as exc:
            print(f"state:     INVALID JSON ({exc})")
            return 1
    else:
        print("state:     Not initialized (run init_state.py)")

    hook_path = root / ".git" / "hooks" / "pre-push"
    if (root / ".git").exists():
        print(f"pre-push:  {'Installed' if hook_path.exists() else 'Not installed (run install_hooks.sh)'}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
