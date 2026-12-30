#!/usr/bin/env python3
"""Basic deterministic checks for the Skill Architect package."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    "SKILL.md",
    "README.md",
    "references/engineering-standard.md",
    "references/requirements-interview-guide.md",
    "references/testing-standard.md",
    "references/platform-adaptation.md",
    "templates/requirements-spec.md",
    "templates/architecture-blueprint.md",
    "templates/test-case.yaml",
    "templates/test-report.md",
]

errors = []
for rel in required:
    if not (ROOT / rel).is_file():
        errors.append(f"Missing required file: {rel}")

skill = ROOT / "SKILL.md"
if skill.exists():
    content = skill.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append("SKILL.md must begin with YAML frontmatter.")
    if not re.search(r"(?m)^name:\s*\S+", content):
        errors.append("Missing non-empty name field.")
    if not re.search(r"(?m)^description:\s*>?\s*$", content) and not re.search(
        r"(?m)^description:\s*\S+", content
    ):
        errors.append("Missing description field.")
    for heading in ("Mission", "Requirements interview", "Validation", "Final delivery"):
        if heading.lower() not in content.lower():
            errors.append(f"Expected section/content not found: {heading}")

if errors:
    print("RED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("GREEN: basic package structure and metadata checks passed.")
print("Note: this is static validation only; it does not prove model behavior.")
