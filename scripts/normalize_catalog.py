#!/usr/bin/env python3
"""Normalize Agent Booster Kit resource records into JSONL."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


TYPE_ALIASES = {
    "skill": "skill",
    "skills": "skill",
    "mcp": "mcp_server",
    "mcp server": "mcp_server",
    "mcp_server": "mcp_server",
    "plugin": "plugin",
    "plugins": "plugin",
    "extension": "extension",
    "connector": "connector",
    "directory": "directory",
    "hub": "directory",
    "marketplace": "directory",
    "package": "package",
}


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "unknown"


def read_records(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return []

    if path.suffix.lower() == ".jsonl":
        return [json.loads(line) for line in text.splitlines() if line.strip()]

    data = json.loads(text)
    if isinstance(data, list):
        return data
    if isinstance(data, dict) and isinstance(data.get("resources"), list):
        return data["resources"]
    if isinstance(data, dict):
        return [data]
    raise ValueError(f"Unsupported top-level JSON in {path}")


def normalize(record: dict[str, Any]) -> dict[str, Any]:
    name = str(record.get("name") or record.get("title") or "").strip()
    if not name:
        raise ValueError(f"Record is missing name: {record}")

    raw_type = str(record.get("type") or record.get("category") or "unknown").strip().lower()
    resource_type = TYPE_ALIASES.get(raw_type, "unknown")
    hosts = record.get("hosts") or record.get("host") or []
    if isinstance(hosts, str):
        hosts = [hosts]

    normalized = {
        "id": record.get("id") or slugify(name),
        "name": name,
        "type": resource_type,
        "summary": record.get("summary") or record.get("description") or "",
        "homepage": record.get("homepage") or record.get("url") or "",
        "source_url": record.get("source_url") or record.get("repo") or record.get("repository") or "",
        "registry_url": record.get("registry_url") or "",
        "publisher": record.get("publisher") or record.get("author") or "",
        "hosts": [str(host).strip().lower() for host in hosts if str(host).strip()],
        "install": record.get("install") or {"method": record.get("install_method") or "unknown"},
        "trust": record.get("trust") or {"level": record.get("trust_level") or "unknown"},
        "risk": record.get("risk") or {"level": record.get("risk_level") or "unknown"},
        "verification": record.get("verification") or {
            "level": record.get("verification_level") or "not_checked",
            "status": record.get("verification_status") or "not_checked",
        },
        "recommendation": record.get("recommendation") or "unknown",
        "tags": record.get("tags") or [],
        "notes": record.get("notes") or "",
    }
    return normalized


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input JSON or JSONL file")
    parser.add_argument("-o", "--output", type=Path, help="Output JSONL file; defaults to stdout")
    args = parser.parse_args()

    records = [normalize(record) for record in read_records(args.input)]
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
