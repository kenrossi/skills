#!/usr/bin/env python3
"""Validate the portable structure of skills in this repository."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL_FILES = sorted(ROOT.glob("*/*/SKILL.md"))
FIELD = re.compile(r"^(name|description):\s*(.+?)\s*$", re.MULTILINE)


def frontmatter(text: str, path: Path) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: frontmatter must start on line 1")
    try:
        block = text.split("---\n", 2)[1]
    except IndexError as exc:
        raise ValueError(f"{path}: frontmatter is not closed") from exc
    return {key: value.strip('"\'') for key, value in FIELD.findall(block)}


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    try:
        fields = frontmatter(text, path)
    except ValueError as exc:
        return [str(exc)]

    expected = path.parent.name
    if fields.get("name") != expected:
        errors.append(f"{path}: name must equal directory name {expected!r}")
    if not fields.get("description"):
        errors.append(f"{path}: description is required")
    if "TODO" in text:
        errors.append(f"{path}: unfinished TODO found")

    metadata = path.parent / "agents" / "openai.yaml"
    if metadata.exists():
        meta_text = metadata.read_text(encoding="utf-8")
        if "display_name:" not in meta_text or "short_description:" not in meta_text:
            errors.append(f"{metadata}: display_name and short_description are required")
        if f"${expected}" not in meta_text:
            errors.append(f"{metadata}: default prompt must mention ${expected}")
    return errors


def main() -> int:
    if not SKILL_FILES:
        print("No skills found", file=sys.stderr)
        return 1
    errors = [error for path in SKILL_FILES for error in validate(path)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(SKILL_FILES)} skill(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
