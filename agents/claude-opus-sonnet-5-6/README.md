# Claude Opus 5.6 and Sonnet 5.6

> Anthropic's Opus 5.6 and Sonnet 5.6 models for agents and business workflows, with an `effort` setting to trade cost for depth – plus a pattern for checking structured output yourself.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🟡 Intermediate | 🏪 Small business · 💻 Tech · 🧬 Biotech | Production-ready | Paid (API, same per-token prices as the 5.5 models) | 10 min |

## Why use it

Opus 5.6 is the stronger model for long agent runs and multi-step business work; Sonnet 5.6 costs less per token and, at `effort: low`, is meant to be the cheap default for high-volume jobs such as triaging an inbox. Anthropic reports large gains on business-workflow automation (AutomationBench 1.5: 63.0% for Opus 5.6) and agentic coding.

Use case (🏪): every support email is turned into a small JSON record – category, urgency, one-line summary, suggested reply – that a helpdesk, spreadsheet or Zap can act on. Sonnet 5.6 at low effort keeps the cost per email small.

## Requirements

- Python 3.11+
- `anthropic` and `pydantic` pinned in [`requirements.txt`](requirements.txt)
- API key: `ANTHROPIC_API_KEY`

## Run it

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...            # never commit it

python triage_email.py sample_email.txt
python triage_email.py sample_email.txt --model claude-opus-5-6 --effort medium
```

Output is one validated JSON object, or a non-zero exit code with the reason when the reply doesn't pass validation.

## How it works

[`triage_email.py`](triage_email.py) sends the email with `output_config`, which carries both the `effort` level and a JSON schema for the reply. Because **structured outputs on the 5.6 models no longer guarantee a schema match**, the script validates every reply with Pydantic and retries once before giving up. Thinking is always on in these models, so the script reads only the `text` blocks of the response and leaves room in `max_tokens`.

## ⚠️ Notes

- **Breaking changes:** structured outputs no longer guarantee a schema match, thinking summaries no longer stream, and thinking is always on in Sonnet 5.6. Check the migration notes before switching an existing integration that turns thinking off or relies on guaranteed JSON.
- **Rerouted requests:** new safeguards send some blocked biology, cryptography and model-pretraining requests to an earlier model, and the user is told. Biotech teams should expect occasional false positives and test their real prompts.
- Sonnet 5.6 pulls more tools into context in Claude Code and costs about 10% more there at default settings.
- The email is untrusted input. The script gives the model no tools, and the suggested reply is only a draft for a person to send.

## Links

- Release notes: <https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6>
- Announcement and benchmarks: <https://www.anthropic.com/claude-opus-5-6>
- Structured outputs: <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>
- System card: <https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card>
