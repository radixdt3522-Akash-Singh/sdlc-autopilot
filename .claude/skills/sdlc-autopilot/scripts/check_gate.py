#!/usr/bin/env python3
"""Verify phase exit criteria, required artifacts, requirement traceability, and gate approvals."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

GATED_PHASES = {1, 2, 3}
CONVENTIONAL_COMMIT_RE = re.compile(
    r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-zA-Z0-9_.-]+\))?!?: .+"
)

PHASE_REQUIREMENTS: dict[int, dict[str, object]] = {
    0: {
        "name": "Intake",
        "files": [".sdlc/state.json", "docs/sdlc/intake.md"],
        "globs": [],
        "contains": {},
    },
    1: {
        "name": "Requirements Gathering",
        "files": ["docs/sdlc/PRD.md", "docs/sdlc/user-stories.md"],
        "globs": [],
        "contains": {
            "docs/sdlc/PRD.md": ["REQ-"],
            "docs/sdlc/user-stories.md": ["US-", "Given", "When", "Then"],
        },
    },
    2: {
        "name": "Architecture & Tech Stack",
        "files": ["docs/sdlc/architecture.md", "docs/sdlc/API-spec.md"],
        "globs": ["docs/sdlc/ADRs/ADR-*.md"],
        "contains": {},
    },
    3: {
        "name": "UI/UX Design",
        "files": ["docs/sdlc/ui-ux.md"],
        "globs": [],
        "contains": {},
    },
    4: {
        "name": "Planning",
        "files": ["docs/sdlc/plan.md"],
        "globs": [],
        "contains": {"docs/sdlc/plan.md": ["TASK-", "REQ-"]},
    },
    5: {
        "name": "Development",
        "files": ["docs/sdlc/plan.md"],
        "globs": [],
        "contains": {},
    },
    6: {
        "name": "Testing",
        "files": ["docs/sdlc/test-plan.md"],
        "globs": [],
        "contains": {"docs/sdlc/test-plan.md": ["TC-"]},
    },
    7: {
        "name": "Security & Quality Review",
        "files": ["docs/sdlc/security-review.md"],
        "globs": [],
        "contains": {"docs/sdlc/security-review.md": ["OWASP"]},
    },
    8: {
        "name": "CI/CD & Deployment",
        "files": ["docs/sdlc/deployment.md"],
        "globs": [".github/workflows/*.yml", ".github/workflows/*.yaml", "Dockerfile"],
        "contains": {},
    },
    9: {
        "name": "Documentation",
        "files": ["README.md", "CHANGELOG.md", "docs/sdlc/user-guide.md"],
        "globs": [],
        "contains": {},
    },
    10: {
        "name": "Release & Maintenance",
        "files": ["docs/sdlc/release-checklist.md", "docs/sdlc/backlog-v2.md"],
        "globs": [],
        "contains": {},
    },
}


def extract_must_reqs(prd_path: Path) -> list[str]:
    """Extract REQ-XXX IDs marked as Must priority from PRD.md."""
    if not prd_path.exists():
        return []
    must_reqs: list[str] = []
    for line in prd_path.read_text(encoding="utf-8").splitlines():
        if re.search(r"\bMust\b", line, re.IGNORECASE):
            for req_id in re.findall(r"\bREQ-\d+\b", line):
                if req_id not in must_reqs:
                    must_reqs.append(req_id)
    return must_reqs


def check_conventional_commits(root: Path) -> list[str]:
    """Verify recent commits in a git repo follow Conventional Commits."""
    if not (root / ".git").exists():
        return []
    try:
        out = subprocess.check_output(
            ["git", "-C", str(root), "log", "-n", "10", "--pretty=%s"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        return []
    bad = [line for line in out.splitlines() if line.strip() and not CONVENTIONAL_COMMIT_RE.match(line)]
    if bad:
        return [f"Non-conventional commit message found: '{bad[0]}'"]
    return []


def check_phase(root: Path, phase: int, require_approval: bool, check_commits: bool = False) -> list[str]:
    errors: list[str] = []
    state_path = root / ".sdlc" / "state.json"
    if not state_path.exists():
        return [f"Missing state file: {state_path}"]

    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {state_path}: {exc}"]

    if not state.get("requirement"):
        errors.append("state.json: 'requirement' must be non-empty")

    spec = PHASE_REQUIREMENTS[phase]
    for rel in spec["files"]:  # type: ignore[index]
        p = root / str(rel)
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"Missing or empty required artifact: {rel}")

    globs: list[str] = spec["globs"]  # type: ignore[assignment]
    if globs:
        matched = any(list(root.glob(pattern)) for pattern in globs)
        if not matched:
            errors.append(f"Missing artifact matching one of: {', '.join(globs)}")

    contains: dict[str, list[str]] = spec["contains"]  # type: ignore[assignment]
    for rel, tokens in contains.items():
        p = root / rel
        if p.exists():
            text = p.read_text(encoding="utf-8")
            for token in tokens:
                if token not in text:
                    errors.append(f"{rel} is missing expected marker '{token}'")

    if phase == 2:
        stack = state.get("stack", {})
        if not stack.get("language") or not stack.get("framework"):
            errors.append("state.json: 'stack.language' and 'stack.framework' must be set in Phase 2")

    # Enforce Must-requirement traceability in Planning (4) and Testing (6).
    if phase in (4, 6):
        must_reqs = extract_must_reqs(root / "docs" / "sdlc" / "PRD.md")
        target_rel = "docs/sdlc/plan.md" if phase == 4 else "docs/sdlc/test-plan.md"
        target_path = root / target_rel
        if must_reqs and target_path.exists():
            target_text = target_path.read_text(encoding="utf-8")
            missing = [req for req in must_reqs if req not in target_text]
            if missing:
                errors.append(f"Traceability gap in {target_rel}: missing Must requirements {', '.join(missing)}")

    if check_commits and phase == 5:
        errors.extend(check_conventional_commits(root))

    if require_approval and phase in GATED_PHASES:
        approvals = state.get("approvals", {})
        if not approvals.get(f"phase_{phase}", False):
            errors.append(f"Gate approval required: approvals.phase_{phase} is not true")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify SDLC phase gate and exit criteria.")
    parser.add_argument("--phase", type=int, required=True, choices=range(0, 11), help="Phase number (0-10).")
    parser.add_argument("--root", default=".", help="Project root directory (default: .).")
    parser.add_argument("--require-approval", action="store_true", help="Also enforce user gate approval.")
    parser.add_argument("--approve", action="store_true", help="Record user approval for gated phase (1-3).")
    parser.add_argument("--advance", action="store_true", help="Advance current_phase if all checks pass.")
    parser.add_argument("--check-commits", action="store_true", help="Verify Conventional Commits in Phase 5.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    state_path = root / ".sdlc" / "state.json"

    if args.approve and args.phase in GATED_PHASES and state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
        state.setdefault("approvals", {})[f"phase_{args.phase}"] = True
        state["updated_at"] = datetime.now(timezone.utc).isoformat()
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        print(f"Recorded approval for phase {args.phase}.")

    errors = check_phase(root, args.phase, args.require_approval or args.advance, args.check_commits)
    phase_name = PHASE_REQUIREMENTS[args.phase]["name"]

    if errors:
        print(f"GATE FAILED — Phase {args.phase} ({phase_name}):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"GATE PASSED — Phase {args.phase} ({phase_name})")

    if args.advance:
        state = json.loads(state_path.read_text(encoding="utf-8"))
        completed = state.setdefault("completed_phases", [])
        if args.phase not in completed:
            completed.append(args.phase)
        state["current_phase"] = "completed" if args.phase == 10 else args.phase + 1
        state["updated_at"] = datetime.now(timezone.utc).isoformat()
        state_path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
        print(f"Advanced current_phase -> {state['current_phase']}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
