"""Turn a JUnit XML file into a Markdown report and attach it to a pull request.

Standard library only. Without --publish it prints the report and changes nothing.
"""

import argparse
import json
import os
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


def cell(text: str) -> str:
    """Make text safe inside a Markdown table cell."""
    return " ".join(text.split()).replace("|", "\\|").replace("<", "&lt;")[:200]


def build_report(junit_path: str, commit: str) -> str:
    cases = list(ET.parse(junit_path).getroot().iter("testcase"))
    failures = []
    skipped = 0
    for case in cases:
        problem = case.find("failure")
        if problem is None:
            problem = case.find("error")
        if problem is not None:
            name = f"{case.get('classname', '')}.{case.get('name', '')}"
            failures.append((name, problem.get("message") or ""))
        elif case.find("skipped") is not None:
            skipped += 1

    passed = len(cases) - len(failures) - skipped
    lines = [
        f"# Test report: {'❌ failing' if failures else '✅ passing'}",
        "",
        f"Commit `{commit}`: {passed} passed, {len(failures)} failed, {skipped} skipped.",
    ]
    if failures:
        lines += ["", "| Failed test | Message |", "|---|---|"]
        lines += [f"| {cell(name)} | {cell(message)} |" for name, message in failures]
    return "\n".join(lines) + "\n"


def publish(repo: str, pr: int, name: str, body: str, commit: str) -> dict:
    """Create the artifact, or update the one with the same name."""
    api = os.environ.get("GITHUB_API_URL", "https://api.github.com")
    url = f"{api}/repos/{repo}/pulls/{pr}/artifacts/{urllib.parse.quote(name)}"
    request = urllib.request.Request(
        url,
        method="PUT",
        data=json.dumps({"body": body, "commit_oid": commit}).encode(),
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2026-03-10",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("junit", help="path to a JUnit XML file")
    parser.add_argument("--commit", required=True, help="full SHA the tests ran on")
    parser.add_argument("--repo", help="owner/name")
    parser.add_argument("--pr", type=int, help="pull request number")
    parser.add_argument("--name", default="test-report")
    parser.add_argument("--publish", action="store_true", help="send the report to GitHub")
    args = parser.parse_args()
    if args.publish and not (args.repo and args.pr):
        parser.error("--publish needs --repo and --pr")

    report = build_report(args.junit, args.commit)
    print(report)
    if args.publish:
        artifact = publish(args.repo, args.pr, args.name, report, args.commit)
        print(f"Published artifact #{artifact['number']} ({artifact['name']})")


if __name__ == "__main__":
    main()
