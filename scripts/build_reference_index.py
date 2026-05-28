#!/usr/bin/env python3
"""Build a compact index for the bundled Anthropic financial-services source."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "references" / "upstream"
INDEX = ROOT / "references" / "source-index.md"
MCP_INDEX = ROOT / "references" / "mcp-connectors.md"


def read_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}

    data: dict[str, str] = {}
    i = 1
    while i < len(lines):
        line = lines[i]
        if line.strip() == "---":
            break
        if ":" not in line:
            i += 1
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value == "|":
            block: list[str] = []
            i += 1
            while i < len(lines) and lines[i].strip() != "---":
                block.append(lines[i].strip())
                i += 1
            data[key] = " ".join(part for part in block if part)
            continue
        data[key] = value.strip("\"'")
        i += 1
    return data


def first_heading(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            return stripped.lstrip("#").strip()
        if stripped:
            return stripped[:90]
    return path.stem


def compact(text: str, limit: int = 190) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 3].rstrip() + "..."


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def skill_rows(base: Path) -> list[tuple[str, str, str, str]]:
    rows: list[tuple[str, str, str, str]] = []
    source_globs = [
        base / "plugins" / "vertical-plugins",
        base / "plugins" / "partner-built",
    ]
    paths: list[Path] = []
    for source_root in source_globs:
        paths.extend(source_root.glob("**/skills/*/SKILL.md"))

    for path in sorted(paths):
        fm = read_frontmatter(path)
        name = fm.get("name") or path.parent.name
        description = compact(fm.get("description", ""))
        category = " / ".join(path.relative_to(base).parts[:3])
        rows.append((category, name, description, rel(path)))
    return rows


def agent_rows(base: Path) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for path in sorted((base / "plugins" / "agent-plugins").glob("*/agents/*.md")):
        fm = read_frontmatter(path)
        name = fm.get("name") or path.stem
        description = compact(fm.get("description", first_heading(path)))
        rows.append((name, description, rel(path)))
    return rows


def command_rows(base: Path) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for path in sorted(base.rglob("commands/*.md")):
        plugin = path.parent.parent.name
        rows.append((plugin, path.stem, rel(path)))
    return rows


def mcp_rows(base: Path) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for path in sorted(base.rglob(".mcp.json")):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        for name, cfg in sorted(payload.get("mcpServers", {}).items()):
            rows.append((name, cfg.get("url", ""), rel(path)))
    return rows


def write_source_index() -> None:
    skills = skill_rows(UPSTREAM)
    agents = agent_rows(UPSTREAM)
    commands = command_rows(UPSTREAM)

    lines = [
        "# Anthropic Financial Services Source Index",
        "",
        "Use this file to choose the smallest upstream reference needed for a financial-services task.",
        "Load the linked upstream file only after selecting the workflow.",
        "",
        "## Agent Workflows",
        "",
        "| Agent | Description | Source |",
        "|---|---|---|",
    ]
    for name, description, path in agents:
        lines.append(f"| `{name}` | {description} | `{path}` |")

    lines.extend(
        [
            "",
            "## Skill Catalog",
            "",
            "This catalog omits the duplicate skill copies bundled under `plugins/agent-plugins/*/skills/`; use the vertical and partner-built sources here unless an agent file explicitly requires its bundled copy.",
            "",
            "| Source area | Skill | Description | Source |",
            "|---|---|---|---|",
        ]
    )
    for category, name, description, path in skills:
        lines.append(f"| {category} | `{name}` | {description} | `{path}` |")

    lines.extend(
        [
            "",
            "## Slash Command Equivalents",
            "",
            "Claude slash commands are not Codex commands. Treat them as named workflow prompts and read the linked file when a user asks for the equivalent task.",
            "",
            "| Plugin | Command | Source |",
            "|---|---|---|",
        ]
    )
    for plugin, command, path in commands:
        lines.append(f"| `{plugin}` | `/{command}` | `{path}` |")

    INDEX.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_mcp_index() -> None:
    lines = [
        "# Financial Services MCP Connectors",
        "",
        "These connectors come from the upstream Anthropic financial-services plugins. They are reference endpoints only; Codex cannot assume credentials or availability until the user has configured them in the current environment.",
        "",
        "| Connector | URL | Source |",
        "|---|---|---|",
    ]
    for name, url, path in mcp_rows(UPSTREAM):
        lines.append(f"| `{name}` | `{url}` | `{path}` |")
    MCP_INDEX.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    write_source_index()
    write_mcp_index()


if __name__ == "__main__":
    main()
