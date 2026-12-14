"""Minimal async-tools loop with the Anthropic Messages API.

Claude starts a slow job through a custom tool, gets a "running" result
right away, keeps working, and receives the real output later.

Docs: https://platform.claude.com/docs/en/agents-and-tools/tool-use/make-tool-calls-async
"""

import os
import subprocess
import sys
import time

import anthropic

MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-opus-5-5")
MAX_WAIT_SECONDS = 300

# A fixed command: the model can start the job but never choose what runs.
JOB_COMMAND = [sys.executable, os.path.join(os.path.dirname(__file__), "slow_job.py"), "--seconds", "20"]

TOOLS = [
    {
        "name": "run_qc_job",
        "description": (
            "Start the sequencing QC job for today's run. It takes a while; "
            "you will get a 'running' result first and the QC table later."
        ),
        "input_schema": {"type": "object", "properties": {}, "required": []},
    },
    # Built-in wait tool: declared from the first request so `tools` never changes.
    {"type": "wait_20261101", "name": "wait", "max_wait_seconds": MAX_WAIT_SECONDS},
]

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
messages = [
    {
        "role": "user",
        "content": (
            "Start today's QC job. While it runs, write a short checklist for "
            "reviewing QC results. When the results arrive, flag any sample "
            "with pct_q30 below 85 or pct_dup above 30."
        ),
    }
]

jobs: dict[str, subprocess.Popen] = {}  # tool_use_id -> running process


def finished_results() -> list[dict]:
    """tool_result blocks for jobs that have finished (no `status` = completed)."""
    results = []
    for tool_use_id, proc in list(jobs.items()):
        if proc.poll() is not None:
            out = proc.stdout.read() if proc.stdout else ""
            results.append({"type": "tool_result", "tool_use_id": tool_use_id, "content": out or "(no output)"})
            del jobs[tool_use_id]
    return results


def block_until_result(timeout: float) -> None:
    """The API does not wait: we do, until a job finishes or the timeout passes."""
    deadline = time.monotonic() + timeout
    while jobs and time.monotonic() < deadline:
        if any(p.poll() is not None for p in jobs.values()):
            return
        time.sleep(1)


while True:
    response = client.messages.create(model=MODEL, max_tokens=2048, tools=TOOLS, messages=messages)
    messages.append({"role": "assistant", "content": response.content})

    for block in response.content:
        if block.type == "text":
            print(f"\nClaude: {block.text}")

    tool_results = []
    for block in response.content:
        if block.type != "tool_use":
            continue
        if block.name == "run_qc_job":
            jobs[block.id] = subprocess.Popen(JOB_COMMAND, stdout=subprocess.PIPE, text=True)
            print("\n[started QC job]")
            tool_results.append(
                {"type": "tool_result", "tool_use_id": block.id,
                 "content": "QC job started; results will follow.", "status": "running"}
            )
        elif block.name == "wait":
            timeout = min(block.input.get("timeout_seconds", MAX_WAIT_SECONDS), MAX_WAIT_SECONDS)
            print(f"\n[Claude is waiting, up to {timeout}s]")
            block_until_result(timeout)
            tool_results.append({"type": "tool_result", "tool_use_id": block.id, "content": "Wait ended."})

    # Any job that finished is delivered with its ORIGINAL tool_use_id.
    tool_results.extend(finished_results())

    if tool_results:
        messages.append({"role": "user", "content": tool_results})
        continue

    if jobs:
        # Claude ended its turn but a job is still running: deliver it when ready.
        block_until_result(MAX_WAIT_SECONDS)
        late = finished_results()
        if late:
            messages.append({"role": "user", "content": late})
            continue

    break
