
# M3E Typography, Variable Fonts & RTL Rules (Web)

M3 Expressive doubles the baseline M3 type scale into **15 Baseline roles** + **15 Emphasized roles** to create unmistakable editorial hierarchy without adding extra containers.

## 1. When to Use Baseline vs. Emphasized

| Scale Group | Baseline Role (Default) | Emphasized Role (M3E Expressive) |
| --- | --- | --- |
| **Display** (`57 / 45 / 36px`) | Editorial subtitles, spacious landing copy | **Single hero numeral/KPI** or splash headline (weight `600`) |
| **Headline** (`32 / 28 / 24px`) | Standard section headers | Flexible top app bar titles, modal headers (weight `600`) |
| **Title** (`22 / 16 / 14px`) | List item titles, secondary panel labels | Card titles, active tab labels, grouped-list headers (weight `700`) |
| **Body** (`16 / 14 / 12px`) | Long-form paragraphs, descriptions | Key inline values, highlighted status text (weight `500`) |
| **Label** (`14 / 12 / 11px`) | Inactive nav items, captions, metadata | **Buttons, active nav items, badges, split buttons** (weight `700`) |

## 2. Offline Self-Hosted Font Loading (Zero CDN)

Place WOFF2 variable fonts locally (e.g., `./assets/fonts/`) and declare `@font-face` with `font-display: swap`:

```css
@font-face {
  font-family: "Google Sans Flex";
  src: url("../assets/fonts/GoogleSansFlex-Variable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "Vazirmatn";
  src: url("../assets/fonts/Vazirmatn-Variable.woff2") format("woff2");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
}

```

If no local font files are bundled, rely cleanly on the system UI stack in `templates/m3e-tokens.css`—never add a `<link href="https://fonts.googleapis.com/...">` tag.

## 3. Variable Font & Numeric Rules

* **Tabular numerals for dynamic values:** Always set `font-variant-numeric: tabular-nums;` on counters, prices, timers, KPI stat tiles, and table numbers so digits do not jitter on updates.
* **Optical sizing:** Enable `font-optical-sizing: auto;` so variable faces sharpen strokes at 12px–14px and tighten tracking at 36px–57px.
* **Weight transitions:** Animate `font-weight` (e.g., `500 → 700` on active nav items) using `fast-effects`, never `fast-spatial`, to avoid glyph reflow jitter.

## 4. RTL & Non-Latin Script Safety (Persian, Arabic, Hebrew)

* **NEVER apply positive `letter-spacing` to Arabic/Persian scripts** (`letter-spacing: 0;` required on `[dir="rtl"]` or `:lang(fa), :lang(ar)`), as tracking disconnects cursive ligatures.
* **Line-height headroom:** Increase body `line-height` by `+0.15` to `+0.2` (e.g., `1.65–1.75`) for Persian/Arabic text so ascenders, dots, and diacritics never clip inside buttons or chips.
* **Fluid scaling:** Define all font sizes in `rem` (never `px`) so browser 200% zoom and user root font preferences work automatically without overflowing fixed-height containers (`min-block-size`, never hard `height`).
