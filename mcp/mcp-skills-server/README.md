# MCP server with skills (Python SDK)

> The MCP Python SDK lets a server ship *skills* – written instructions for doing a task well – alongside its tools, so every connected assistant follows the same procedure.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 💻 Tech · 🧬 Biotech | Beta (SDK API is provisional) | Free (open source) | 15 min |

## Why use it

A tool tells an assistant *what it can do*; a skill tells it *how your team does it*. Without skills, that know-how ends up copied into every user's prompt and goes stale. When the server ships it, updating one file updates everyone.

- 💻 **Tech:** an incident server offers `recent_deploys` plus a triage runbook, so the assistant checks deploys, uses your severity table and never rolls back on its own.
- 🧬 **Biotech:** a LIMS server ships the SOP for sample intake next to its lookup tools. For a full lab example, see the [lab protocol assistant](../../projects/lab-protocol-assistant/).

## Requirements

- Python 3.11+
- Packages pinned in `requirements.txt` (the `skills` extra adds the YAML parser)
- No API key

## Run it

```bash
pip install -r requirements.txt
python check_server.py      # starts the server, lists its skill, verifies files, calls the tool
```

Connect it to Claude Code:

```bash
claude mcp add incident-desk -- "$(which python)" "$PWD/server.py"
```

Then ask: *"Checkout is throwing errors for some customers – can you triage it?"*

## How it works

1. [`server.py`](server.py) passes `Skills(HERE / "skills")` as an extension. Every folder with a `SKILL.md` is published as `skill://<name>/SKILL.md`, together with its supporting files.
2. [`SKILL.md`](skills/triage-incident/SKILL.md) starts with YAML frontmatter. `name` must match the folder name, and `description` tells the assistant when to load the skill. An invalid skill stops the server from starting.
3. [`check_server.py`](check_server.py) acts as the client: `list_skills()` finds the skill and `read_file()` checks each file's size and SHA-256 digest before returning it.
4. Files are read once at startup, so restart the server after an edit.

## ⚠️ Notes

- **A verified digest is not a safety check.** It shows that the file is the one the server described, not that it's harmless. A skill from someone else's server is untrusted instructions: read it before you rely on it.
- The skills API may change in a 2.x minor release. Keep the version pinned.
- Client support varies. Claude and Claude Code load skills from MCP servers: on by default for Pro, Max and Ultra, controlled by an admin setting on Team and Enterprise. Other clients simply see the tools.
- SDK 2.4 needs Python 3.11+; on 3.10, pip installs an older release.

## Links

- Python SDK – skills guide: <https://py.sdk.modelcontextprotocol.io/advanced/skills/>
- Skills extension overview: <https://modelcontextprotocol.io/extensions/skills/overview>
- SDK 2.4.0 release notes: <https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0>
- Skills in Claude: <https://claude.com/changelog/skills-from-mcp-servers-are-generally-available>
