# Clarify + Yoodli deal rehearsal

> Clarify's CRM agent, Rep, connects to Yoodli's MCP server and builds a role-play of an upcoming sales conversation from the deal's CRM record and recent calls, so a seller can practise against an AI buyer first.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 🏪 Small business | Production-ready | Requires Clarify and Yoodli plans (no extra fee published) | 15 min |

## Why use it

Small sales teams rarely have time for proper call prep or coaching. Here the CRM already knows the deal – who the buyer is, what was said on the last call, which objections came up – so the practice session is built from real context rather than a generic script.

Use case (🏪): the day before a renewal call with a price-sensitive customer, the owner asks Rep for a rehearsal; Yoodli plays the customer, pushes back on price the way they did last time, and scores the answers.

## Requirements

- A Clarify workspace with Rep enabled
- A Yoodli account (existing Yoodli customers get MCP access through their Customer Success Manager)

## Run it

1. Follow Clarify's setup page to connect Rep to Yoodli's MCP server: <https://www.clarify.ai/integrations/yoodli>.
2. Open a deal with at least one logged call.
3. Ask Rep:

   ```text
   Create a Yoodli role-play for my renewal call with Acme tomorrow. Use the
   objections from our last two calls and play their finance lead.
   ```

4. Rehearse in Yoodli, read the feedback, and run it once more.

## How it works

Rep reads the deal and its call history in Clarify, then calls Yoodli's MCP server to create the role-play scenario and persona. Bringing practice results back into Clarify is announced but not yet available.

## ⚠️ Notes

- Deal notes and call transcripts are sent to Yoodli. Check that your customer agreements allow it, and leave out deals under NDA.
- Role-play quality depends on how complete the CRM record is.

## Links

- Announcement (22 Dec 2026): <https://www.webull.com/news/16137654622110720>
- Clarify setup: <https://www.clarify.ai/integrations/yoodli>
- Yoodli MCP connection: <https://yoodli.ai/feature-announcements/introducing-mcp-connection-yoodli>
