"""Run the whole flow without an AI model or a robot."""

import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import Client
from mcp.client.stdio import StdioServerParameters, get_default_environment, stdio_client
from mcp.extensions.skills.client import SkillsClientExtension

HERE = Path(__file__).resolve().parent


def server() -> StdioServerParameters:
    # stdio servers get a minimal environment, so pass our one setting on explicitly.
    env = get_default_environment()
    if "OPENTRONS_SIMULATE" in os.environ:
        env["OPENTRONS_SIMULATE"] = os.environ["OPENTRONS_SIMULATE"]
    return StdioServerParameters(command=sys.executable, args=[str(HERE / "server.py")], env=env)


async def main() -> None:
    csv_text = (HERE / "samples.csv").read_text(encoding="utf-8")
    async with Client(stdio_client(server()), extensions=[SkillsClientExtension()]) as client:

        async def call(tool: str, table: str) -> dict:
            result = await client.call_tool(
                tool, {"csv_text": table, "target_ng_per_ul": 10, "final_ul": 40}
            )
            if result.is_error:
                raise SystemExit(f"{tool} failed: {result.content}")
            return json.loads(result.content[0].text)

        skills = await client.extension(SkillsClientExtension).list_skills()
        print("Skill offered:", skills.skills[0].frontmatter["name"])

        print("\n1. The original plate is refused:")
        for problem in (await call("build_and_simulate", csv_text))["problems"]:
            print("  -", problem)

        # What a scientist might decide: leave S05 out and re-measure S06 after a 4-fold dilution.
        fixed = "\n".join(
            line.replace("310.0", "77.5") for line in csv_text.splitlines() if ",S05," not in line
        )
        print("\n2. The corrected plate:")
        for t in (await call("plan_normalization", fixed))["transfers"]:
            print(f"  {t['well']:<3} {t['sample']}  {t['sample_ul']:>5} µL sample + {t['diluent_ul']:>5} µL diluent")

        print("\n3. Protocol written and simulated:")
        print(json.dumps(await call("build_and_simulate", fixed), indent=2, ensure_ascii=False))


asyncio.run(main())
