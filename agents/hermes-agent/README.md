# Hermes Agent

> Nous Research's open-source desktop and terminal agent: computer use in batches of up to 16 actions, named SSH machines, per-tool allow/ask/deny rules and a Python plugin SDK.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 🏪 Small business · 💻 Tech | Production-ready (plugin SDK in beta) | Free (open source, MIT; bring your own model) | 15 min |

## Why use it

Hermes works with whichever model provider you choose and runs on macOS, Windows and Linux. Version 1.1 makes it practical for repetitive office work and small ops jobs:

- **Batched computer use** – the agent plans up to 16 clicks and keystrokes, runs them, then looks at the result instead of asking the model before every input. Nous measured three office tasks going from 191 to 159 seconds and from $1.22 to $0.99.
- **Named machines** – `hermes machines add` saves an SSH machine by name so one chat can run commands and edit files on it.
- **Tool rules** – set allow, ask or deny for any tool.
- **Plugin SDK (beta)** – the `hermes_sdk` Python package turns an ordinary function into a tool, with offline testing through `TestHost`.

Use case (🏪): every Monday the agent opens the bookkeeping web app, exports last week's sales report and files it in a shared folder – a job with no API that used to take a person 20 minutes. Use case (💻): an on-call engineer asks Hermes to check disk usage and restart a service on a named staging box, with shell commands set to **ask**.

## Requirements

- macOS (Apple silicon for scripted computer use), Windows (64-bit Intel/AMD) or 64-bit Linux
- An API key for the model provider you pick
- Optional: SSH access to the machines you want it to manage

## Run it

1. Install the desktop app (DMG, MSIX or AppImage) or the CLI from the [documentation](https://hermes-agent.nousresearch.com/docs/).
2. Tighten defaults before you connect anything:

   ```bash
   hermes plugins auto-update off          # plugins update daily unless you opt out
   hermes config set lsp.enabled true      # only if you want language servers back (off in 1.1)
   ```

3. Set shell, file-write and browser tools to **ask** in the tool settings, and leave read-only tools on **allow**.
4. Add a machine by name and test a harmless command from chat (for example "show free disk space on staging"):

   ```bash
   hermes machines add staging deploy@staging.internal
   ```

5. Record a repetitive desktop task once, watch a batched run, then schedule it.

## How it works

Hermes plans actions with your model, runs tools locally or over SSH, and keeps the context compact in the background so long sessions stay responsive. Plugins can add tools, hooks, commands, chat platforms and model providers; each plugin gets its own per-profile settings and storage.

## ⚠️ Notes

- **Breaking changes in 1.1:** language servers are off by default; skills.sh and ClawHub are gone as skill sources; terminal commands no longer see Hermes, plugin or MCP-header secrets (allow a variable with `terminal.env_passthrough`); `hermes proxy` clients must send the token it prints; Docker no longer mounts your home folder; remote relay addresses must use `wss://`; Photon needs Node 24+.
- Revoked skills now stop loading even with `--force`. If you ever ran a revoked skill, change passwords and API keys from a clean device.
- A machine you add can be driven by the agent. Add only machines it should touch and keep shell commands on **ask**.
- Computer use clicks real buttons. Keep a person in the loop for anything that sends, pays or deletes.

## Links

- Release notes (v1.1.0): <https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.0>
- Source: <https://github.com/NousResearch/hermes-agent>
- Plugin SDK guide: <https://hermes-agent.nousresearch.com/docs/developer-guide/plugins/sdk-guide>
