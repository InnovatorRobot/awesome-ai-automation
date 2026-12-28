# Cellpose

> Cellpose segments cells and nuclei in microscopy images with a general-purpose model – no training needed for most images – from a GUI, the command line or a few lines of Python.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 🧬 Biotech | Production-ready | Free (open source; models trained on CC-BY-NC data) | 20 min |

## Why use it

Counting and measuring cells by hand, or tuning a threshold per experiment, doesn't scale past a few plates. Cellpose's current generalist model (`cpsam_v2`, built on Segment Anything) handles most fluorescence and brightfield images out of the box. The Cellpose4 paper in *Nature Methods* (22 Dec 2026) also brings DINOv3-based models (`cpdino`, `cpdino-vitb`) into the same framework.

Use case (🧬): an assay team images a 96-well plate after each treatment. A script segments every image overnight and writes cell counts and median cell size per well to a CSV that goes straight into their analysis notebook or LIMS.

## Requirements

- Python 3.10–3.12 (a fresh `venv` or `conda create --name cellpose python=3.12` is easiest)
- `cellpose` pinned in [`requirements.txt`](requirements.txt) (installs PyTorch)
- Optional: a GPU. CPU works, slowly
- Internet on first run to download the model weights from Hugging Face

## Run it

```bash
pip install -r requirements.txt

python count_cells.py path/to/images                # writes counts.csv and *_masks.tif
python count_cells.py path/to/images --gpu --diameter 25

python -m pip install 'cellpose[gui]' && python -m cellpose   # optional: check masks visually
```

## How it works

[`count_cells.py`](count_cells.py) loads `models.CellposeModel` (default `cpsam_v2`), runs `model.eval` on each image and gets back a label image where 0 is background and 1…N are cells. `summarize()` counts the labels and computes median area and diameter (`utils.diameters`). Masks are saved next to each image so a scientist can spot-check them in the GUI.

## ⚠️ Notes

- **v4.3 changes results slightly:** it fixes gradient contamination between neighbouring cells in GPU dynamics and changes 3D normalization (in stitching mode, normalization is now computed across the whole z-stack by default). Re-baseline any pipeline that compares counts with earlier versions.
- Check licences before commercial use: the repository and README state different code licences, and the bundled models are trained on CC-BY-NC data.
- Spot-check a few masks per plate. Clumped or out-of-focus cells are the usual source of miscounts.

## Links

- Documentation: <https://cellpose.readthedocs.io/en/latest/>
- Release v4.3: <https://github.com/MouseLand/cellpose/releases/tag/v4.3>
- Source: <https://github.com/MouseLand/cellpose>
- Cellpose4 paper: <https://www.nature.com/articles/s41592-026-03283-8>
