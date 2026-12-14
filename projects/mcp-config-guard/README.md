# MCP config guard

> Catch risky MCP server configs before they reach a developer's machine: a small scanner plus a GitHub Actions check that fails pull requests adding vulnerable, compromised or unpinned MCP servers.

| Level | Best for | Time | Tools used |
|---|---|---|---|
| 🟡 Intermediate | 💻 Tech | ~30 min | [MCP Git server](../../mcp/mcp-server-git/), [Crush](../../dev-workflows/crush/), GitHub Actions |

## What you'll build

Teams now commit MCP configs (`.mcp.json`, `crushrc`, wrapper scripts) next to their code so every developer's agent gets the same tools. That also means one pull request can quietly give every agent an outdated Git server, an unpinned `npx` package or a compromised release.

You'll add a check that runs on every pull request and reports:

| Severity | Finding |
|---|---|
| ❌ ERROR | A server pinned to a version with a known advisory (e.g. `mcp-server-git` before `2026.12.5`) |
| ❌ ERROR | A known-compromised release (e.g. `zotero-mcp-server` `0.18.1`) |
| ⚠️ WARN | A `uvx`/`npx` server without a version pin |
| ⚠️ WARN | `mcp-server-git` without `--repository` |
| ⚠️ WARN | An agent set to skip all permission prompts (Crush `yolo` mode) |

## Prerequisites

- Python 3.10+ (standard library only – nothing to install)
- A GitHub repository where you can add a workflow
- Optional: Crush or Claude Code, to use the safe configs afterwards

## Step by step

### 1. Run the scanner on the examples (5 min)

```bash
cd projects/mcp-config-guard
python mcp_guard.py examples/risky     # 2 errors, 3 warnings, exit code 1
python mcp_guard.py examples/safe      # clean, exit code 0
```

Compare [`examples/risky/.mcp.json`](examples/risky/.mcp.json) with [`examples/safe/.mcp.json`](examples/safe/.mcp.json): the safe one pins exact versions and confines the Git server with `--repository`.

### 2. Scan your own repository (5 min)

```bash
python mcp_guard.py /path/to/your/repo
python mcp_guard.py /path/to/your/repo --strict   # also fail on warnings
```

It looks at `.mcp.json`, `mcp.json`, `claude_desktop_config.json` and `settings.json` (`mcpServers` or `servers` blocks), `crushrc`/`.crushrc`, and `*.sh` wrapper scripts. Fix what it reports – usually by pinning to the versions in [`advisories.json`](advisories.json) or later.

### 3. Add the CI check (10 min)

In your repository:

```bash
mkdir -p tools/mcp-guard .github/workflows
cp mcp_guard.py advisories.json /path/to/your/repo/tools/mcp-guard/
cp mcp-guard.yml /path/to/your/repo/.github/workflows/mcp-guard.yml
```

Commit and open a pull request. The workflow ([`mcp-guard.yml`](mcp-guard.yml)) runs with read-only permissions and `persist-credentials: false`, and fails the PR on any ERROR. Add `--strict` to the `run:` line once your configs are clean.

### 4. Roll out safe configs (10 min)

- Claude Code / Claude Desktop: start from the pinned configs in the [MCP Git server entry](../../mcp/mcp-server-git/).
- Crush: start from the [Crush entry](../../dev-workflows/crush/) `crushrc` + `git-mcp.sh` (pinned, confined, shell tool denied).
- Re-run the scanner – it should report `0 error(s), 0 warning(s)`.

## How it works

- [`mcp_guard.py`](mcp_guard.py) finds config files, extracts each server's command line, and recognises runner commands (`uvx`, `npx`, `pipx`, `bunx`). It splits `pkg==1.2` (PyPI) and `pkg@1.2` / `@scope/pkg@1.2` (npm) into name and version and compares against [`advisories.json`](advisories.json).
- Versions are compared numerically (`2026.11.27` < `2026.12.5`).
- Exit code `1` on errors makes it usable in any CI system, not just GitHub Actions.

## Keeping it useful

- Add an entry to `advisories.json` whenever an MCP server you use publishes an advisory: `fixed_in` for "upgrade to at least", `bad_versions` for specific compromised releases.
- Watch the advisory pages of the servers you rely on, e.g. <https://github.com/modelcontextprotocol/servers/security/advisories>.
- The scanner checks configs, not the code you run – pinning a version you haven't reviewed is still trust. For untrusted repositories, run agents in a sandbox.
