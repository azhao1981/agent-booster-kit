---
name: agent-booster-kit
description: Use when collecting, searching, comparing, and verifying resources that enhance AI agents, including Skills, MCP servers, plugins, IDE extensions, connectors, app integrations, and resource directories. Helps normalize metadata, assess trust and risk, and produce practical install-readiness reports.
---

# Agent Booster Kit

Use this skill to help people find and validate ways to enhance an AI agent's capabilities. Treat Skills, MCP servers, plugins, extensions, connectors, and app integrations as different packaging forms for the same goal: giving an agent more usable capability.

## Default Assumptions

- The user wants practical collection, comparison, and install-readiness analysis, not marketing copy.
- Verify claims from official pages, source repositories, package registries, or host documentation when current accuracy matters.
- Do not claim a platform is official, verified, audited, or enterprise-ready unless the source supports that claim.
- Do not execute install commands during discovery unless the user explicitly asks for installation testing.

## Workflow

1. Classify each target using `references/taxonomy.md`.
2. Gather source evidence from official docs, repository metadata, package registries, marketplace pages, and trusted announcements.
3. Normalize each resource into the catalog fields in `schemas/resource.schema.json`.
4. Assign trust and risk using `references/trust-model.md`.
5. Verify install readiness using `references/install-verification.md`.
6. Produce a report with four groups: recommended, usable with warnings, watchlist, and reject or skip.

## Verification Levels

- `L0 existence`: URL, repository, or marketplace page exists.
- `L1 metadata`: publisher, host, type, license, version, install method, and update signal are clear.
- `L2 static risk`: install command, permissions, secrets, file access, code execution, and external domains are inspected.
- `L3 install plan`: installation can be described or configured without executing untrusted code.
- `L4 sandbox install`: installation is attempted in an isolated workspace after user approval.
- `L5 smoke test`: the enhanced capability is loaded and minimally exercised after user approval.

Default to L0-L3. Use L4-L5 only when requested and when the risk is acceptable.

## Safety Rules

- Treat npm, pnpm, yarn, uvx, pip, docker, shell scripts, IDE extensions, Open WebUI functions, and remote MCP servers as code or credential execution surfaces.
- Flag any resource that needs API keys, OAuth scopes, filesystem access, browser control, shell execution, cloud credentials, or local network access.
- Prefer read-only checks and generated install plans before executing commands.
- For MCP servers, inspect transport, command, args, env vars, exposed tools, auth model, and external domains.
- For Skills, inspect `SKILL.md`, bundled scripts, referenced assets, install hooks, and any command examples.
- For plugins and extensions, inspect host compatibility, publisher identity, permissions, release age, source availability, and organization controls.

## Output Format

For short requests, answer with:

- What it is
- Whether it is worth collecting
- Install-readiness level
- Trust level
- Risk level
- Main concerns
- Suggested next action

For collection tasks, produce a table with:

`name`, `type`, `host`, `source`, `install method`, `trust`, `risk`, `verification`, `recommendation`, `notes`

## References

- Use `references/taxonomy.md` to classify resources.
- Use `references/trust-model.md` to score trust and risk.
- Use `references/install-verification.md` before installation or smoke tests.
- Use `references/source-list.md` as seed sources when the user asks to discover more sites.

## Scripts

- `scripts/normalize_catalog.py`: normalize loose YAML or JSON resource records into JSONL.
- `scripts/score_resource.py`: assign simple trust and risk hints from normalized records.
- `scripts/generate_report.py`: turn JSONL records into a Markdown report.
