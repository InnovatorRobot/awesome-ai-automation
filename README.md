# AI Automation Digest

A weekly, curated list of the **10 most useful new AI & automation tools** — each with a short explanation and a **runnable example**, ordered from beginner to advanced.

Topics include:

- 🤖 **AI agents** & agent frameworks
- 🔌 **MCP** (Model Context Protocol) servers & integrations
- 🛠️ **Dev workflow automation** — Jira ↔ GitHub, CI/CD, GitHub Actions, Slack bots, n8n
- 📊 **Business automation** — email, docs, spreadsheets, CRM
- 🧬 **Science & lab automation** — bioinformatics pipelines, lab robotics, AI for biology
- ☁️ **Data, DevOps & infrastructure**

New issue every **Monday**.

## Repository layout

```
digests/
  YYYY-MM-DD/
    README.md              # the full digest for that week
    01-<slug>/             # one folder per item that has code
      README.md            # what it is + how to run
      ...code / config...
try-this-week/
  YYYY-MM-DD/              # a 30-minute hands-on mini project
archive.csv                # every item ever covered (searchable on GitHub)
templates/                 # templates used to write each digest
```

## How to use an example

```bash
git clone https://github.com/InnovatorRobot/ai-automation-digest.git
cd ai-automation-digest/digests/<week>/<item>
cat README.md   # follow the steps there
```

Each example lists its requirements (API keys, Python/Node version) at the top of its README. **Never commit real secrets** — examples read keys from environment variables or a local `.env` file (see `.env.example`).

## Every item includes

| Field | Meaning |
|---|---|
| Difficulty | Beginner / Intermediate / Advanced |
| Maturity | Experimental / Beta / Production-ready |
| Cost | Free / Freemium / Paid |
| Setup time | Rough time to get it running |
| ⚠️ Caution | Security or reliability notes, when relevant |

## Archive

Browse [`archive.csv`](archive.csv) — GitHub renders it as a searchable table of every item ever covered.

## Contributing

Found a mistake, a broken example, or a tool worth covering? See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code examples are released under the [MIT License](LICENSE). Linked tools and products belong to their respective owners.
