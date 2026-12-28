"""Check the workflow's YAML frontmatter offline before copying it into a repo.

Usage: python check_frontmatter.py [ci-failure-triage.md]
"""

import sys

import yaml

REQUIRED = ["on", "permissions", "safe-outputs"]
WRITE_SCOPES = {"write"}


def main(path: str) -> int:
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        print("No frontmatter found.")
        return 1
    frontmatter = yaml.safe_load(text.split("---\n", 2)[1])
    # YAML 1.1 reads a bare `on:` key as the boolean True, as GitHub Actions files do.
    if True in frontmatter:
        frontmatter["on"] = frontmatter.pop(True)

    problems = [f"missing `{key}`" for key in REQUIRED if key not in frontmatter]
    # The agent job should only read; writes belong in safe-outputs.
    for scope, level in (frontmatter.get("permissions") or {}).items():
        if level in WRITE_SCOPES:
            problems.append(f"permission `{scope}: write` gives the agent direct write access")
    issue = (frontmatter.get("safe-outputs") or {}).get("create-issue") or {}
    if issue and issue.get("max", 1) > 3:
        problems.append("create-issue max is above 3; one bad run could flood the tracker")

    for p in problems:
        print("✗", p)
    if not problems:
        print(f"✓ {path}: read-only agent, writes limited to safe-outputs")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "ci-failure-triage.md"))
