# n8n v3

> n8n is a fair-code workflow automation platform (self-hosted or cloud) with 400+ integrations and AI agent nodes; version 3 is a major, one-way upgrade that removes legacy nodes and tightens security defaults.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 🏪 Small business · 💻 Tech | Production-ready | Free self-hosted · paid Cloud | 15 min (fresh) · 1–2 h (upgrade) |

## Why use it

n8n connects the tools a business already runs – Gmail, Sheets, HubSpot, QuickBooks, Slack, Jira, GitHub – with visual workflows, code steps and AI agent nodes. Self-hosting keeps data in-house at no licence cost.

- 🏪 **Small business:** "new invoice email → extract amount and due date with an AI node → add a row to the bookkeeping sheet → Slack the owner" without hiring a developer.
- 💻 **Tech:** "new Jira ticket → create GitHub branch and draft PR → post to the team channel".

**What changes in v3** (first stable release 3.4.1; v3 became the default on n8n Cloud, Docker Hub and GitHub on 1 Dec 2026):

- Legacy nodes are removed or frozen (for example the old *Function*/*Cron*-style nodes, the *HTTP Request Tool*, legacy AI nodes). **AI Agent node versions below 2 and older agent modes are not migrated automatically.**
- A Content Security Policy is enforced by default.
- *AI Transform* nodes must be migrated before upgrading.
- The upgrade is **one-way** – going back to 2.x means restoring a backup. v1 users must upgrade to 2.x first.
- Docker `latest` and `stable` tags now point to v3, so auto-updating containers will jump to v3.

## Requirements

- Docker with Docker Compose
- Variables in `.env` (see [`../../.env.example`](../../.env.example)): `N8N_ENCRYPTION_KEY`, `GENERIC_TIMEZONE`

## Run it

Fresh install, pinned to a v3 release:

```bash
cp ../../.env.example .env        # fill in N8N_ENCRYPTION_KEY and GENERIC_TIMEZONE
docker compose up -d
open http://localhost:5678        # or visit it in your browser
```

Upgrading an existing 2.x instance – follow [`UPGRADE-CHECKLIST.md`](UPGRADE-CHECKLIST.md).

## How it works

- [`docker-compose.yml`](docker-compose.yml) runs the official `n8nio/n8n` image **pinned to an exact version** (never `latest`/`stable` in production), stores data in a named volume, and reads secrets from `.env`.
- `N8N_ENCRYPTION_KEY` encrypts stored credentials. Keep it in a password manager – without it, a restored backup can't decrypt your credentials.
- To move to a newer v3 release, change the tag, `docker compose pull && docker compose up -d`.

## ⚠️ Notes

- Run the **Migration Report** (Settings → Migration Report, available from 2.39) before upgrading and fix what it flags. The n8n MCP server can read that report and help migrate workflows from an MCP client such as Claude – MCP access must be enabled per workflow.
- n8n Cloud does **not** auto-upgrade you to v3; change the version yourself.
- Pin your 2.x tag now if you auto-update containers and aren't ready.

## Links

- Release announcement: <https://community.n8n.io/t/n8n-version-3-is-now-stable/333164>
- Breaking changes: <https://docs.n8n.io/changelog/v30-breaking-changes>
- Migration tool: <https://docs.n8n.io/changelog/v30-migration-tool>
- Release notes: <https://docs.n8n.io/changelog/release-notes>
- Docker install docs: <https://docs.n8n.io/hosting/installation/docker/>
- Image tags: <https://hub.docker.com/r/n8nio/n8n/tags>
