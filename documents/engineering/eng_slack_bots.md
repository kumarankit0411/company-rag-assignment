# Slack Bot Standards

All bots integrate via Slack Bolt with OAuth installed per workspace. Security review required before production tokens.

## Naming

Bots must use the **`corp-` prefix** and live in the **Integrations** Slack workspace. Display name includes team owner (example `corp-deploy — Platform`). User-facing descriptions explain data accessed and retention.

Bots posting to public channels need change management ticket. PII and credentials never logged by bot middleware; use structured trace IDs only.
