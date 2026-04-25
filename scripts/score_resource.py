#!/usr/bin/env python3
"""Add simple trust, risk, and recommendation hints to normalized JSONL records."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


CODE_INSTALL_METHODS = {"cli", "docker", "npm", "pypi", "uvx"}
CODE_RISK_TERMS = ("curl |", "bash", "sh ", "postinstall", "docker run", "sudo")
SECRET_TERMS = ("api_key", "apikey", "token", "secret", "oauth", "credential")


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def score(record: dict[str, Any]) -> dict[str, Any]:
    install = record.setdefault("install", {})
    trust = record.setdefault("trust", {})
    risk = record.setdefault("risk", {})
    verification = record.setdefault("verification", {})

    install_method = str(install.get("method") or "unknown").lower()
    install_command = str(install.get("command") or "").lower()
    source_url = str(record.get("source_url") or "")
    publisher = str(record.get("publisher") or "")
    homepage = str(record.get("homepage") or "")

    if trust.get("level") in (None, "", "unknown"):
        if publisher and (homepage or source_url):
            trust["level"] = "community"
        else:
            trust["level"] = "unknown"

    if risk.get("level") in (None, "", "unknown"):
        if any(term in install_command for term in CODE_RISK_TERMS):
            risk["level"] = "high"
            risk["executes_code"] = True
        elif install_method in CODE_INSTALL_METHODS:
            risk["level"] = "medium"
            risk["executes_code"] = True
        elif install_method in {"marketplace", "manual", "mcp_config", "hosted"}:
            risk["level"] = "medium"
        else:
            risk["level"] = "unknown"

    combined = " ".join(
        str(value).lower()
        for value in [install_command, record.get("summary", ""), record.get("notes", "")]
    )
    if any(term in combined for term in SECRET_TERMS):
        risk["needs_api_key"] = True

    if verification.get("status") in (None, "", "not_checked"):
        if homepage or source_url or record.get("registry_url"):
            verification["level"] = verification.get("level") or "L0"
            verification["status"] = "metadata_checked"

    if record.get("recommendation") in (None, "", "unknown"):
        trust_level = trust.get("level")
        risk_level = risk.get("level")
        if trust_level in {"official", "verified"} and risk_level in {"low", "medium"}:
            record["recommendation"] = "recommended"
        elif trust_level == "unknown" and risk_level in {"medium", "high", "unknown"}:
            record["recommendation"] = "watchlist"
        elif risk_level == "high":
            record["recommendation"] = "usable_with_warnings"
        else:
            record["recommendation"] = "usable_with_warnings"

    return record


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input normalized JSONL file")
    parser.add_argument("-o", "--output", type=Path, help="Output JSONL file; defaults to stdout")
    args = parser.parse_args()

    records = [score(record) for record in read_jsonl(args.input)]
    lines = "\n".join(json.dumps(record, ensure_ascii=False, sort_keys=True) for record in records)
    if lines:
        lines += "\n"

    if args.output:
        args.output.write_text(lines, encoding="utf-8")
    else:
        sys.stdout.write(lines)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
