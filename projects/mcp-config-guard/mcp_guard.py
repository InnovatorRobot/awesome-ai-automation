"""MCP config guard: find risky MCP server configs in a repository.

Scans MCP client configs (Claude Desktop / Claude Code / VS Code JSON,
Crush `crushrc`, and shell wrapper scripts) and reports:

  ERROR  a server pinned to a version with a known advisory (advisories.json)
  ERROR  a known-compromised release
  WARN   a uvx/npx server with no version pin
  WARN   mcp-server-git started without --repository
  WARN   an agent configured to skip all permission prompts (yolo mode)

Exit code 1 if any ERROR (or any WARN with --strict). Standard library only.
"""

import argparse
import json
import re
import shlex
import sys
from pathlib import Path

HERE = Path(__file__).parent
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}
JSON_NAMES = {".mcp.json", "mcp.json", "claude_desktop_config.json", "settings.json"}
RUNNERS = {"uvx", "npx", "pipx", "bunx"}


def version_tuple(v: str) -> tuple:
    """'2026.12.5' -> (2026, 12, 5); non-numeric parts are ignored."""
    return tuple(int(p) for p in re.findall(r"\d+", v))


def split_spec(spec: str) -> tuple[str, str | None]:
    """Split 'pkg==1.2', 'pkg@1.2' or '@scope/pkg@1.2' into (name, version)."""
    if "==" in spec:
        name, ver = spec.split("==", 1)
        return name, ver
    at = spec.rfind("@")
    if at > 0:  # at == 0 is a scope prefix like '@scope/pkg'
        return spec[:at], spec[at + 1:]
    return spec, None


def package_from_argv(argv: list[str]) -> tuple[str | None, str | None, list[str]]:
    """For 'uvx pkg==1 --repository .' return ('pkg', '1', ['--repository', '.'])."""
    if not argv or Path(argv[0]).name not in RUNNERS:
        return None, None, []
    rest = argv[1:]
    i = 0
    while i < len(rest) and rest[i].startswith("-"):
        i += 2 if rest[i] in {"--from", "--with", "-p", "--package", "--python"} else 1
    if i >= len(rest):
        return None, None, []
    name, ver = split_spec(rest[i])
    return name, ver, rest[i + 1:]


def servers_in_json(path: Path) -> list[tuple[str, list[str]]]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError):
        return []
    if not isinstance(data, dict):
        return []
    block = data.get("mcpServers") or data.get("servers") or {}
    found = []
    if isinstance(block, dict):
        for name, cfg in block.items():
            if isinstance(cfg, dict) and "command" in cfg:
                found.append((name, [cfg["command"], *map(str, cfg.get("args", []))]))
    return found


def commands_in_text(path: Path) -> list[tuple[str, list[str]]]:
    """uvx/npx invocations in shell scripts and crushrc files, one per line."""
    found = []
    for n, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        line = line.strip()
        if line.startswith("#"):
            continue
        line = re.sub(r"^exec\s+", "", line)
        try:
            argv = shlex.split(line)
        except ValueError:
            continue
        if argv and Path(argv[0]).name in RUNNERS:
            found.append((f"line {n}", argv))
    return found


def yolo_findings(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    if re.search(r"^\s*option\s+default-mode\s+yolo\b", text, re.M) or re.search(r"\bcrush\b.*--yolo\b", text):
        return [f"WARN  {path}: agent configured to skip all permission prompts (yolo)"]
    return []


def check(path: Path, label: str, argv: list[str], advisories: list[dict]) -> list[str]:
    name, ver, args = package_from_argv(argv)
    if not name:
        return []
    out = []
    where = f"{path} [{label}] {name}"
    if ver is None:
        out.append(f"WARN  {where}: not pinned – pin an exact version")
    for adv in advisories:
        if adv["package"] != name or ver is None:
            continue
        if "bad_versions" in adv and ver in adv["bad_versions"]:
            out.append(f"ERROR {where}=={ver}: {adv['summary']} ({adv['url']})")
        elif "fixed_in" in adv and version_tuple(ver) < version_tuple(adv["fixed_in"]):
            out.append(f"ERROR {where}=={ver}: {adv['summary']} – upgrade to {adv['fixed_in']}+ ({adv['url']})")
    if name == "mcp-server-git" and "--repository" not in args and "-r" not in args:
        out.append(f"WARN  {where}: no --repository – it can reach any repo the process can")
    return out


def scan(root: Path, advisories: list[dict]) -> list[str]:
    findings = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        entries = []
        if path.name in JSON_NAMES:
            entries = servers_in_json(path)
        elif path.suffix == ".sh" or path.name in {"crushrc", ".crushrc"}:
            entries = commands_in_text(path)
            findings += yolo_findings(path)
        for label, argv in entries:
            findings += check(path, label, argv, advisories)
    return findings


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".", help="repository to scan")
    parser.add_argument("--advisories", default=str(HERE / "advisories.json"))
    parser.add_argument("--strict", action="store_true", help="fail on warnings too")
    args = parser.parse_args()

    advisories = json.loads(Path(args.advisories).read_text(encoding="utf-8"))["advisories"]
    findings = scan(Path(args.root), advisories)

    for line in findings:
        print(line)
    errors = sum(f.startswith("ERROR") for f in findings)
    warns = len(findings) - errors
    print(f"\n{errors} error(s), {warns} warning(s)")
    return 1 if errors or (args.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
