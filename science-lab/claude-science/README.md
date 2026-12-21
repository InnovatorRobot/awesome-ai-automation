# Claude Science

> Claude Science is a research mode inside Claude that searches scientific databases, runs long analyses on your own computing cluster and produces figures together with the code that made them.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 🧬 Biotech | Beta | Included in paid Claude plans | 10 min (longer with a cluster) |

## Why use it

Research work is spread across database websites, notebooks and cluster jobs. Claude Science brings them into one conversation, and each figure keeps its code, so a colleague can check or repeat it.

Use case (🧬): a scientist asks for public expression datasets on a target, has Claude run a differential-expression analysis on the lab's cluster, checks progress from a phone and shares the finished work with the team.

## Requirements

- A paid Claude plan (Pro, Max, Ultra, Team or Enterprise)
- On Team and Enterprise, an owner enables it first in the organization settings
- Optional: a lab machine or cluster you're allowed to connect

## Run it

1. Turn it on at <https://claude.ai/science>. On Team and Enterprise, an owner does this first at <https://claude.ai/admin-settings/claude-science>.
2. Add the life-sciences plugins for connectors such as PubMed, UniProt and GEO.
3. Start with a question you already know the answer to, for example: *"Find GEO datasets comparing treated and untreated MCF-7 cells, list sample counts and platforms, and link each accession."*
4. Check the answer, then connect your own compute if you need longer or GPU analyses.

## How it works

Claude plans the analysis, queries the connected databases and runs code. Jobs can run for hours on a cluster you've connected, and results are available from any computer or the mobile app. On Team and Enterprise, work can be shared so a colleague can continue it.

## ⚠️ Notes

- **Coming from the standalone app?** Work saved there stays on that computer and isn't moved automatically. Start the move from that computer at <https://claude.ai/move-claude-science>, and set up connected clusters again.
- Check accession numbers, citations and statistics against the source before they go into a report.
- Get approval from IT and data governance before connecting a cluster or using unpublished, patient or regulated data.

## Links

- Announcement and set-up: <https://claude.com/resources/articles/claude-science-easier-to-use-and-share>
- Background: <https://www.anthropic.com/news/claude-science-ai-workbench>
