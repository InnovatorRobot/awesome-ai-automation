---
name: triage-incident
description: Triage a production alert for one service - check recent deploys, set a severity, and draft the first status update. Use when someone reports an outage, errors or slowness.
---

# Triage an incident

1. Identify the affected service. If it isn't stated, ask; don't guess.
2. Call `recent_deploys` for that service with `within_minutes: 120`.
3. Pick a severity from [references/severity.md](references/severity.md) and quote the row you used.
4. If a deploy landed shortly before the problem started, name it as the **leading hypothesis**, not the cause, and suggest a rollback for a human to approve.
5. Draft a status update of at most three sentences: impact, what is being checked, time of the next update.

Never roll back, restart or page anyone yourself.
