"""An MCP server that ships a skill (instructions) next to the tool the skill uses."""

from pathlib import Path

from mcp.extensions.skills.server import Skills
from mcp.server.mcpserver import MCPServer

HERE = Path(__file__).parent

# Every folder under skills/ that has a SKILL.md is published as skill://<name>/SKILL.md.
# Files are read once at startup: restart the server after editing a skill.
mcp = MCPServer("incident-desk", extensions=[Skills(HERE / "skills")])

# Sample data - replace with a read-only call to your deployment system.
DEPLOYS = [
    {"service": "checkout", "version": "4.12.0", "minutes_ago": 18, "author": "dana"},
    {"service": "checkout", "version": "4.11.3", "minutes_ago": 2900, "author": "lee"},
    {"service": "search", "version": "2.7.1", "minutes_ago": 400, "author": "sam"},
]


@mcp.tool()
def recent_deploys(service: str, within_minutes: int = 120) -> list[dict]:
    """List deploys of a service within the last N minutes, newest first."""
    return [d for d in DEPLOYS if d["service"] == service and d["minutes_ago"] <= within_minutes]


if __name__ == "__main__":
    mcp.run()  # stdio transport: the MCP client starts this process
