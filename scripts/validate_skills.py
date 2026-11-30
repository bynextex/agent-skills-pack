#!/usr/bin/env python3
"""Validate SKILL.md structure and frontmatter across skills/*/SKILL.md."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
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

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(skill_files)} skills successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
