"""Check a variant list against a reference sequence with gget, fully offline.

Each variant is applied to the reference. gget rejects a variant whose stated
reference base doesn't match the sequence - the classic sign of a typo or of
coordinates taken from another transcript.
"""

import argparse
import sys

import gget
import pandas as pd


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fasta", default="reference.fa")
    parser.add_argument("--variants", default="variants.csv")
    parser.add_argument("--flank", type=int, default=12, help="bases kept either side of the variant")
    args = parser.parse_args()

    variants = pd.read_csv(args.variants)
    failed = 0
    # One variant per call, so each result maps back to its row in the CSV.
    for row in variants.to_dict("records"):
        result = gget.mutate(
            args.fasta, pd.DataFrame([row]), mut_id_column="mut_ID", k=args.flank, verbose=False
        )
        sequence = result[0] if result else ""
        failed += not sequence
        print(f"{'OK  ' if sequence else 'FAIL'} {row['mut_ID']:<22} {row['mutation']:<12} {sequence}")

    print(f"{len(variants) - failed} of {len(variants)} variants match the reference")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
