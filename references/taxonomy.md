# Taxonomy

Classify resources by what the user installs or adopts, not by how the vendor markets it.

## Resource Types

- `skill`: Agent-readable instructions, workflows, references, or scripts. Common signs: `SKILL.md`, Claude Skills, Codex Skills, OpenClaw Skills.
- `mcp_server`: A Model Context Protocol server exposing tools, resources, prompts, or connectors through stdio, SSE, streamable HTTP, or hosted transport.
- `plugin`: A host-specific package that may bundle skills, MCP servers, commands, hooks, agents, UI, or configuration.
- `extension`: IDE, editor, browser, or desktop app extension installed into a host such as VS Code, Cursor, JetBrains, Chrome, or Open VSX-compatible apps.
- `connector`: Managed integration to SaaS, data sources, or enterprise systems. Common signs: OAuth, admin approval, scopes, app directory, remote MCP.
- `directory`: A site or repository that indexes resources but is not itself the installable capability.
- `package`: npm, PyPI, Docker, Homebrew, uv, or other package used by one of the above types.

## Host Values

Use lowercase host IDs when possible:

- `codex`
- `claude`
- `claude-code`
- `chatgpt`
- `openclaw`
- `cursor`
- `cline`
- `windsurf`
- `vscode`
- `open-vsx`
- `jetbrains`
- `dify`
- `coze`
- `open-webui`
- `modelscope`
- `smithery`
- `glama`
- `pipedream`
- `zapier`
- `workato`
- `unknown`

## Recommendation Values

- `recommended`: Clear source, clear install path, reasonable risk, enough metadata.
- `usable_with_warnings`: Useful but has code execution, secrets, weak provenance, or unclear maintenance.
- `watchlist`: Real but immature, stale, sparse, unavailable in some regions, or claims need verification.
- `reject`: Cannot verify existence, impersonates another project, lacks install clarity, or shows unacceptable risk.
