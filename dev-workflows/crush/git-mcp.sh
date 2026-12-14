#!/bin/sh
# Start the reference Git MCP server, pinned and confined to the current repository.
# Pin a version that includes the Dec 2026 security fixes (2026.12.5 or later).
exec uvx mcp-server-git==2026.12.11 --repository "$PWD"
