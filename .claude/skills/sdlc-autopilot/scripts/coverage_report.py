#!/usr/bin/env python3
"""Verify test coverage against a minimum threshold (default: 80%)."""

from __future__ import annotations

import argparse
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path


def parse_js_summary(path: Path) -> float:
    data = json.loads(path.read_text(encoding="utf-8"))
    return float(data["total"]["lines"]["pct"])


def parse_cobertura_xml(path: Path) -> float:
    tree = ET.parse(path)
    root = tree.getroot()
    rate = root.attrib.get("line-rate")
    if rate is None:
        raise ValueError("Missing 'line-rate' attribute in coverage.xml")
    return float(rate) * 100.0


def parse_go_cover(path: Path) -> float:
    out = subprocess.check_output(["go", "tool", "cover", f"-func={path}"], text=True)
    for line in reversed(out.splitlines()):
        if line.startswith("total:"):
            pct_str = line.split()[-1].rstrip("%")
            return float(pct_str)
    raise ValueError("Could not find total coverage line in go tool cover output")


def detect_coverage(root: Path) -> tuple[str, float] | None:
    js_summary = root / "coverage" / "coverage-summary.json"
    if js_summary.exists():
        return ("coverage/coverage-summary.json", parse_js_summary(js_summary))

    cov_xml = root / "coverage.xml"
    if cov_xml.exists():
        return ("coverage.xml", parse_cobertura_xml(cov_xml))

    go_cov = root / "coverage.out"
    if go_cov.exists():
        return ("coverage.out", parse_go_cover(go_cov))

    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Check test coverage against minimum threshold.")
    parser.add_argument("--min", type=float, default=80.0, help="Minimum required coverage percentage (default: 80).")
    parser.add_argument("--root", default=".", help="Project root directory (default: .).")
    parser.add_argument("--value", type=float, default=None, help="Explicit coverage percentage override.")
    args = parser.parse_args()

    if args.value is not None:
        source, pct = ("--value", args.value)
    else:
        detected = detect_coverage(Path(args.root).resolve())
        if detected is None:
            print("ERROR: No coverage report found (checked coverage/coverage-summary.json, coverage.xml, coverage.out).")
            return 1
        source, pct = detected

    print(f"Coverage ({source}): {pct:.2f}% (minimum required: {args.min:.2f}%)")
    if pct < args.min:
        print("COVERAGE CHECK FAILED")
        return 1

    print("COVERAGE CHECK PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
