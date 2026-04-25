# Install Verification

Use the least invasive verification level that answers the user's question.

## L0 Existence

Check:

- Homepage loads.
- Source repository or package page exists.
- Marketplace listing is accessible.
- Name, publisher, and purpose are visible.

## L1 Metadata

Capture:

- Type and host.
- Publisher and source URL.
- License if available.
- Version or release signal.
- Last update signal.
- Install method.
- Supported platforms.

## L2 Static Risk

Inspect before execution:

- Install commands and package managers.
- Scripts, binaries, Docker images, and postinstall behavior.
- Required environment variables.
- OAuth scopes and API permissions.
- Filesystem, shell, browser, desktop, or network access.
- External domains and telemetry.

## L3 Install Plan

Produce a plan without execution:

- Commands to run.
- Files to edit.
- Environment variables needed.
- Rollback or uninstall path.
- Expected success signal.
- Risks that require approval.

## L4 Sandbox Install

Only after user approval:

- Use an isolated workspace or disposable environment.
- Avoid using real secrets unless the user provides purpose-specific test credentials.
- Capture installed files, changed config, and logs.
- Stop if the installer requests unexpected permissions.

## L5 Smoke Test

Only after L4 succeeds:

- For MCP: start the server and list tools/resources/prompts.
- For Skills: confirm required files exist and sample invocation is coherent.
- For Plugins: confirm the host recognizes the plugin.
- For Extensions: confirm the host can load it and permissions match expectations.
- For Connectors: confirm auth flow and scope description, preferably without live data mutation.

## Installation Report

Include:

- Verification level reached.
- Commands or config reviewed.
- Whether installation was executed.
- Required secrets or permissions.
- Success signal.
- Failure reason if any.
- Recommendation.
