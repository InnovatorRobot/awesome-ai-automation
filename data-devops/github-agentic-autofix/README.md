# GitHub agentic autofix API

> A REST endpoint that hands up to 25 code scanning alerts to a GitHub Copilot autofix session, so a security backlog can be worked through from a script.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 💻 Tech | Production-ready | Paid (GitHub Code Security / Advanced Security) | 15 min |

## Why use it

Code scanning finds problems faster than most teams fix them. Agentic autofix lets an agent work on several related alerts in one session, and the endpoint makes that scriptable: by severity, by rule, or on a schedule.

Use case (💻): a platform team clears old SQL-injection alerts one rule at a time. Each run queues one session, and an engineer reviews the result before the next.

## Requirements

- Python 3.10+ (standard library only)
- GitHub Enterprise Cloud with GitHub Code Security or GitHub Advanced Security, and agentic autofix enabled for the repository. Not available on GitHub Enterprise Server.
- `GITHUB_TOKEN` from an account with write access and permission to manage code scanning alerts
- Optional: `GITHUB_API_URL` if your enterprise uses a data-residency host

## Run it

```bash
export GITHUB_TOKEN=...        # see ../../.env.example

# Dry run: list the alerts and the batch that would be sent
python queue_autofix.py OWNER/REPO --severity critical

# Queue one session for a single rule
python queue_autofix.py OWNER/REPO --severity high --rule py/sql-injection --apply
```

## How it works

1. [`queue_autofix.py`](queue_autofix.py) lists open alerts for the chosen severity with `GET /repos/{owner}/{repo}/code-scanning/alerts`.
2. It sorts them by rule, so similar fixes land in the same session, and splits them into batches of 25 – the endpoint's limit.
3. With `--apply` it sends `{"alert_numbers": [...]}` to `POST /repos/{owner}/{repo}/code-scanning/agentic-autofixes`. A `202` means the session is **queued**, not that anything is fixed.

## ⚠️ Notes

- **Review and test every fix.** A patch can silence the alert without removing the vulnerability, or change behaviour.
- `--max-sessions` defaults to 1. Raise it only when someone has time to review the results.
- The script doesn't know which alerts already have a session. Check before running it again with the same filters.
- The example was tested against a mock server built from the documented request, not a live enterprise. Start with a dry run and one rule.

## Links

- Announcement: <https://blog.github.com/changelog/2026-12-16-assign-code-scanning-alerts-to-agentic-autofix-with-github-rest-api/>
- REST API – code scanning: <https://docs.github.com/en/rest/code-scanning/code-scanning>
- Managing access to agentic autofix: <https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/managing-access-to-agentic-autofix-for-code-scanning>
