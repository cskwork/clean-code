#!/usr/bin/env python3
"""Validate the clean-code skill package without third-party dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SKILL_FILE = ROOT / "skills" / "clean-code" / "SKILL.md"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LOCAL_LINK_PATTERN = re.compile(r"\[[^\]]+\]\((?!https?://|mailto:|#)([^)]+)\)")


class ValidationError(Exception):
    """Raised when the skill package violates a required invariant."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def parse_frontmatter(markdown: str) -> dict[str, str]:
    lines = markdown.splitlines()
    require(lines and lines[0].strip() == "---", "SKILL.md must start with YAML frontmatter")

    try:
        closing_index = lines[1:].index("---") + 1
    except ValueError as exc:
        raise ValidationError("SKILL.md frontmatter is not closed") from exc

    values: dict[str, str] = {}
    for line in lines[1:closing_index]:
        if not line or line[0].isspace() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def load_json(path: Path) -> Any:
    require(path.is_file(), f"Missing required file: {path.relative_to(ROOT)}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValidationError(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc


def validate_skill_markdown() -> None:
    require(SKILL_FILE.is_file(), "Missing SKILL.md")
    markdown = SKILL_FILE.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(markdown)

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")

    require(name == ROOT.name, f"Skill name '{name}' must match folder '{ROOT.name}'")
    require(bool(NAME_PATTERN.fullmatch(name)), "Skill name must use lowercase letters, digits, and single hyphens")
    require(1 <= len(name) <= 64, "Skill name must be 1-64 characters")
    require(bool(description), "Skill description is required")
    require(len(description) <= 1024, "Skill description must be at most 1024 characters")
    require(len(markdown.splitlines()) < 500, "SKILL.md should remain under 500 lines")

    for markdown_file in ROOT.rglob("*.md"):
        content = markdown_file.read_text(encoding="utf-8")
        for raw_target in LOCAL_LINK_PATTERN.findall(content):
            target = raw_target.split("#", 1)[0]
            if not target:
                continue
            resolved = (markdown_file.parent / target).resolve()
            require(resolved.exists(), f"Broken local link in {markdown_file.relative_to(ROOT)}: {raw_target}")


def validate_evals() -> None:
    evals = load_json(ROOT / "evals" / "evals.json")
    require(evals.get("skill_name") == ROOT.name, "evals.json skill_name must match the folder name")
    cases = evals.get("evals")
    require(isinstance(cases, list) and cases, "evals.json must contain a non-empty evals list")

    ids: set[Any] = set()
    for index, case in enumerate(cases, start=1):
        require(isinstance(case, dict), f"Eval #{index} must be an object")
        require(case.get("id") not in ids, f"Duplicate eval id: {case.get('id')}")
        ids.add(case.get("id"))
        require(bool(case.get("prompt")), f"Eval #{index} is missing prompt")
        require(bool(case.get("expected_output")), f"Eval #{index} is missing expected_output")

    triggers = load_json(ROOT / "evals" / "trigger-queries.json")
    require(triggers.get("skill_name") == ROOT.name, "trigger-queries.json skill_name must match the folder name")
    for key in ("should_trigger", "should_not_trigger"):
        entries = triggers.get(key)
        require(isinstance(entries, list) and entries, f"{key} must be a non-empty list")
        for index, entry in enumerate(entries, start=1):
            require(bool(entry.get("query")), f"{key} entry #{index} is missing query")
            require(bool(entry.get("reason")), f"{key} entry #{index} is missing reason")


def validate_openai_metadata() -> None:
    metadata_file = ROOT / "agents" / "openai.yaml"
    require(metadata_file.is_file(), "Missing agents/openai.yaml")
    metadata = metadata_file.read_text(encoding="utf-8")
    for required_text in ("interface:", "display_name:", "short_description:", "default_prompt:"):
        require(required_text in metadata, f"agents/openai.yaml is missing {required_text}")


def validate_required_files() -> None:
    required = [
        ROOT / "README.md",
        ROOT / "REFERENCES.md",
        ROOT / "LICENSE",
        ROOT / "references" / "characterization-tests.md",
        ROOT / "references" / "refactoring-heuristics.md",
        ROOT / "references" / "api-versioning.md",
        ROOT / "references" / "verification-and-reporting.md",
    ]
    for path in required:
        require(path.is_file(), f"Missing required file: {path.relative_to(ROOT)}")


def main() -> int:
    checks = [
        ("required files", validate_required_files),
        ("SKILL.md and links", validate_skill_markdown),
        ("evaluation fixtures", validate_evals),
        ("OpenAI metadata", validate_openai_metadata),
    ]

    try:
        for label, check in checks:
            check()
            print(f"PASS: {label}")
    except ValidationError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    print(f"PASS: {ROOT.name} skill package is structurally valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
