# AI Automation Reference

A hands-on reference for **automating real work with AI** — agents, MCP, developer workflows, business tools, lab automation and more.

Every entry explains **what a tool does, when to use it, and how to get it running**, with a small, runnable example. Entries range from one-command setups to full code.

## Contents

| Section | What you'll find |
|---|---|
| [🤖 Agents](agents/) | Agent frameworks, SDKs and multi-agent patterns |
| [🔌 MCP](mcp/) | Model Context Protocol servers, clients and integrations |
| [🛠️ Dev Workflows](dev-workflows/) | Jira ↔ GitHub, CI/CD, GitHub Actions, chat bots, n8n |
| [📊 Business Automation](business-automation/) | Email, documents, spreadsheets, CRM |
| [🧬 Science & Lab](science-lab/) | Bioinformatics pipelines, lab robotics, AI for biology |
| [☁️ Data & DevOps](data-devops/) | Data pipelines, infrastructure, monitoring |
| [🧪 Projects](projects/) | End-to-end mini projects that combine several tools (~30 min each) |

Each section has its own index with every entry, its level and a one-line summary.

## Who it's for

Entries focus on automation that pays off for three kinds of teams, and each one is tagged with who it fits best:

| Tag | Typical use cases |
|---|---|
| 🏪 Small business | Email & inbox triage, invoicing, CRM, scheduling, customer support, reporting — with little or no engineering staff |
| 🧬 Biotech | Bioinformatics pipelines, lab robotics & LIMS, literature and data review, compliance documentation |
| 💻 Tech company | Dev workflows (Jira ↔ GitHub, CI/CD), agents & MCP, internal tools, DevOps and incident handling |

## Levels

| Badge | Meaning |
|---|---|
| 🟢 Beginner | A command or a config file, no coding needed |
| 🟡 Intermediate | Some scripting, API keys, small configs |
| 🔴 Advanced | Real code, multiple services, custom logic |

Each entry also notes **maturity** (experimental / beta / production-ready), **cost** (free / freemium / paid) and rough **setup time**, plus a ⚠️ note when there's a security or reliability concern worth knowing.

## Using an example

```bash
git clone https://github.com/InnovatorRobot/awesome-ai-automation.git
cd awesome-ai-automation/<section>/<entry>
cat README.md   # requirements and run steps are at the top
```

Examples read API keys from environment variables. Copy [`.env.example`](.env.example) to `.env` and fill in only what the example needs. **Never commit real secrets.**

## Contributing

Spotted a broken example, an outdated API, or a tool that belongs here? See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code examples are released under the [MIT License](LICENSE). Linked tools and products belong to their respective owners.
