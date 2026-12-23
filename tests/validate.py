#!/usr/bin/env python3
"""Validate the skill: frontmatter, checklist completeness, credit."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/non-designer-design/SKILL.md"
CHECKLIST = ROOT / "skills/non-designer-design/references/checklist-120.md"

errors = []

skill = SKILL.read_text(encoding="utf-8")
if not skill.startswith("---"):
    errors.append("SKILL.md must start with frontmatter")
else:
    front = skill.split("---", 2)[1]
    if not re.search(r"^name:\s*non-designer-design\s*$", front, re.M):
        errors.append("frontmatter name must be non-designer-design")
    if not re.search(r"^description:\s*\S", front, re.M):
        errors.append("frontmatter description is missing")

for needle in ("kawai_design", "2134785925137977670", "未確認"):
    if needle not in skill:
        errors.append(f"SKILL.md is missing required credit/marker: {needle}")

PRINCIPLES = ROOT / "skills/non-designer-design/references/principles-map.md"
if not PRINCIPLES.exists():
    errors.append("references/principles-map.md is missing")
else:
    principles = PRINCIPLES.read_text(encoding="utf-8")
    for needle in ("KAWAI", "Robin Williams", "Tufte", "Nielsen", "WCAG"):
        if needle not in principles:
            errors.append(f"principles-map.md is missing source: {needle}")

checklist = CHECKLIST.read_text(encoding="utf-8")
numbers = [int(n) for n in re.findall(r"^- \[ \] (\d{3}) ", checklist, re.M)]
if numbers != list(range(1, 121)):
    errors.append(
        f"checklist must contain items 001-120 in order, got {len(numbers)} items"
    )
areas = re.findall(r"^## (\d+)\. ", checklist, re.M)
if [int(a) for a in areas] != list(range(1, 13)):
    errors.append(f"checklist must contain 12 areas, got {areas}")

for name in ("README.md", "README.ja.md"):
    text = (ROOT / name).read_text(encoding="utf-8")
    if "kawai_design" not in text:
        errors.append(f"{name} is missing source credit")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("OK: frontmatter, 120 items in 12 areas, credit present")
