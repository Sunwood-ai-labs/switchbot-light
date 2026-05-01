#!/usr/bin/env python3
from __future__ import annotations

import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> int:
    print(f"validate_skill.py: {message}", file=sys.stderr)
    return 1


def frontmatter(markdown: str) -> dict[str, str]:
    if not markdown.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")

    try:
        _, block, _ = markdown.split("---", 2)
    except ValueError as exc:
        raise ValueError("SKILL.md frontmatter must be closed") from exc

    fields: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in block.splitlines():
        line = raw_line.rstrip()
        if not line.strip():
            continue
        if line.startswith(" ") and current_key:
            fields[current_key] += " " + line.strip()
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        current_key = key.strip()
        fields[current_key] = value.strip().strip('"').strip("'")
    return fields


def main() -> int:
    skill_path = ROOT / "SKILL.md"
    agent_path = ROOT / "agents" / "openai.yaml"
    cli_path = ROOT / "scripts" / "switchbot_light.py"
    reference_path = ROOT / "references" / "api-notes.md"

    for path in (skill_path, agent_path, cli_path, reference_path):
        if not path.exists():
            return fail(f"missing required file: {path.relative_to(ROOT)}")

    try:
        fields = frontmatter(skill_path.read_text(encoding="utf-8"))
    except ValueError as exc:
        return fail(str(exc))

    if fields.get("name") != "switchbot-light":
        return fail("SKILL.md name must be switchbot-light")
    if len(fields.get("description", "")) < 80:
        return fail("SKILL.md description is too short to trigger reliably")

    agent_yaml = agent_path.read_text(encoding="utf-8")
    required_snippets = [
        'display_name: "SwitchBot Light"',
        'short_description: "Control SwitchBot smart lights from Codex"',
        'default_prompt: "Use $switchbot-light',
    ]
    for snippet in required_snippets:
        if snippet not in agent_yaml:
            return fail(f"agents/openai.yaml is missing {snippet!r}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
