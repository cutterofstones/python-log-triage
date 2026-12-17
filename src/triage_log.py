#!/usr/bin/env python3
"""Parse a simple TIMESTAMP LEVEL message log and print a triage summary."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

LINE_RE = re.compile(
    r"^(?P<ts>\S+)\s+(?P<level>INFO|WARN|ERROR)\s+(?P<msg>.*)$"
)


def parse_log(path: Path) -> tuple[Counter[str], list[str]]:
    counts: Counter[str] = Counter()
    errors: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            counts["OTHER"] += 1
            continue
        level = m.group("level")
        counts[level] += 1
        if level == "ERROR":
            errors.append(line)
    return counts, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Triage a simple app log file")
    parser.add_argument("path", type=Path, help="Path to log file")
    parser.add_argument(
        "--fail-on-error",
        action="store_true",
        help="Exit 1 if any ERROR lines are present",
    )
    args = parser.parse_args(argv)

    if not args.path.is_file():
        print(f"File not found: {args.path}", file=sys.stderr)
        return 2

    counts, errors = parse_log(args.path)
    print(f"=== Triage: {args.path} ===")
    for level in ("INFO", "WARN", "ERROR", "OTHER"):
        print(f"{level:5} {counts.get(level, 0)}")

    if errors:
        print("\n=== ERROR lines ===")
        for e in errors:
            print(e)

    if args.fail_on_error and errors:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
