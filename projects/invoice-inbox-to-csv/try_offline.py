"""Run the whole pipeline on the sample inbox without an API key.

Instead of calling Claude, a fake `ask` returns the replies a model would
plausibly give for each sample email - including one malformed reply - so you
can see every check fire. Output goes to output-offline/.
"""

import json
from pathlib import Path

from run import process

HERE = Path(__file__).parent


def invoice(**fields) -> str:
    base = {"is_invoice": True, "due_date": "", "line_items": []}
    return json.dumps({**base, **fields})


CANNED = {
    "01-greenleaf-supplies": invoice(
        supplier="Greenleaf Supplies", invoice_number="GL-2291", invoice_date="2026-12-18",
        due_date="2027-01-17", currency="EUR", subtotal="205.50", tax="41.10", total="246.60",
        line_items=[{"description": "Recycled paper bags (500)", "amount": "120.00"},
                    {"description": "Compostable cups (1,000)", "amount": "85.50"}]),
    # The email's own arithmetic is wrong (160 + 12.80 = 172.80), so this goes to review.
    "02-brightclean": invoice(
        supplier="BrightClean", invoice_number="BC-0457", invoice_date="2026-12-20",
        due_date="2027-01-05", currency="USD", subtotal="160.00", tax="12.80", total="182.80"),
    "03-newsletter": json.dumps({
        "is_invoice": False, "supplier": "", "invoice_number": "", "invoice_date": "",
        "due_date": "", "currency": "", "subtotal": "0", "tax": "0", "total": "0",
        "line_items": []}),
    # Malformed on purpose: a currency symbol instead of a code, and an extra key.
    "04-urgent-payment": '{"is_invoice": true, "supplier": "Quick Print", "invoice_number": "QP-88",'
                         ' "invoice_date": "2026-12-22", "due_date": "2026-12-01", "currency": "£",'
                         ' "subtotal": "310.00", "tax": "0.00", "total": "310.00", "line_items": [],'
                         ' "approved": true}',
    "05-greenleaf-resend": invoice(
        supplier="Greenleaf Supplies", invoice_number="GL-2291", invoice_date="2026-12-18",
        due_date="2027-01-17", currency="EUR", subtotal="205.50", tax="41.10", total="246.60"),
}


def fake_ask(text: str) -> str:
    for name, reply in CANNED.items():
        if (HERE / "inbox" / f"{name}.txt").read_text(encoding="utf-8") == text:
            return reply
    raise KeyError("no canned reply for this email")


if __name__ == "__main__":
    out = HERE / "output-offline"
    ok, review = process(HERE / "inbox", out, fake_ask)
    print(f"{ok} ready to import, {review} need review\n")
    for name in ("invoices.csv", "needs_review.csv"):
        print(f"--- {name}")
        print((out / name).read_text(encoding="utf-8"))
