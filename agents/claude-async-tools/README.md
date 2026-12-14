# Claude async tools

> Async tools let a Claude agent start a slow job (a test suite, a pipeline run, a report export), keep working, and receive the result later in the same conversation.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🔴 Advanced | 💻 Tech · 🧬 Biotech | Production-ready (Messages API) | Paid (API usage) | 20 min |

## Why use it

Normal tool calls block: your code must return a `tool_result` before Claude can continue. That breaks down for jobs that take minutes or hours.

With async tools you answer a slow call immediately with a **running** result, Claude carries on (or calls the built-in `wait` tool when it has nothing left to do), and you send the real result later using the original `tool_use_id`.

- 💻 **Tech:** an agent kicks off CI or a long migration, drafts the release notes meanwhile, then reads the test results.
- 🧬 **Biotech:** an agent launches a QC or alignment pipeline run, prepares the sample sheet summary while it runs, then interprets the QC output.

## Requirements

- Python 3.10+
- `anthropic` Python SDK (pinned in `requirements.txt`)
- API key: `ANTHROPIC_API_KEY`
- A model that supports async tools (Claude Opus 4.8 or newer; check `capabilities.async_tools.supported` in the Models API)

## Run it

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...        # see ../../.env.example

# The slow "job" on its own (no API key needed) – simulates a ~20 s QC run:
python slow_job.py --seconds 5

# The agent: starts the job as an async tool call and keeps working
python async_agent.py
```

## How it works

1. `async_agent.py` declares two tools: a custom `run_qc_job` tool and the built-in wait tool `{"type": "wait_20261101", "name": "wait"}`. The wait tool is declared from the **first** request so the `tools` list never changes mid-conversation.
2. When Claude calls `run_qc_job`, the script starts `slow_job.py` as a background process and immediately returns a `tool_result` with `"status": "running"`.
3. Claude keeps working. When it has nothing else to do it calls `wait` (with an optional `timeout_seconds`). **The API does not wait** – the script blocks locally until the job finishes or the timeout passes.
4. The script then answers the `wait` call with its own `tool_result`, and sends the job output as a `tool_result` with the **original** `tool_use_id` and no `status` (which means `completed`).
5. The loop ends when Claude finishes its turn and no job is still running.

`slow_job.py` is a stand-in: replace the command in `JOB_COMMAND` with your real job (`pytest`, `nextflow run …`, a report export), but keep it a fixed command – never let the model choose arbitrary shell commands.

## ⚠️ Notes

- `status` and `is_error` cannot be sent in the same `tool_result`; `"status": "failed"` means the same as `is_error: true`.
- `running` only works for custom tools that Claude called directly (not from code execution).
- `max_wait_seconds` is shown to the model but **not enforced** by the API – your code must end the wait.
- Not HIPAA-eligible at the time of writing; check the docs before sending regulated data.

## Links

- Announcement: <https://claude.com/resources/articles/async-tools>
- Docs – async tools overview: <https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools>
- Docs – making tool calls async: <https://platform.claude.com/docs/en/agents-and-tools/tool-use/make-tool-calls-async>
- Python SDK: <https://pypi.org/project/anthropic/>
