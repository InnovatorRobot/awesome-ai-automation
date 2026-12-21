"""Connect to server.py as a client, list its skills, verify the files and call the tool."""

import asyncio
import sys
from pathlib import Path

from mcp import Client
from mcp.client.stdio import StdioServerParameters, stdio_client
from mcp.extensions.skills.client import SkillsClientExtension

SERVER = StdioServerParameters(command=sys.executable, args=[str(Path(__file__).parent / "server.py")])


async def main() -> None:
    async with Client(stdio_client(SERVER), extensions=[SkillsClientExtension()]) as client:
        skills = client.extension(SkillsClientExtension)
        for skill in (await skills.list_skills()).skills:
            print(f"{skill.uri}\n  {skill.frontmatter['description']}")
            # read_file checks each file's size and SHA-256 against the skill's manifest.
            for path in ("SKILL.md", "references/severity.md"):
                file = await skills.read_file(skill, path)
                print(f"  verified {path} ({len(file.content)} bytes)")

        result = await client.call_tool("recent_deploys", {"service": "checkout"})
        print("recent_deploys ->", result.structured_content)


asyncio.run(main())
