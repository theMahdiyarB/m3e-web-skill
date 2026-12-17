#!/usr/bin/env python3
"""Validate and package m3e-web-skill into dist/m3e-web-skill.zip."""

from __future__ import annotations

import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST_ZIP = ROOT / "dist" / "m3e-web-skill.zip"
ARCHIVE_PREFIX = "m3e-web"

INCLUDE_ROOT_FILES = {"SKILL.md", "AGENTS.md", "README.md", "LICENSE", "NOTICE.md"}
INCLUDE_DIRS = {"references", "scripts", "templates", "tests"}
EXCLUDE_PARTS = {".git", "__pycache__", ".venv", "dist"}

def main() -> int:
    check = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_skill.py")])
    if check.returncode != 0:
        print("Aborting zip creation due to validation errors.", file=sys.stderr)
        return check.returncode

    DIST_ZIP.parent.mkdir(parents=True, exist_ok=True)
    added = 0

    with zipfile.ZipFile(DIST_ZIP, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for name in sorted(INCLUDE_ROOT_FILES):
            f = ROOT / name
            if f.is_file():
                zf.write(f, f"{ARCHIVE_PREFIX}/{name}")
                added += 1

        for folder in sorted(INCLUDE_DIRS):
            base = ROOT / folder
            if not base.is_dir():
                continue
            for path in sorted(base.rglob("*")):
                if not path.is_file():
                    continue
                if any(part in EXCLUDE_PARTS for part in path.parts) or path.suffix in {".pyc", ".pyo"}:
                    continue
                rel = path.relative_to(ROOT).as_posix()
                zf.write(path, f"{ARCHIVE_PREFIX}/{rel}")
                added += 1

    print(f"[OK] Packed {added} files into {DIST_ZIP}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
