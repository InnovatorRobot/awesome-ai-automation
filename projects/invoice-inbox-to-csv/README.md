# Invoice inbox to CSV

> Turn supplier invoice emails into a clean CSV your bookkeeping tool can import – with Claude reading the emails, plain Python checking every number, and anything doubtful set aside for a person.

| Level | Best for | Time | Tools used |
|---|---|---|---|
| 🟡 Intermediate | 🏪 Small business | ~30 min | [Claude Opus 5.6 and Sonnet 5.6](../../agents/claude-opus-sonnet-5-6/), optionally [Zapier agent-built Zaps](../../business-automation/zapier-agent-built-zaps/) |

## What you'll build

Typing invoices into QuickBooks, Xero or a spreadsheet is slow, and the mistakes are expensive: a doubled payment, a missed due date, a supplier's own arithmetic error. You'll build a small script that reads a folder of invoice emails and writes two files:

| File | What's in it |
|---|---|
| `invoices.csv` | Supplier, invoice number, dates, currency, subtotal, tax, total – only rows that passed every check |
| `needs_review.csv` | Everything else, with the reason: totals that don't add up, duplicates, malformed replies, due dates in the past |

Newsletters and other non-invoice mail are skipped. **Nothing is paid or imported automatically** – you look at the review file and import the clean one.

## Prerequisites

- Python 3.11+ (macOS or Linux commands shown)
- No API key for steps 1–3
- For step 4: an Anthropic API key in `ANTHROPIC_API_KEY`

## Step by step

### 1. Install (3 min)

```bash
cd projects/invoice-inbox-to-csv
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

### 2. Run it without AI (5 min)

```bash
.venv/bin/python try_offline.py
```

[`try_offline.py`](try_offline.py) feeds the five sample emails in [`inbox/`](inbox/) through the pipeline with replies a model might give, including one malformed reply. You should see:

```text
1 ready to import, 3 need review
```

- `02-brightclean`: the supplier's own maths is wrong (160.00 + 12.80 ≠ 182.80)
- `04-urgent-payment`: the reply has a currency symbol instead of a code, and an extra `approved` field – it's rejected, not "fixed up"
- `05-greenleaf-resend`: a duplicate of invoice GL-2291
- `03-newsletter`: skipped

### 3. Read the checks (5 min)

Open [`extract.py`](extract.py). Everything that decides whether an invoice is trusted is ordinary Python:

- `parse_reply()` validates the JSON with Pydantic. Structured outputs on the 5.6 models no longer guarantee a schema match, so a bad reply becomes a review item instead of a crash.
- `check()` compares subtotal + tax with the total, the line items with the subtotal, and the due date with the invoice date.
- `run.py` flags the same supplier and invoice number seen twice.

Add your own rule here, for example "anything over 1,000 needs review".

### 4. Run it on real emails (10 min)

Save invoice emails as `.txt` or `.eml` files in a folder – export them from your mail app, or let a Zap do it (step 5).

```bash
export ANTHROPIC_API_KEY=...       # never commit it
.venv/bin/python run.py path/to/invoices --out output
```

Each email is one request to `claude-sonnet-5-6` at `effort: low`. Open `output/needs_review.csv` first, then import `output/invoices.csv` into your bookkeeping tool (most accept a CSV of bills; map the columns once).

### 5. Optional: fill the folder automatically (7 min)

With [Zapier agent-built Zaps](../../business-automation/zapier-agent-built-zaps/), ask your assistant:

```text
Create a Zap: when an email arrives in Gmail with the label "Invoices", save the
email body as a .txt file in my Google Drive folder "Invoices/inbox". Don't
forward or reply to anything.
```

Sync that Drive folder to your computer and point `run.py` at it.

## How it works

- [`extract.py`](extract.py) holds the system prompt, a simple JSON schema sent through `output_config.format`, the Pydantic model and the checks. Amounts travel as strings and become `Decimal`, so there's no floating-point rounding.
- [`run.py`](run.py) loops over the folder, asks the model once per email, applies the checks and writes both CSV files. The `ask` function is passed in, which is how [`try_offline.py`](try_offline.py) swaps in canned replies.
- The model has **no tools**: it can only return text. Sample email 04 contains an instruction aimed at the AI; the worst it could do is change one row's JSON, which the checks and the review file are there to catch.

## ⚠️ Notes

- Invoice emails go to the Claude API. Check that this fits your data-protection obligations, and don't send emails that contain card or bank details.
- Treat `invoices.csv` as "passed the checks", not "approved for payment". A person still approves payments.
- PDF attachments aren't read by this version. Paste the text into the email file, or extend `run.py` to send the PDF as a document block.

## Links

- Claude structured outputs: <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>
- Claude 5.6 release notes: <https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6>
- Zapier agent-built Zaps: <https://zapier.com/blog/agent-built-zaps/>
