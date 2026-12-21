"""MCP server: plan a DNA normalization, write the robot protocol and simulate it.

It never talks to a robot. A person reviews the protocol and starts the run.
"""

import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from mcp.extensions.skills.server import Skills
from mcp.server.mcpserver import MCPServer

from plan import make_plan

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
# The simulator lives in its own environment because its dependencies conflict with the MCP SDK's.
SIMULATOR = os.environ.get("OPENTRONS_SIMULATE", str(HERE / ".venv-sim" / "bin" / "opentrons_simulate"))

mcp = MCPServer("lab-protocol-assistant", extensions=[Skills(HERE / "skills")])


@mcp.tool()
def plan_normalization(csv_text: str, target_ng_per_ul: float, final_ul: float) -> dict:
    """Calculate sample and diluent volumes. CSV columns: well, sample, ng_per_ul."""
    return make_plan(csv_text, target_ng_per_ul, final_ul)


@mcp.tool()
def build_and_simulate(csv_text: str, target_ng_per_ul: float, final_ul: float) -> dict:
    """Write an Opentrons Flex protocol and simulate it. Refuses if the plan has any problem."""
    plan = make_plan(csv_text, target_ng_per_ul, final_ul)
    if plan["problems"]:
        return {"ok": False, "problems": plan["problems"]}

    template = (HERE / "protocol_template.py").read_text(encoding="utf-8")
    code = template.replace("TRANSFERS = []", f"TRANSFERS = {plan['transfers']!r}", 1)
    OUTPUT.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    protocol = OUTPUT / f"normalization_{stamp}.py"
    protocol.write_text(code, encoding="utf-8")

    # A fixed command with a file we just wrote: the model can't choose what runs.
    # stdin is closed off because this process's own stdin carries MCP messages.
    result = subprocess.run(
        [SIMULATOR, str(protocol)],
        stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=180,
    )
    log = result.stdout if result.returncode == 0 else result.stderr
    protocol.with_suffix(".log").write_text(log, encoding="utf-8")
    return {
        "ok": result.returncode == 0,
        "protocol": str(protocol.relative_to(HERE)),
        "samples": len(plan["transfers"]),
        "tips_used": result.stdout.count("Picking up tip"),
        "log_tail": log.strip().splitlines()[-5:],
    }


if __name__ == "__main__":
    mcp.run()
