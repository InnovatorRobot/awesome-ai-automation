# Claude Tag in Slack

> Claude Tag puts Claude into Slack threads and channels: tag @Claude on a request, or let it monitor a channel to triage, investigate and finish work using your connected tools.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 💻 Tech · 🏪 Small business | Production-ready | Claude Team/Enterprise; channel work billed by usage | 20 min |

## Why use it

Incidents and requests already arrive in Slack. Claude Tag lets the agent work there too: in an on-call channel it can read the alert, check logs or dashboards through connectors, summarise what changed and propose next steps – in the thread, where the team already is.

- 💻 **Tech:** add Claude to `#incidents`; when an alert lands, tag @Claude to correlate it with recent deploys and draft the status update.
- 🏪 **Small business:** add Claude to `#customer-requests` so it drafts answers from your docs and flags anything that needs the owner.

## Requirements

- Claude **Team** or **Enterprise** plan and a workspace Owner to set it up
- Not available for organisations using zero data retention, customer-managed keys or the HIPAA configuration
- Connectors for the systems it should read (issue tracker, monitoring, docs)

## Run it

1. An Owner opens the Claude Tag admin settings, pairs the Slack workspace and **sets a spend limit**.
2. Choose which channels may use which connectors.
3. Start with one busy triage or on-call channel: add Claude and tag it on the next request.
4. To stop Claude joining untagged conversations, set the channel to *Only when @-mentioned*.

## How it works

There's no per-seat charge for adding Claude to Slack; work in channels and group DMs is billed by usage under the spend limit. One-to-one DMs from a connected account use that person's seat. On Enterprise, delegated administration and a Claude Tag API are in beta.

Agents in Claude Tag can use **Workload Authorization Grants** – an open, OAuth-based standard (IETF draft) that gives each agent its own short-lived, scoped, traceable credential instead of a shared API key. If you run MCP servers, accepting WAGs lets you see exactly which agent made each call.

## ⚠️ Notes

- Scope connectors per channel: a public channel shouldn't be able to reach production systems.
- Agents read message content: treat channel text (including alerts from external systems) as untrusted input and keep approval steps for anything that changes production.

## Links

- GA announcement: <https://claude.com/resources/articles/claude-tag-generally-available-in-slack>
- Help Center: <https://support.claude.com/en/articles/15594475-what-is-claude-tag>
- Workload Authorization Grant: <https://claude.com/resources/articles/workload-authorization-grant>
- WAG IETF draft: <https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/>
