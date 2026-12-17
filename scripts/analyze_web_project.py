#!/usr/bin/env python3
"""Read-only web project analyzer for M3E track routing & offline/CDN audits.

Usage:
  python scripts/analyze_web_project.py /path/to/project
  python scripts/analyze_web_project.py /path/to/project --format text
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

IGNORE_DIRS = {".git", "node_modules", "dist", "build", ".next", ".nuxt", ".venv", "__pycache__", ".cache"}
TEXT_EXTS = {".html", ".htm", ".css", ".scss", ".js", ".mjs", ".ts", ".tsx", ".jsx", ".vue", ".svelte", ".php"}
FONT_EXTS = {".woff2", ".woff", ".ttf", ".otf"}

CDN_RE = re.compile(
    r"https?://(?:fonts\.googleapis\.com|fonts\.gstatic\.com|unpkg\.com|cdn\.jsdelivr\.net|"
    r"cdnjs\.cloudflare\.com|esm\.sh|cdn\.skypack\.dev|ajax\.googleapis\.com)[^\s\"'<>)]*",
    re.IGNORECASE,
)


def analyze(root: Path) -> dict:
    report: dict = {
        "root": str(root.resolve()),
        "recommended_track": "Track A (Vanilla HTML/CSS/JS - offline default)",
        "track_reason": "No Material component package detected in package.json.",
        "dependencies": {},
        "token_namespaces": {"--md-sys-": 0, "--mtrl-": 0},
        "local_fonts": [],
        "cdn_leaks": [],
        "rtl_signals": {"detected": False, "physical_css_props": 0, "logical_css_props": 0},
        "antipattern_signals": {"backdrop_blur": 0, "outline_none": 0},
        "files_scanned": 0,
    }

    pkg_path = root / "package.json"
    if pkg_path.is_file():
        try:
            pkg = json.loads(pkg_path.read_text(encoding="utf-8", errors="ignore"))
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
            for key in ("material", "@material/web", "@angular/material", "react", "vue", "svelte", "solid-js", "tailwindcss", "vite"):
                if key in deps:
                    report["dependencies"][key] = deps[key]
            if "material" in deps:
                report["recommended_track"] = "Track B (floor/material - md3.io)"
                report["track_reason"] = f"Found 'material' ({deps['material']}) in package.json."
            elif "@material/web" in deps or "@angular/material" in deps:
                report["recommended_track"] = "Track C (Legacy @material/web or Angular Material)"
                report["track_reason"] = "Found legacy Material package in package.json; use hybrid Track A polyfills for M3E."
        except json.JSONDecodeError:
            report["dependencies"]["_error"] = "Invalid package.json"

    for path in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue

        rel = str(path.relative_to(root))
        ext = path.suffix.lower()

        if ext in FONT_EXTS:
            report["local_fonts"].append(rel)
            continue

        if ext not in TEXT_EXTS:
            continue

        report["files_scanned"] += 1
        text = path.read_text(encoding="utf-8", errors="ignore")

        report["token_namespaces"]["--md-sys-"] += text.count("--md-sys-")
        report["token_namespaces"]["--mtrl-"] += text.count("--mtrl-")

        for match in CDN_RE.findall(text):
            report["cdn_leaks"].append({"file": rel, "url": match})

        if re.search(r'dir\s*=\s*["\']rtl["\']|lang\s*=\s*["\'](fa|ar|he)|Vazirmatn', text, re.IGNORECASE):
            report["rtl_signals"]["detected"] = True

        if ext in {".css", ".scss", ".html", ".vue", ".svelte"}:
            report["rtl_signals"]["physical_css_props"] += len(re.findall(r"\b(?:margin|padding)-(?:left|right)\s*:", text))
            report["rtl_signals"]["logical_css_props"] += len(re.findall(r"\b(?:margin|padding|inset)-inline\b", text))
            report["antipattern_signals"]["backdrop_blur"] += len(re.findall(r"backdrop-filter\s*:\s*[^;]*blur", text))
            report["antipattern_signals"]["outline_none"] += len(re.findall(r"outline\s*:\s*(?:none|0)\b", text))

    return report


def format_text(r: dict) -> str:
    lines = [
        f"Project: {r['root']}",
        f"Files scanned: {r['files_scanned']}",
        f"Recommended Track: {r['recommended_track']} ({r['track_reason']})",
        f"Detected Dependencies: {r['dependencies'] or 'None'}",
        f"Token Usage: --md-sys-* ({r['token_namespaces']['--md-sys-']}), --mtrl-* ({r['token_namespaces']['--mtrl-']})",
        f"Local Fonts: {len(r['local_fonts'])} ({', '.join(r['local_fonts'][:5]) or 'none'})",
        f"Offline CDN Leaks: {len(r['cdn_leaks'])}",
    ]
    for leak in r["cdn_leaks"][:10]:
        lines.append(f"  [CDN LEAK] {leak['file']}: {leak['url']}")
    lines.extend([
        f"RTL Detected: {r['rtl_signals']['detected']} (logical props: {r['rtl_signals']['logical_css_props']}, physical left/right props: {r['rtl_signals']['physical_css_props']})",
        f"Anti-Pattern Flags: backdrop-filter blur={r['antipattern_signals']['backdrop_blur']}, outline:none={r['antipattern_signals']['outline_none']}",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze a web project for M3E track selection and offline compliance.")
    parser.add_argument("path", nargs="?", default=".", help="Project root directory")
    parser.add_argument("--format", choices=["json", "text"], default="json")
    args = parser.parse_args()

    result = analyze(Path(args.path))
    if args.format == "text":
        print(format_text(result))
    else:
        print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())