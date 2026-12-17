#!/usr/bin/env python3
"""Validate m3e-web-skill structure, frontmatter, links, and line budgets."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_SKILL_LINES = 350
MAX_REF_LINES = 420

def validate() -> list[str]:
    errors: list[str] = []
    skill_md = ROOT / "SKILL.md"
    if not skill_md.is_file():
        return ["Missing root SKILL.md"]

    content = skill_md.read_text(encoding="utf-8")
    lines = content.splitlines()

    if len(lines) > MAX_SKILL_LINES:
        errors.append(f"SKILL.md exceeds budget ({len(lines)} > {MAX_SKILL_LINES} lines)")

    if not content.startswith("---\n"):
        errors.append("SKILL.md missing YAML frontmatter")
    else:
        fm = content.split("---\n", 2)[1]
        if not re.search(r"^name:\s*m3e-web\s*$", fm, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'name: m3e-web'")
        if not re.search(r"^description:", fm, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'description'")

    refs = set(re.findall(r"`((?:references|templates|scripts)/[a-zA-Z0-9_./-]+)`", content))
    for rel in sorted(refs):
        target = ROOT / rel
        if not target.is_file():
            errors.append(f"Broken reference in SKILL.md: {rel}")

    for md in (ROOT / "references").rglob("*.md"):
        count = len(md.read_text(encoding="utf-8").splitlines())
        if count > MAX_REF_LINES:
            errors.append(f"{md.relative_to(ROOT)} exceeds {MAX_REF_LINES} lines ({count})")

    for tpl in (ROOT / "templates").rglob("*"):
        if tpl.is_file():
            txt = tpl.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"https?://(?:fonts\.googleapis|unpkg\.com|cdn\.jsdelivr|cdnjs\.)", txt):
                errors.append(f"CDN leak detected in template: {tpl.relative_to(ROOT)}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"[FAIL] {error}", file=sys.stderr)
        return 1
    print("[PASS] m3e-web-skill validated: frontmatter, links, line budgets, and offline templates OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
