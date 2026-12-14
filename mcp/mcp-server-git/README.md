# MCP Git server (reference)

> The reference `mcp-server-git` gives an AI assistant tools to read and change a Git repository – status, diff, log, add, commit, branch, checkout, merge.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 💻 Tech | Beta (early development) | Free | 10 min |

## Why use it

It's the simplest way to let Claude Desktop, Claude Code, VS Code or any MCP client work with a repository through typed Git tools instead of raw shell access: review a diff, summarise the last week's commits, stage and commit a fix, create a branch for a ticket.

Use case (💻): a developer asks the assistant "summarise everything merged since Monday and draft the changelog" – the assistant calls `git_log` with a date range and `git_diff` on the range, without needing a shell.

## Requirements

- [`uv`](https://docs.astral.sh/uv/) (for `uvx`) **or** Python 3.10+ with `pip`
- Git
- An MCP client (Claude Desktop, Claude Code, VS Code, Crush, …)
- No API keys

## Run it

Check that the pinned version starts:

```bash
uvx mcp-server-git==2026.12.11 --help
```

Then copy one of the configs in this folder into your client, replacing the repository path:

| File | Client |
|---|---|
| [`claude_desktop_config.json`](claude_desktop_config.json) | Claude Desktop (merge the `mcpServers` block into your existing config) |
| [`.mcp.json`](.mcp.json) | Claude Code / other clients that read a project `.mcp.json` |

Both configs **pin the version** and **set `--repository`**.

## How it works

- Every tool takes a `repo_path`. **Without `--repository` the server can read and write any Git repository the process can reach.** `--repository` is the only confinement it offers; it admits the whole enclosing repository (the server walks up to the repo root).
- With `--repository` set, the server tells the model the exact root path to use, so prompts don't need to mention paths.
- Pinning (`mcp-server-git==2026.12.11`) stops `uvx` from silently picking up an unexpected release.

## ⚠️ Notes

- **Upgrade to 2026.12.5 or later.** The servers release of 5 Dec 2026 (`v2.7.0`) shipped many security advisories for `mcp-server-git` (several critical, including a `--repository` bypass). Earlier versions remain affected. Restart your client after upgrading – `uvx`/`npx` may keep a cached copy.
- **The repository is trusted.** Current releases follow Git's own security model: a repository's hooks, filters and config **run**, exactly as with `git` itself. Only point the server at repositories you'd run `git` in yourself – never at a `.git` directory someone else gave you.
- **Don't combine with a filesystem server that can write into `.git`** – an agent could then change the config the git server executes.
- The Docker image sets `safe.directory '*'`, which turns Git's ownership check off.

## Links

- Package & README: <https://pypi.org/project/mcp-server-git/>
- Source: <https://github.com/modelcontextprotocol/servers/tree/main/src/git>
- Release notes & advisories: <https://github.com/modelcontextprotocol/servers/releases>
- Security advisories: <https://github.com/modelcontextprotocol/servers/security/advisories>
