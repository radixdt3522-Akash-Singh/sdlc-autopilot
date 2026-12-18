#!/usr/bin/env python3
"""Sync TASK-* items from docs/sdlc/plan.md to GitHub Issues (requires gh CLI; defaults to --dry-run)."""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

TASK_RE = re.compile(r"\b(TASK-\d+)\b[:\s-]*(.+)")


def extract_tasks(plan_path: Path) -> list[tuple[str, str]]:
    tasks: list[tuple[str, str]] = []
    seen: set[str] = set()
    for line in plan_path.read_text(encoding="utf-8").splitlines():
        m = TASK_RE.search(line)
        if m and m.group(1) not in seen:
            task_id = m.group(1)
            title = re.sub(r"[|`*]+", "", m.group(2)).strip()[:120]
            seen.add(task_id)
            tasks.append((task_id, title))
    return tasks


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync TASK-* items from plan.md to GitHub Issues.")
    parser.add_argument("--root", default=".", help="Project root directory (default: .).")
    parser.add_argument("--apply", action="store_true", help="Actually create GitHub issues via gh CLI (default: dry-run).")
    args = parser.parse_args()

    plan_path = Path(args.root).resolve() / "docs" / "sdlc" / "plan.md"
    if not plan_path.exists():
        print(f"ERROR: {plan_path} not found.")
        return 1

    tasks = extract_tasks(plan_path)
    if not tasks:
        print("No TASK-* items found in docs/sdlc/plan.md.")
        return 0

    for task_id, desc in tasks:
        title = f"{task_id}: {desc}"
        if not args.apply:
            print(f"[DRY-RUN] Would create GitHub issue: {title}")
        else:
            subprocess.run(
                ["gh", "issue", "create", "--title", title, "--body", f"Tracked from `docs/sdlc/plan.md` ({task_id})."],
                check=True,
            )
            print(f"Created issue: {title}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
