"""Send open code scanning alerts to GitHub's agentic autofix, in batches of up to 25.

Standard library only. Lists what it would send by default; add --apply to queue sessions.
"""

import argparse
import json
import os
import urllib.parse
import urllib.request

# For GHE.com with data residency, set this to your own API host.
API = os.environ.get("GITHUB_API_URL", "https://api.github.com")
MAX_ALERTS_PER_SESSION = 25  # limit of the endpoint


def call(method: str, path: str, payload: dict | None = None) -> tuple[int, object]:
    request = urllib.request.Request(
        API + path,
        method=method,
        data=json.dumps(payload).encode() if payload else None,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2026-03-10",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        text = response.read()
        return response.status, json.loads(text) if text else None


def open_alerts(repo: str, severity: str) -> list[dict]:
    alerts, page = [], 1
    while True:
        query = urllib.parse.urlencode(
            {"state": "open", "severity": severity, "per_page": 100, "page": page}
        )
        _, batch = call("GET", f"/repos/{repo}/code-scanning/alerts?{query}")
        alerts += batch
        if len(batch) < 100:
            return alerts
        page += 1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", help="owner/name")
    parser.add_argument("--severity", default="critical", help="critical, high, medium, low, ...")
    parser.add_argument("--rule", help="only this rule id, e.g. py/sql-injection")
    parser.add_argument("--max-sessions", type=int, default=1, help="cap on sessions started")
    parser.add_argument("--apply", action="store_true", help="queue the sessions")
    args = parser.parse_args()

    alerts = open_alerts(args.repo, args.severity)
    if args.rule:
        alerts = [a for a in alerts if a["rule"]["id"] == args.rule]
    # Grouping by rule keeps similar fixes together, which makes the result easier to review.
    alerts.sort(key=lambda a: (a["rule"]["id"], a["number"]))
    for alert in alerts:
        print(f"#{alert['number']:<6} {alert['rule']['id']:<32} {alert['html_url']}")

    batches = [
        alerts[i : i + MAX_ALERTS_PER_SESSION] for i in range(0, len(alerts), MAX_ALERTS_PER_SESSION)
    ][: args.max_sessions]
    print(f"{len(alerts)} open alert(s); {len(batches)} session(s) selected")

    for batch in batches:
        numbers = [a["number"] for a in batch]
        if not args.apply:
            print(f"dry run, would send: {numbers}")
            continue
        status, _ = call("POST", f"/repos/{args.repo}/code-scanning/agentic-autofixes", {"alert_numbers": numbers})
        print(f"HTTP {status} (202 = queued): {numbers}")


if __name__ == "__main__":
    main()
