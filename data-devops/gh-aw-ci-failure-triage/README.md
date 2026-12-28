# GitHub Agentic Workflows: CI failure triage

> GitHub Agentic Workflows (`gh aw`) run an AI agent on a schedule inside GitHub Actions, with read-only permissions and every write going through capped "safe outputs". This entry uses the pattern behind GitHub's own Auditor workflow to triage failed CI runs every hour.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🔴 Advanced | 💻 Tech | Beta (technical preview) | Free extension; Actions minutes plus model usage (Copilot, Claude, Codex) | 30 min |

## Why use it

Failed CI runs pile up quietly: someone has to open the logs, decide whether it's a real bug, a flaky test or an expired secret, and tell the right person. GitHub's gh-aw team runs an **Auditor** workflow on its own repository that does this every hour – collects newly failed agentic runs within a fixed budget, clusters them and opens at most one draft pull request with a fix. The same shape works for ordinary CI.

Use case (💻): every hour, the newest unexplained failure on `main` becomes one issue with the failing step, the relevant log lines, the likely cause and a next step – and nothing is filed twice.

## Requirements

- GitHub CLI 2.0+ with `gh auth login --scopes repo,workflow`
- The extension: `gh extension install github/gh-aw`
- A secret for the engine: `ANTHROPIC_API_KEY` for `engine: claude` (or `COPILOT_GITHUB_TOKEN` for the default Copilot engine, `OPENAI_API_KEY` for Codex)
- Python 3.11+ and `pyyaml` (pinned in [`requirements.txt`](requirements.txt)) for the offline check

## Run it

```bash
# 1. Check the frontmatter offline
pip install -r requirements.txt
python check_frontmatter.py               # ✓ read-only agent, writes limited to safe-outputs

# 2. Install into your repository
cp ci-failure-triage.md /path/to/repo/.github/workflows/
cd /path/to/repo
gh secret set ANTHROPIC_API_KEY < key.txt
gh aw compile                             # writes the .lock.yml that Actions runs
git add .github/workflows && git commit -m "Add CI failure triage workflow" && git push

# 3. Try it now instead of waiting an hour
gh aw run ci-failure-triage
gh aw status
```

## How it works

- [`ci-failure-triage.md`](ci-failure-triage.md) is a Markdown file: YAML frontmatter for triggers, permissions, tools and outputs, then plain-language instructions.
- `gh aw compile` turns it into a normal GitHub Actions workflow (`.lock.yml`). Commit both files.
- The agent job gets only `read` permissions. It can create issues only through `safe-outputs.create-issue`, which here allows **one** issue per run with a fixed title prefix and labels.
- [`check_frontmatter.py`](check_frontmatter.py) fails if the agent is given direct write permissions or a high issue cap – useful as a review step before compiling.

GitHub's Auditor goes further: a first job collects failures with `gh aw health` and `gh aw logs` and passes a manifest to the agent, which runs only when there's something new, deduplicates against open PRs by fingerprint and opens a single draft PR (`safe-outputs.create-pull-request` with `draft: true` and `max: 1`).

## ⚠️ Notes

- **Breaking changes in gh-aw 1.5.0:** `allowed-branches: ["*"]` now rejects branch names containing `/`, and the extension enforces `gh_aw_version` ranges. Since 1.4.15, OpenTelemetry exports follow the current GenAI conventions by default.
- Logs can contain text written by anyone who can open a pull request. The prompt treats logs as data, and the read-only permissions limit the damage if it doesn't.
- Hourly runs cost model usage even when nothing failed. Set a budget or switch to `workflow_run` triggers on busy repositories.
- Check the toolset names against the gh-aw tools reference for your version.

## Links

- Quick start: <https://github.github.io/gh-aw/setup/quick-start/>
- Safe outputs: <https://github.github.io/gh-aw/reference/safe-outputs/>
- Engines: <https://github.github.io/gh-aw/reference/engines/>
- The Auditor workflow: <https://github.github.io/gh-aw/blog/2026-12-24-agent-of-the-day/> · [source](https://github.com/github/gh-aw/blob/main/.github/workflows/auditor.md)
- Release notes (1.5.x): <https://github.github.io/gh-aw/blog/2026-12-21-weekly-update/>
