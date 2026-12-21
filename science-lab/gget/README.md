# gget

> gget queries genomic databases – Ensembl, UniProt, BLAST, the PDB, Open Targets and more – from the command line or Python, one line per question.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 🧬 Biotech | Production-ready | Free (open source) | 5 min |

## Why use it

Small look-ups eat research time: which Ensembl ID, what sequence, which drugs hit this target? gget replaces the browser tabs with commands you can put in a script, a pipeline or an assistant's toolbox.

Use case (🧬): before ordering constructs, a team checks its variant list against the reference sequence. A variant whose reference base doesn't match – often a typo, or coordinates from another transcript – is caught before it costs a synthesis order.

## Requirements

- Python 3.12+
- `gget` pinned in `requirements.txt`
- Internet access for database queries; the example script works offline

## Run it

```bash
pip install -r requirements.txt

# Database look-ups
gget info ENSG00000141510                 # what is this gene?
gget seq --translate ENSG00000141510      # its protein sequence
gget opentargets ENSG00000141510          # associated diseases

# Offline: check variants against a reference
python check_variants.py
```

The sample file contains one deliberate mistake, so the script reports `2 of 3 variants match the reference` and exits with code 1.

## How it works

[`check_variants.py`](check_variants.py) reads [`variants.csv`](variants.csv), applies each variant (standard notation such as `c.10C>T`) to [`reference.fa`](reference.fa) with `gget.mutate`, and prints the changed sequence. gget returns nothing when the stated reference base is wrong, and the script flags that row. The exit code makes it usable as a pipeline check.

## ⚠️ Notes

- **`gget seq` returns spliced cDNA for transcript IDs from version 0.30.9.** Earlier versions returned the genomic span. Gene IDs still return genomic sequence. Re-check any pipeline that stores these sequences.
- `gget search` needs an extra dependency: `pip install 'gget[search]'`.
- Look-ups send your query to public servers. Don't submit confidential sequences to online modules such as `blast`.
- The variant check covers coordinates and reference bases only; it says nothing about clinical meaning.

## Links

- Documentation: <https://pachterlab.github.io/gget>
- What's new: <https://scverse.org/gget/en/updates.html>
- Source: <https://github.com/pachterlab/gget>
