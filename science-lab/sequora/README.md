# Sequora

> An open-source AI agent that annotates DNA, RNA and protein sequences: give it a sequence and a question, and it picks from 75 bioinformatics tools and returns claims with confidence and evidence.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 🧬 Biotech | Experimental (research code) | Free (MIT); about $0.10–0.25 of Claude API usage per analysis | 30 min + data download |

## Why use it

Annotating an unfamiliar sequence means running BLAST, domain searches, structure look-ups, variant and pathway databases, then reading the results together. Sequora, from a Stanford team, does that loop with the Claude Agent SDK and six MCP servers – sequence search, protein analysis, genome annotation, variant and regulation, pathways and disease, literature – and reports each claim with the evidence behind it. The authors used it to annotate proteins from *Candida auris*.

Use case (🧬): a discovery team gets 40 hits from a metagenomic screen. Instead of a week of manual look-ups, they batch-run Sequora overnight, sort the summaries by confidence and send only the interesting ones to a scientist.

## Requirements

- Linux x86-64 (macOS on Apple silicon for the minimal and standard installs)
- About 3 GB for the standard install, plus 11–13 GB for the local data lake
- API key: `ANTHROPIC_API_KEY`. Optional: `EBI_CONTACT_EMAIL` (needed for EBI job submissions), `NCBI_API_KEY`
- Python 3.10+ for [`batch_annotate.py`](batch_annotate.py) (standard library only)

## Run it

```bash
# Install Sequora (from its README)
curl -fsSL https://pixi.sh/install.sh | sh          # then open a new terminal
git clone https://github.com/am12/sequora-code.git
cd sequora-code
pixi install -e standard
pixi run -e standard sequora datalake download       # required tier, ~11 GB
pixi run -e standard sequora check

# One sequence
export ANTHROPIC_API_KEY=...
pixi run -e standard sequora analyze examples/candida_auris_KAK8443184.fasta \
    -q "What is this protein and what does it do?" -o result.json

# A folder of sequences, from inside the checkout
python /path/to/batch_annotate.py /path/to/sequences --dry-run   # check files, print commands
python /path/to/batch_annotate.py /path/to/sequences --out results
```

`--dry-run` works without an API key: it validates each FASTA file (one record per file) and prints the exact commands. The real run writes one JSON result per sequence plus `results/summary.csv`, and exits non-zero if any file was skipped or failed.

## How it works

Sequora's agent reads the question, chooses tools, runs them (locally against the data lake or through public services such as EBI, NCBI, UniProt, ESM Atlas, Foldseek and ColabFold), and writes a structured answer. [`batch_annotate.py`](batch_annotate.py) only wraps the documented `sequora analyze FILE -q QUESTION -o OUT` command, so it keeps working if the internals change. Set `SEQUORA_CMD` if you call Sequora differently.

## ⚠️ Notes

- **Sequences leave your machine.** The question and sequence go to the Claude API, and many tools send the sequence to public services. Don't run it on sequences you're not allowed to share.
- It's a new research codebase (one commit at release). Treat its output as a lead to confirm, not an annotation to publish.
- AlphaMissense data in the data lake is CC BY-NC-SA 4.0; other datasets keep their own terms.

## Links

- Source: <https://github.com/am12/sequora-code>
- Preprint: <https://www.biorxiv.org/content/10.64898/2026.12.18.774608v1>
