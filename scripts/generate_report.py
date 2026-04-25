#!/usr/bin/env python3
"""Generate a Markdown report from Agent Booster Kit JSONL records."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any


ORDER = ["recommended", "usable_with_warnings", "watchlist", "reject", "unknown"]
HEADINGS = {
    "recommended": "Recommended",
    "usable_with_warnings": "Usable With Warnings",
    "watchlist": "Watchlist",
    "reject": "Reject Or Skip",
    "unknown": "Unknown",
}


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def cell(value: Any) -> str:
    if isinstance(value, list):
        text = ", ".join(str(item) for item in value)
    elif isinstance(value, dict):
        text = ", ".join(f"{key}={val}" for key, val in value.items() if val not in ("", None, []))
    else:
        text = str(value or "")
    return text.replace("|", "\\|").replace("\n", " ")


def generate(records: list[dict[str, Any]]) -> str:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        groups[record.get("recommendation") or "unknown"].append(record)

    lines = ["# Agent Booster Kit Report", ""]
    for key in ORDER:
        items = groups.get(key, [])
        if not items:
            continue
        lines.extend([f"## {HEADINGS[key]}", ""])
        lines.append("| Name | Type | Hosts | Trust | Risk | Verification | Notes |")
        lines.append("|---|---|---|---|---|---|---|")
        for item in sorted(items, key=lambda record: str(record.get("name", "")).lower()):
            trust = item.get("trust") or {}
            risk = item.get("risk") or {}
            verification = item.get("verification") or {}
            lines.append(
                "| "
                + " | ".join(
                    [
                        cell(item.get("name")),
                        cell(item.get("type")),
                        cell(item.get("hosts")),
                        cell(trust.get("level")),
                        cell(risk.get("level")),
                        cell(verification.get("status") or verification.get("level")),
                        cell(item.get("notes") or item.get("summary")),
                    ]
                )
                + " |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input JSONL file")
    parser.add_argument("-o", "--output", type=Path, help="Output Markdown file; defaults to stdout")
    args = parser.parse_args()

    report = generate(read_jsonl(args.input))
    if args.output:
        args.output.write_text(report, encoding="utf-8")
    else:
        sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
