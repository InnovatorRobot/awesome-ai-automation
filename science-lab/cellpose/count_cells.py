"""Segment every image in a folder with Cellpose and write per-image cell counts.

Usage:
    python count_cells.py IMAGE_DIR [--out counts.csv] [--gpu] [--diameter 30]

The default model (cpsam_v2) is downloaded from Hugging Face on first use.
API reference: https://cellpose.readthedocs.io/en/latest/
"""

import argparse
import csv
import sys
from pathlib import Path

import numpy as np
from cellpose import io, models, utils

IMAGE_SUFFIXES = {".tif", ".tiff", ".png", ".jpg", ".jpeg"}


def summarize(masks: np.ndarray) -> dict:
    """Count objects in a label image (0 = background, 1..N = cells) and describe their size."""
    n_cells = int(masks.max())
    if n_cells == 0:
        return {"cells": 0, "median_area_px": 0, "median_diameter_px": 0.0}
    areas = np.bincount(masks.ravel())[1:]          # pixels per label, background dropped
    median_diameter, _ = utils.diameters(masks)
    return {
        "cells": n_cells,
        "median_area_px": int(np.median(areas[areas > 0])),
        "median_diameter_px": round(float(median_diameter), 1),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("image_dir", type=Path)
    parser.add_argument("--out", type=Path, default=Path("counts.csv"))
    parser.add_argument("--gpu", action="store_true", help="use a GPU if one is available")
    parser.add_argument("--diameter", type=float, default=None, help="expected cell diameter in pixels")
    args = parser.parse_args()

    images = sorted(p for p in args.image_dir.iterdir() if p.suffix.lower() in IMAGE_SUFFIXES)
    if not images:
        print(f"No images in {args.image_dir}")
        return 1

    model = models.CellposeModel(gpu=args.gpu)  # pretrained_model defaults to "cpsam_v2"
    rows = []
    for path in images:
        img = io.imread(str(path))
        masks, _flows, _styles = model.eval(img, diameter=args.diameter)
        io.imsave(str(path.with_name(path.stem + "_masks.tif")), masks.astype(np.uint16))
        rows.append({"image": path.name, **summarize(masks)})
        print(f"{path.name}: {rows[-1]['cells']} cells")

    with args.out.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
