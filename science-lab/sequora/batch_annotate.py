"""Run Sequora over every FASTA file in a folder and collect a summary table.

Usage:
    python batch_annotate.py SEQUENCE_DIR [--question "..."] [--out results] [--dry-run]

Run it from inside the sequora-code checkout (so `pixi run` finds the
environment), or set SEQUORA_CMD to how you call Sequora, for example
"pixi run -e standard sequora" or just "sequora".

--dry-run prints the commands and checks the FASTA files without calling
Sequora, so it needs no API key.
"""

import argparse
import csv
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

DEFAULT_QUESTION = "What is this protein and what does it do?"
FASTA_SUFFIXES = {".fa", ".fasta", ".faa", ".fna"}


def check_fasta(path: Path) -> str | None:
    """Return a problem description, or None if the file looks like one FASTA record."""
    lines = [l.strip() for l in path.read_text().splitlines() if l.strip()]
    if not lines or not lines[0].startswith(">"):
        return "no FASTA header"
    if sum(l.startswith(">") for l in lines) > 1:
        return "more than one record; split it so each result maps to one sequence"
    if not "".join(lines[1:]):
        return "empty sequence"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("sequence_dir", type=Path)
    parser.add_argument("--question", default=DEFAULT_QUESTION)
    parser.add_argument("--out", type=Path, default=Path("results"))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    base_cmd = shlex.split(os.environ.get("SEQUORA_CMD", "pixi run -e standard sequora"))
    files = sorted(p for p in args.sequence_dir.iterdir() if p.suffix in FASTA_SUFFIXES)
    if not files:
        print(f"No FASTA files in {args.sequence_dir}")
        return 1
    if not args.dry_run and not os.environ.get("ANTHROPIC_API_KEY"):
        print("Set ANTHROPIC_API_KEY first (or use --dry-run).")
        return 1

    args.out.mkdir(parents=True, exist_ok=True)
    rows = []
    for fasta in files:
        problem = check_fasta(fasta)
        if problem:
            rows.append({"file": fasta.name, "status": f"skipped: {problem}", "result": ""})
            continue
        result_path = args.out / f"{fasta.stem}.json"
        cmd = [*base_cmd, "analyze", str(fasta), "-q", args.question, "-o", str(result_path)]
        if args.dry_run:
            print(shlex.join(cmd))
            rows.append({"file": fasta.name, "status": "dry run", "result": str(result_path)})
            continue
        done = subprocess.run(cmd, capture_output=True, text=True)
        status = "ok" if done.returncode == 0 and result_path.exists() else f"failed ({done.returncode})"
        if status != "ok":
            print(done.stderr[-2000:], file=sys.stderr)
        rows.append({"file": fasta.name, "status": status, "result": str(result_path)})

    summary = args.out / "summary.csv"
    with summary.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["file", "status", "result"])
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({"files": len(rows), "summary": str(summary)}))
    # Non-zero if anything was skipped or failed, so it can gate a pipeline step.
    return 0 if all(r["status"] in ("ok", "dry run") for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
