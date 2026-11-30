#!/usr/bin/env python3
"""Validate SKILL.md structure, frontmatter, and plugin manifests."""

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
PLUGIN_JSON = ROOT / ".claude-plugin" / "plugin.json"
MARKETPLACE_JSON = ROOT / ".claude-plugin" / "marketplace.json"
REQUIRED_FIELDS = ("name", "description", "license")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("Missing or malformed YAML frontmatter block")
    raw_fm, body = match.group(1), match.group(2)
    meta: dict[str, str] = {}
    for line in raw_fm.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"Invalid frontmatter line: {line}")
        key, val = line.split(":", 1)
        meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta, body


def validate() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found at {SKILLS_DIR}", file=sys.stderr)
        return 1

    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skill_files:
        print("ERROR: No SKILL.md files found", file=sys.stderr)
        return 1

    errors: list[str] = []
    for skill_file in skill_files:
        folder_name = skill_file.parent.name
        content = skill_file.read_text(encoding="utf-8")
        try:
            meta, body = parse_frontmatter(content)
        except ValueError as exc:
            errors.append(f"{skill_file}: {exc}")
            continue

        for field in REQUIRED_FIELDS:
            if not meta.get(field):
                errors.append(f"{skill_file}: missing required field '{field}'")

        if meta.get("name") and meta["name"] != folder_name:
            errors.append(
                f"{skill_file}: frontmatter name '{meta['name']}' does not match folder '{folder_name}'"
            )

        if len(body.strip()) < 100:
            errors.append(f"{skill_file}: skill body is too short (<100 chars)")

    for manifest_path, required_keys in [
        (PLUGIN_JSON, ("name", "version", "skills")),
        (MARKETPLACE_JSON, ("name", "owner", "plugins")),
    ]:
        if not manifest_path.is_file():
            errors.append(f"Missing plugin manifest: {manifest_path}")
            continue
        try:
            data = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {manifest_path}: {exc}")
            continue
        for key in required_keys:
            if not data.get(key):
                errors.append(f"{manifest_path.name}: missing required key '{key}'")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(skill_files)} skills and plugin manifests successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
