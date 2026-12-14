# Gemini Agent for Workspace

> Gemini Agent runs multi-step tasks across Gmail, Drive, Sheets and connected tools in Google Workspace – and "minis" let you set up specialised agents, including team minis with their own Workspace account and email address.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 🏪 Small business · 💻 Tech | Beta (minis in preview, staged rollout) | Included in Workspace Business/Enterprise and the new Team plans | 15 min |

## Why use it

If a business already lives in Google Workspace, Gemini Agent works where the data already is. It keeps working in the cloud after you close the laptop, keeps memory between tasks, and stages changes for approval.

- 🏪 **Small business:** read a customer question in Gmail, look up the project timeline in Drive and draft a reply for you to approve; or collect quotes from several supplier email threads into a budget tracker in Sheets.
- 🏪 / 💻 **Team minis:** a shared "support inbox" mini with its own email address and Drive that only sees the files you give it – useful as a first-line triage agent.

## Requirements

- Google Workspace Business or Enterprise, or the new Team Standard / Team Premium plans (Team Standard offers a 30-day trial for up to five seats)
- A Workspace admin to set agent rules
- New customers get access first; existing customers receive it over the following weeks

## Run it

1. **Admin:** open the Gemini admin console at <https://gemini.admin.google.com> and set agent rules – which apps it may use and whether changes need approval.
2. Turn on approval gates for anything that sends email or edits shared files.
3. **User:** open Gemini in Workspace (web or mobile) and give it a goal, e.g. "Draft replies to this week's unanswered customer emails using the pricing sheet in Drive".
4. **Minis:** describe the mini in plain language ("handles inbound support email; may read the FAQ folder only"), then share only the files it needs.

## How it works

Each task runs in a short-lived cloud VM. Tool calls go through Google's agent gateway with policy checks, and admins can opt in to third-party models (Anthropic models available, others in preview) on the same platform.

## ⚠️ Notes

- Team minis are real Workspace identities: treat them like a new employee account – least-privilege sharing, audit logs, and offboarding when no longer used.
- Full pricing for the Team plans hadn't been published at launch; check your admin console.

## Links

- Google Cloud announcement: <https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent>
- Admin console: <https://gemini.admin.google.com>
