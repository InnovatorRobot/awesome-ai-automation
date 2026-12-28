# Codex CLI: effort-aware `exec` and `review`

> Codex CLI 0.180 lets scripts set reasoning effort, sandbox, web search and service tier per run of `codex exec` and `codex review` – so routine jobs stay cheap and only big changes get deep reasoning.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 💻 Tech | Production-ready | Free CLI; uses a ChatGPT plan or OpenAI API credits | 10 min |

## Why use it

Running the same high-effort model on a one-line fix and on a 40-file refactor wastes money and time. With per-run flags a script can choose effort from the size of the job, keep the agent read-only, and switch web search off – all without touching shared config.

Use case (💻): a pre-merge script reviews small branches at `low` effort in seconds and large ones at `high`; a release script drafts notes from the commit log with no write access to the repository.

## Requirements

- Node 20+ and Git
- `@openai/codex` pinned in [`package.json`](package.json)
- Signed in with `codex login`, or an OpenAI API key as described in the Codex docs (`OPENAI_API_KEY`)

## Run it

```bash
npm install                   # installs the pinned Codex CLI locally
npx codex login               # once

./ai-review.sh main           # review this branch against main, effort chosen by diff size
./release-notes.sh            # draft release-notes.md from commits since the last tag
```

## How it works

- [`ai-review.sh`](ai-review.sh) counts changed files with `git diff --name-only`, maps the count to `low`, `medium` or `high`, and runs `codex review --base <branch> --effort <level>` with custom review instructions.
- [`release-notes.sh`](release-notes.sh) runs `codex exec` with `--sandbox read-only`, `--web-search disabled`, `--effort low` and `--output-last-message`, so the only output is the Markdown file.
- Other per-run flags in 0.180: `--service-tier`, `--approvals-reviewer`, `--verbosity` and `--reasoning-summary`. Codex can also follow long-running MCP tasks to completion and show progress in `codex exec`.

## ⚠️ Notes

- **Behaviour change:** eligible `workspace-write` sessions now default to automatic approval review, unless you or a managed policy choose a reviewer explicitly. Set `--sandbox read-only` for anything that only reads, as these scripts do.
- Commit messages and diffs are untrusted input to the model. Keep scripts like these read-only and review what they produce.
- 0.180 also fixes `/export` silently dropping messages when history was only partly loaded.

## Links

- Changelog: <https://learn.chatgpt.com/docs/changelog>
- Source and releases: <https://github.com/openai/codex/releases>
- Codex docs: <https://developers.openai.com/codex>
