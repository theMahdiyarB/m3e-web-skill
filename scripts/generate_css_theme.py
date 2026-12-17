#!/usr/bin/env python3
"""Offline M3E CSS Theme Generator (Track A --md-sys-* or Track B --mtrl-*).

Usage:
  python scripts/generate_css_theme.py --seed #4552B5 --output test-theme.css
  python scripts/generate_css_theme.py --seed #006A6A --prefix mtrl
"""

from __future__ import annotations

import argparse
import math
import sys
from collections.abc import Callable
from pathlib import Path


def _cbrt(x: float) -> float:
    return math.copysign(abs(x) ** (1.0 / 3.0), x)


def hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"Invalid hex color: {hex_color}")
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def rgb_to_hex(r: float, g: float, b: float) -> str:
    clamp = lambda x: max(0, min(255, int(round(x * 255.0))))
    return f"#{clamp(r):02X}{clamp(g):02X}{clamp(b):02X}"


def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _linear_to_srgb(c: float) -> float:
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055


def rgb_to_oklch(r: float, g: float, b: float) -> tuple[float, float, float]:
    lr, lg, lb = _srgb_to_linear(r), _srgb_to_linear(g), _srgb_to_linear(b)
    l = 0.4122214708 * lr + 0.5363325363 * lg + 0.0514459929 * lb
    m = 0.2119034982 * lr + 0.6806995451 * lg + 0.1073969566 * lb
    s = 0.0883024619 * lr + 0.2817188376 * lg + 0.6299787005 * lb

    l_, m_, s_ = _cbrt(l), _cbrt(m), _cbrt(s)
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    b_ = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_

    C = math.hypot(a, b_)
    H = (math.degrees(math.atan2(b_, a)) + 360.0) % 360.0
    return L, C, H


def oklch_to_rgb_gamut(L: float, C: float, H: float) -> tuple[float, float, float]:
    rad = math.radians(H)
    cos_h, sin_h = math.cos(rad), math.sin(rad)

    def convert(chroma: float) -> tuple[float, float, float]:
        a, b_ = chroma * cos_h, chroma * sin_h
        l_ = L + 0.3963377774 * a + 0.2158037573 * b_
        m_ = L - 0.1055613458 * a - 0.0638541728 * b_
        s_ = L - 0.0894841775 * a - 1.2914855480 * b_
        l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
        lr = +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
        lg = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
        lb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
        return lr, lg, lb

    low, high = 0.0, C
    lr, lg, lb = convert(C)
    if not (0.0 <= min(lr, lg, lb) and max(lr, lg, lb) <= 1.0):
        for _ in range(14):
            mid = (low + high) / 2.0
            tr, tg, tb = convert(mid)
            if 0.0 <= min(tr, tg, tb) and max(tr, tg, tb) <= 1.0:
                low = mid
                lr, lg, lb = tr, tg, tb
            else:
                high = mid
        lr, lg, lb = convert(low)

    return _linear_to_srgb(lr), _linear_to_srgb(lg), _linear_to_srgb(lb)


def tone_oklch(hue: float, chroma: float, tone: int) -> str:
    """Map Material Tone (0-100) to sRGB hex using perceptual OKLCH lightness."""
    L = max(0.0, min(1.0, (tone / 100.0) ** 0.85))
    envelope = math.sin(math.pi * (tone / 100.0)) ** 0.7 if 0 < tone < 100 else 0.0
    r, g, b = oklch_to_rgb_gamut(L, chroma * max(0.25, envelope), hue)
    return rgb_to_hex(r, g, b)


def build_palettes_oklch(seed_hex: str) -> dict[str, Callable[[int], str]]:
    _, C, H = rgb_to_oklch(*hex_to_rgb(seed_hex))
    base_c = max(0.09, min(0.18, C))
    return {
        "primary": lambda t: tone_oklch(H, base_c, t),
        "secondary": lambda t: tone_oklch(H, base_c * 0.36, t),
        "tertiary": lambda t: tone_oklch((H + 60.0) % 360.0, base_c * 0.55, t),
        "neutral": lambda t: tone_oklch(H, 0.012, t),
        "neutral_variant": lambda t: tone_oklch(H, 0.024, t),
        "error": lambda t: tone_oklch(25.0, 0.17, t),
    }


def build_palettes_hct(seed_hex: str) -> tuple[dict[str, Callable[[int], str]], str]:
    """Use materialyoucolor (HCT) if installed; otherwise fall back to OKLCH."""
    try:
        from materialyoucolor.hct import Hct  # type: ignore
        from materialyoucolor.palettes.tonal_palette import TonalPalette  # type: ignore

        argb = 0xFF000000 | int(seed_hex.lstrip("#"), 16)
        hct = Hct.from_int(argb)
        p = TonalPalette.from_hue_and_chroma(hct.hue, max(48.0, hct.chroma))
        s = TonalPalette.from_hue_and_chroma(hct.hue, 16.0)
        tr = TonalPalette.from_hue_and_chroma((hct.hue + 60.0) % 360.0, 24.0)
        n = TonalPalette.from_hue_and_chroma(hct.hue, 4.0)
        nv = TonalPalette.from_hue_and_chroma(hct.hue, 8.0)
        err = TonalPalette.from_hue_and_chroma(25.0, 84.0)
        to_hex = lambda val: f"#{val & 0xFFFFFF:06X}"
        return (
            {
                "primary": lambda t: to_hex(p.tone(t)),
                "secondary": lambda t: to_hex(s.tone(t)),
                "tertiary": lambda t: to_hex(tr.tone(t)),
                "neutral": lambda t: to_hex(n.tone(t)),
                "neutral_variant": lambda t: to_hex(nv.tone(t)),
                "error": lambda t: to_hex(err.tone(t)),
            },
            "materialyoucolor (HCT)",
        )
    except Exception:
        return build_palettes_oklch(seed_hex), "built-in OKLCH (zero-dependency)"


def map_m3e_roles(
    pal: dict[str, Callable[[int], str]],
) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    p, s, tr = pal["primary"], pal["secondary"], pal["tertiary"]
    n, nv, e = pal["neutral"], pal["neutral_variant"], pal["error"]

    light = {
        "primary": p(40),
        "on-primary": p(100),
        "primary-container": p(90),
        "on-primary-container": p(30),
        "secondary": s(40),
        "on-secondary": s(100),
        "secondary-container": s(90),
        "on-secondary-container": s(30),
        "tertiary": tr(40),
        "on-tertiary": tr(100),
        "tertiary-container": tr(90),
        "on-tertiary-container": tr(30),
        "error": e(40),
        "on-error": e(100),
        "error-container": e(90),
        "on-error-container": e(30),
        "surface": n(98),
        "surface-dim": n(87),
        "surface-bright": n(98),
        "surface-container-lowest": n(100),
        "surface-container-low": n(96),
        "surface-container": n(94),
        "surface-container-high": n(92),
        "surface-container-highest": n(90),
        "on-surface": n(10),
        "on-surface-variant": nv(30),
        "outline": nv(50),
        "outline-variant": nv(80),
        "inverse-surface": n(20),
        "inverse-on-surface": n(95),
        "inverse-primary": p(80),
        "scrim": "#000000",
        "shadow": "#000000",
    }

    fixed = {
        "primary-fixed": p(90),
        "primary-fixed-dim": p(80),
        "on-primary-fixed": p(10),
        "on-primary-fixed-variant": p(30),
        "secondary-fixed": s(90),
        "secondary-fixed-dim": s(80),
        "on-secondary-fixed": s(10),
        "on-secondary-fixed-variant": s(30),
        "tertiary-fixed": tr(90),
        "tertiary-fixed-dim": tr(80),
        "on-tertiary-fixed": tr(10),
        "on-tertiary-fixed-variant": tr(30),
    }

    dark = {
        "primary": p(80),
        "on-primary": p(20),
        "primary-container": p(30),
        "on-primary-container": p(90),
        "secondary": s(80),
        "on-secondary": s(20),
        "secondary-container": s(30),
        "on-secondary-container": s(90),
        "tertiary": tr(80),
        "on-tertiary": tr(20),
        "tertiary-container": tr(30),
        "on-tertiary-container": tr(90),
        "error": e(80),
        "on-error": e(20),
        "error-container": e(30),
        "on-error-container": e(90),
        "surface": n(6),
        "surface-dim": n(6),
        "surface-bright": n(24),
        "surface-container-lowest": n(4),
        "surface-container-low": n(10),
        "surface-container": n(12),
        "surface-container-high": n(17),
        "surface-container-highest": n(22),
        "on-surface": n(90),
        "on-surface-variant": nv(80),
        "outline": nv(60),
        "outline-variant": nv(30),
        "inverse-surface": n(90),
        "inverse-on-surface": n(20),
        "inverse-primary": p(40),
    }

    return light, dark, fixed


def render_css(seed: str, prefix: str, engine: str, light: dict, dark: dict, fixed: dict) -> str:
    fmt = lambda items, indent="  ": "\n".join(
        f"{indent}--{prefix}-color-{k}: {v};" for k, v in items.items()
    )
    return f"""/* Generated by m3e-web-skill/scripts/generate_css_theme.py
 * Seed: {seed.upper()} | Prefix: --{prefix}-color-* | Engine: {engine}
 */

:root {{
  color-scheme: light dark;
{fmt(light)}
{fmt(fixed)}
}}

@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
{fmt(dark, "    ")}
  }}
}}

:root[data-theme="dark"] {{
{fmt(dark)}
}}

@media (prefers-contrast: more) {{
  :root {{
    --{prefix}-color-outline: var(--{prefix}-color-on-surface);
    --{prefix}-color-outline-variant: var(--{prefix}-color-on-surface-variant);
  }}
}}
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate offline M3E CSS theme tokens from a seed hex color.")
    parser.add_argument("--seed", required=True, help="Seed hex color (e.g. #4552B5)")
    parser.add_argument("--prefix", default="md-sys", choices=["md-sys", "mtrl"], help="Token namespace prefix")
    parser.add_argument("--output", help="Optional output CSS file path (prints to stdout if omitted)")
    args = parser.parse_args()

    palettes, engine = build_palettes_hct(args.seed)
    light, dark, fixed = map_m3e_roles(palettes)
    css = render_css(args.seed, args.prefix, engine, light, dark, fixed)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(css, encoding="utf-8")
        print(f"Wrote M3E theme ({engine}) to {out_path}")
    else:
        sys.stdout.write(css)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())