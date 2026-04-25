# Trust And Risk Model

Trust is about who published the resource and how verifiable it is. Risk is about what it can do after installation.

## Trust Levels

- `official`: Published by the host vendor, product owner, or clearly linked official organization.
- `verified`: Third-party resource with marketplace verification, signed releases, security review, or clear maintainer identity.
- `community`: Public community resource with source visibility but no strong verification.
- `unknown`: Publisher, ownership, source, or update status is unclear.

## Risk Levels

- `low`: Mostly documentation, prompts, static skills, or read-only metadata. No secrets, no code execution, no broad external access.
- `medium`: Requires package install, network access, OAuth, API keys, or limited filesystem access.
- `high`: Executes arbitrary code, shells out, controls browsers/desktops, accesses cloud credentials, reads broad local files, or asks for privileged tokens.
- `unknown`: Not enough information to assess.

## Trust Signals

Prefer resources with:

- Official docs linking to the registry or package.
- Organization-owned repository.
- Signed or versioned releases.
- Clear license and changelog.
- Recent maintenance.
- Transparent install command and configuration.
- Public issue history or support path.
- Security scan, audit, or verified badge with explanation.

## Risk Signals

Flag resources with:

- `curl | sh`, postinstall scripts, obfuscated code, or binary downloads without checksums.
- Broad OAuth scopes or admin-wide authorization.
- Requests for cloud, GitHub, database, browser, or local filesystem credentials.
- Hidden remote endpoints, telemetry, or unclear data retention.
- Stale packages with privileged access.
- Marketplace pages that hide source, publisher, or install behavior.

## Final Recommendation

Use both trust and risk:

- Official plus low or medium risk: usually recommended.
- Official plus high risk: usable with warnings; require user approval before installation.
- Community plus low risk: usually usable with warnings or recommended if source quality is strong.
- Community plus high risk: watchlist or reject unless the user explicitly accepts the tradeoff.
- Unknown trust plus medium or high risk: reject or keep in watchlist.
