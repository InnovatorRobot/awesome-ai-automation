# AlphaFold Kinome

> AlphaFold Kinome is a set of more than 150 million AI predictions of which kinases phosphorylate which serine/threonine sites, across six species, served through the AlphaFold Protein Structure Database.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟢 Beginner | 🧬 Biotech | Beta (new dataset) | Free for non-commercial research (CC-BY-NC) | 5 min |

## Why use it

Phosphoproteomics finds thousands of modified sites but rarely tells you **which kinase** did it. AlphaFold Kinome gives each serine/threonine phosphosite a ranked, confidence-scored shortlist of candidate kinases, so you can go from "this site changes after treatment" to "these three kinases are the likely upstream regulators" in minutes rather than weeks of literature digging.

Use case (🧬): after a phosphoproteomics run, a signalling team looks up its top 50 changed sites, keeps predictions in the *Very High* / *High* confidence tiers, and picks which kinase inhibitors to use in the follow-up experiment.

Coverage: human, mouse, fruit fly, nematode worm, budding yeast and fission yeast. Built by Google DeepMind and EMBL-EBI on AlphaFold 3.

## Requirements

- A web browser
- A UniProt accession for your protein of interest

## Run it

1. Open the AlphaFold Database: <https://alphafold.ebi.ac.uk/>
2. Search for your protein (UniProt accession or name) and open its structure page.
3. At annotated phosphosite positions, open the kinase predictions: a ranked list of candidate kinases with confidence scores.
4. Keep the *Very High* / *High* tiers for experimental planning; treat *Low* / *Very Low (abstain)* as no call.

## How it works

For each kinase–substrate pair the model produces a raw interaction score, and for each site a per-substrate confidence score. Sites are then placed in five confidence classes – *Very High*, *High*, *Medium*, *Low*, *Very Low (abstain)* – so the model can explicitly decline to guess.

## ⚠️ Notes

- **Licence is CC-BY-NC** – free for academic / non-commercial research. Commercial teams should check the licence terms before using predictions in product work.
- Serine/threonine only – **tyrosine kinases are not covered**.
- Predictions are hypotheses; confirm with kinase assays or inhibitor experiments.
- Bulk download options were not documented at launch; check the AlphaFold DB download page for updates before scripting against it.

## Links

- DeepMind announcement: <https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/>
- EMBL announcement: <https://www.embl.org/news/science-technology/alphafold-database-to-integrate-kinase-data/>
- AlphaFold Database: <https://alphafold.ebi.ac.uk/>
