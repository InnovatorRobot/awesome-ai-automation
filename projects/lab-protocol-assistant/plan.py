"""The maths: turn measured concentrations into pipetting volumes, or say why it can't be done."""

import csv
import io
import re

MIN_UL = 2.0    # smallest volume we trust; raise it if your own QC says so
MAX_UL = 50.0   # capacity of the 50 µL pipette and tips
MAX_SAMPLES = 95  # one 96-tip rack: one tip for diluent, one per sample

WELL = re.compile(r"[A-H](1[0-2]|[1-9])")
NAME = re.compile(r"[A-Za-z0-9_.-]{1,40}")


def make_plan(csv_text: str, target_ng_per_ul: float, final_ul: float) -> dict:
    """Return {'transfers': [...], 'problems': [...]}. Usable only when problems is empty."""
    transfers, problems, seen = [], [], set()
    if not target_ng_per_ul > 0:
        problems.append("target concentration must be above 0")
    if not MIN_UL <= final_ul <= MAX_UL:
        problems.append(f"final volume must be {MIN_UL:g}-{MAX_UL:g} µL")

    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    missing = {"well", "sample", "ng_per_ul"} - set(reader.fieldnames or [])
    if missing:
        problems.append(f"missing column(s): {', '.join(sorted(missing))}")
    if problems:
        return {"transfers": [], "problems": problems}

    for line, row in enumerate(reader, start=2):
        well, sample = (row["well"] or "").strip().upper(), (row["sample"] or "").strip()
        if not WELL.fullmatch(well) or not NAME.fullmatch(sample):
            problems.append(f"line {line}: invalid well or sample name")
            continue
        if well in seen:
            problems.append(f"line {line}: well {well} is listed twice")
            continue
        seen.add(well)
        try:
            conc = float(row["ng_per_ul"])
        except (TypeError, ValueError):
            conc = float("nan")
        if not 0 < conc < float("inf"):
            problems.append(f"{well} {sample}: concentration must be a positive number")
            continue

        # C1 x V1 = C2 x V2
        sample_ul = round(target_ng_per_ul * final_ul / conc, 1)
        diluent_ul = round(final_ul - sample_ul, 1)
        if conc < target_ng_per_ul:
            problems.append(f"{well} {sample}: {conc:g} ng/µL is already below the target")
        elif sample_ul < MIN_UL:
            problems.append(f"{well} {sample}: needs {sample_ul:g} µL of sample, below {MIN_UL:g} µL; pre-dilute it")
        elif 0 < diluent_ul < MIN_UL:
            problems.append(f"{well} {sample}: needs {diluent_ul:g} µL of diluent, below {MIN_UL:g} µL")
        else:
            transfers.append({"well": well, "sample": sample, "sample_ul": sample_ul, "diluent_ul": diluent_ul})

    if len(seen) > MAX_SAMPLES:
        problems.append(f"{len(seen)} samples, but one run handles at most {MAX_SAMPLES}")
    if not seen:
        problems.append("no samples found")
    return {"transfers": transfers, "problems": problems}
