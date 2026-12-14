# Crush

> Crush is an open-source terminal coding agent from Charm that works with many model providers, MCP servers and LSPs – and can run interactive programs in a real terminal docked above its editor.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 💻 Tech | Production-ready (v1.0) | Free (bring your own model key) | 10 min |

## Why use it

Crush is a good fit when a team wants one terminal agent that isn't tied to a single model vendor: pick Anthropic, OpenAI, Gemini, Bedrock, Vertex, OpenRouter, a local OpenAI-compatible server and more, switch with `ctrl+l`, and share one project config.

Use case (💻): a small platform team commits a `crushrc` to each repository with the same permissions and MCP servers, so everyone's agent can read code, run tests in the docked terminal and query Git history – but must ask before running `bash`.

Notable in 1.0: interactive terminal programs (test watchers, REPLs, `htop`) run docked above the editor; context compaction keeps the most recent messages verbatim; plans are saved to `.crush/plans/`; and the plain-text `crushrc` is the main config format (JSON config is deprecated).

## Requirements

- One install method: Homebrew, npm, Go, winget, scoop, apt/yum, Nix…
- A model API key, e.g. `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` (Crush reads these from the environment)
- Optional: [`uv`](https://docs.astral.sh/uv/) for the Git MCP server used in the example

## Run it

```bash
# install (pick one)
brew install charmbracelet/tap/crush
npm install -g @charmland/crush@1.0.0

# use the example project config
cp crushrc /path/to/your/repo/.crushrc
cp git-mcp.sh /path/to/your/repo/ && chmod +x /path/to/your/repo/git-mcp.sh

cd /path/to/your/repo
export ANTHROPIC_API_KEY=...
crush
```

## How it works

- [`crushrc`](crushrc) – project config, one command per line:
  - Lines 1–2 summarise the conversation when the context is 90% full and keep the last 40k tokens verbatim.
  - Line 3 stops Crush writing plan files into `.crush/plans/` for this repo.
  - Line 4 (`permissions allow …`) lets read-only tools and read-only Git MCP tools run without prompts.
  - Line 5 (`permissions deny bash`) makes Crush refuse the shell tool outright – remove it if you'd rather be asked each time.
  - Line 6 (`mcp add git …`) registers the [reference Git MCP server](../../mcp/mcp-server-git/) via a small wrapper script.
- [`git-mcp.sh`](git-mcp.sh) – starts a **pinned** `mcp-server-git` confined to the current repository with `--repository`. A wrapper keeps the `mcp add` line to a single argument.
- Crush looks for `./.crushrc` or `./crushrc` first, then `~/.config/crush/crushrc`.

MCP tool names follow `mcp_<server>_<tool>`, as in the official README's `mcp_context7_get-library-doc` example.

## ⚠️ Notes

- `--yolo` (or `option default-mode yolo`) skips **all** permission prompts. Don't use it on a machine with production credentials.
- Keys come from environment variables; don't write them into `crushrc` – use `$VAR` or a secret manager command as in the official examples.
- See the Git server entry for its trust model: repository hooks and config run.

## Links

- Repository & README: <https://github.com/charmbracelet/crush>
- v1.0.0 release notes: <https://github.com/charmbracelet/crush/releases/tag/v1.0.0>
- Docs: <https://crush.charm.land>
