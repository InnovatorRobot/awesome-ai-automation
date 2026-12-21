# GitHub pull request artifacts

> Pull request artifacts attach Markdown or HTML reports – test results, screenshots, analysis – to a pull request in their own **Artifacts** tab, tied to a specific commit.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 💻 Tech | Beta (public preview) | Free on GitHub.com | 15 min |

## Why use it

Bots usually report through PR comments, which pile up and bury the human discussion. An artifact is updated **in place** under one name, keeps its version history, and says which commit it describes. That makes it a good home for evidence from CI jobs and coding agents.

Use case (💻): every pull request gets a `test-report` artifact listing failed tests and their messages. Reviewers read it in the PR instead of digging through CI logs.

## Requirements

- Python 3.10+ (standard library only)
- A GitHub.com repository
- `GITHUB_TOKEN` with **Pull requests: write**; inside GitHub Actions the built-in token is enough
- To see the tab: profile picture → **Feature preview** → **Pull Request Artifacts** → **Enable** (per user)

## Run it

Preview the report locally; nothing is sent:

```bash
python publish_test_report.py sample-junit.xml --commit "$(git rev-parse HEAD)"
```

Attach it to a pull request:

```bash
export GITHUB_TOKEN=...        # see ../../.env.example
python publish_test_report.py junit.xml --repo OWNER/REPO --pr 123 \
  --commit FULL_COMMIT_SHA --publish
```

For every pull request: copy [`pr-test-report.yml`](pr-test-report.yml) to `.github/workflows/` and the script to `.github/scripts/`.

By hand, the GitHub CLI extension does the same:

```bash
gh extension install github/gh-pr-artifact
gh pr-artifact publish 123 -R OWNER/REPO --name verification-report --body-file report.md
```

## How it works

1. [`publish_test_report.py`](publish_test_report.py) reads any JUnit XML file (pytest, Jest, Maven and most test runners can write one) and builds a short Markdown report.
2. It calls `PUT /repos/{owner}/{repo}/pulls/{number}/artifacts/{name}`. The first call creates the artifact; later calls with the same name update it.
3. `commit_oid` ties the report to the tested commit. The workflow checks out that same commit, so the two always match.

## ⚠️ Notes

- Public preview: endpoints and limits can change.
- Pull requests from forks get a read-only token, so the workflow skips publishing for them. Don't work around this with `pull_request_target`, which would run untrusted code with a write token.
- Test names and messages come from the code under review. The script escapes table and HTML characters; do the same for anything else you add.
- Check the commit shown on an artifact before you rely on it – it may describe an older push.

## Links

- Announcement: <https://blog.github.com/changelog/2026-12-15-pull-request-artifacts-public-preview/>
- How-to: <https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/adding-artifacts-to-a-pull-request>
- REST API: <https://docs.github.com/en/rest/pulls/artifacts>
- CLI extension: <https://github.com/github/gh-pr-artifact>
