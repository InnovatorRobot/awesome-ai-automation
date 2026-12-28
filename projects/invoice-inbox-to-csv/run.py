"""Read every email in a folder, extract invoices, and write two CSV files.

    invoices.csv      rows that passed every check, ready to import
    needs_review.csv  everything else, with the reason

Usage:
    python run.py [INBOX_DIR] [--out output]

Needs ANTHROPIC_API_KEY. To try it without a key, run try_offline.py.
"""

import argparse
import csv
import sys
from pathlib import Path

from extract import ask_claude, check, is_not_invoice, parse_reply

FIELDS = ["file", "supplier", "invoice_number", "invoice_date", "due_date",
          "currency", "subtotal", "tax", "total"]


def process(inbox: Path, out: Path, ask) -> tuple[int, int]:
    """`ask` takes an email's text and returns the model's JSON text."""
    ok_rows, review_rows, seen = [], [], set()
    for path in sorted(inbox.glob("*.txt")) + sorted(inbox.glob("*.eml")):
        reply = ask(path.read_text(encoding="utf-8", errors="replace"))
        if is_not_invoice(reply):
            continue  # newsletters and other mail that isn't a bill
        invoice, problems = parse_reply(reply)
        if invoice:
            problems += check(invoice)
            key = (invoice.supplier.lower(), invoice.invoice_number)
            if key in seen:
                problems.append("duplicate of an invoice earlier in this batch")
            seen.add(key)
        row = {"file": path.name}
        if invoice:
            row.update({k: getattr(invoice, k) for k in FIELDS[1:]})
        if problems:
            review_rows.append({**row, "reason": "; ".join(problems)})
        else:
            ok_rows.append(row)

    out.mkdir(parents=True, exist_ok=True)
    write(out / "invoices.csv", FIELDS, ok_rows)
    write(out / "needs_review.csv", FIELDS + ["reason"], review_rows)
    return len(ok_rows), len(review_rows)


def write(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, restval="")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("inbox", nargs="?", type=Path, default=Path("inbox"))
    parser.add_argument("--out", type=Path, default=Path("output"))
    args = parser.parse_args()

    import anthropic  # imported here so try_offline.py works without the SDK configured

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    ok, review = process(args.inbox, args.out, lambda text: ask_claude(client, text))
    print(f"{ok} ready to import, {review} need review -> {args.out}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
