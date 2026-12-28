# FuseMap

> FuseMap integrates spatial transcriptomics datasets from different technologies and gene panels into shared gene, cell and tissue embeddings, and maps new samples onto a reference atlas.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🔴 Advanced | 🧬 Biotech | Beta (research code) | Free (Apache 2.0) | 1 hour + data preparation |

## Why use it

Spatial datasets rarely line up: MERFISH, STARmap and Slide-seq measure different gene panels at different resolutions, so comparing a new tissue section with a published atlas usually means a custom integration each time. FuseMap learns one embedding across them. Its *Nature Methods* paper (21 Dec 2026) merges seven spatial atlases – 18.6 million cells or spots – into one reference.

Use case (🧬): a neuroscience team profiles a mouse brain section after treatment and maps it onto the reference to see which cell types and tissue regions shifted, without re-annotating every cell by hand.

## Requirements

- Linux (tested on Ubuntu 20.04); a GPU is optional but speeds up training
- Python 3.9–3.11 (3.10 recommended)
- Spatial data in the folder layout described in the documentation; a reference model and reference data for mapping

## Run it

```bash
python3.10 -m venv .venv && source .venv/bin/activate
python -m pip install "fusemap[tutorials] @ git+https://github.com/wanglab-broad/FuseMap.git@v1.2.0"
# PyPI has the older 1.1.0: python -m pip install "fusemap==1.1.0"
```

```python
import fusemap

# Integrate several spatial datasets in ./data into a shared embedding
fusemap.integrate("./data", "./output")

# Map new Slide-seq beads onto an existing reference
fusemap.map_to_reference(
    "./new_beads", "./mapped", "./reference_model",
    bead_files="slideseq", sig_ref="merfish,starmap",
    reference_data_folder_path="./reference_data",
)
```

## How it works

FuseMap trains a model that embeds genes, cells and tissue context together, so datasets with different gene panels end up in one space. `integrate` learns that space from your datasets; `map_to_reference` places new samples in a trained reference using shared signatures. The repository also includes an agent that drives these steps from plain-language requests.

## ⚠️ Notes

- Small research project (a handful of stars and forks): pin the version and keep the tutorial notebooks you validated.
- Check the expected input format in the documentation before preparing data; the README shows only folder paths.
- Some reference data (marmoset) is available only from the authors on request.

## Links

- Source: <https://github.com/wanglab-broad/FuseMap>
- Documentation: <https://fusemap.readthedocs.io/en/latest/>
- Paper: <https://www.nature.com/articles/s41592-026-03322-4>
