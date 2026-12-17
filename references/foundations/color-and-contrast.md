
# M3E Color System, Surface Hierarchy & Contrast (Web)

Material 3 Expressive uses **48 semantic color roles** generated from a single HCT seed color. Never hardcode raw hex values in component styles.

## 1. Surface Tonal Ladder (Replaces Shadows & Borders)

Use surface container steps—not drop shadows or nested 1px borders—to separate UI regions:

| Role Token | Light Tone | Dark Tone | Web Structural Role |
| --- | --- | --- | --- |
| `--md-sys-color-surface-container-lowest` | 100 | 4 | Highest-emphasis elevated cards, crisp content canvas inside tinted shells |
| `--md-sys-color-surface` | 98 | 6 | Default page background (`<body>`) |
| `--md-sys-color-surface-container-low` | 96 | 10 | Grouped list rows, secondary cards, elevated sheets |
| `--md-sys-color-surface-container` | 94 | 12 | Default cards, side navigation rails, docked toolbars |
| `--md-sys-color-surface-container-high` | 92 | 17 | Dialogs, search bars, floating toolbars, menus |
| `--md-sys-color-surface-container-highest` | 90 | 22 | Active filter tracks, prominent containers, tooltips/badges |
| `--md-sys-color-surface-dim` | 87 | 6 | Dimmed background behind modal surfaces or split panes |

## 2. Accent Pairing Rules (Strict Foreground/Background Matching)

Every container role MUST pair with its exact `on-*` counterpart:

| Container Role | Required Foreground | Expressive Usage |
| --- | --- | --- |
| `primary` | `on-primary` | Single highest-priority CTA per view (Filled button, active toggle) |
| `primary-container` | `on-primary-container` | FABs, hero callout banners, active nav rail pills |
| `secondary-container` | `on-secondary-container` | Connected button group active state, tonal buttons, active filter chips |
| `tertiary-container` | `on-tertiary-container` | Expressive highlight accent (badges, promotional callouts, secondary charts) |
| `error` / `error-container` | `on-error` / `on-error-container` | Destructive actions, inline validation banners, offline alerts |
| `*-fixed` / `*-fixed-dim` | `on-*-fixed` / `on-*-fixed-variant` | Brand elements that must keep identical lightness across Light and Dark modes (e.g., over photography or fixed-tone hero cards) |

## 3. Expressive Color Discipline

* **60 / 30 / 10 Rule:** ~60% neutral surface tones, ~30% secondary/tonal containers, ~10% saturated `primary` / `tertiary` focal points.
* **No Tinted Glassmorphism:** Never use `backdrop-filter: blur()` on cards or nav bars; use solid `surface-container-high` with `scrim` (`rgba(0,0,0,0.32)`) only behind modal dialogs/sheets.
* **Contrast Minimums (WCAG AA Release Gate):**
* Normal text (< 24px regular or < 18.66px bold): **≥ 4.5:1**
* Large text, icons, focus rings, input borders: **≥ 3:1**
* High-contrast mode (`@media (prefers-contrast: more)`): upgrade `--md-sys-color-outline` to `on-surface`, add explicit `1px solid` borders to tonal cards, and avoid subtle low-contrast disabled hints on interactive text.



## 4. State Layer Formula (Zero-Dependency CSS)

Do not compute dark/light hover hex variants manually. Layer `currentColor` using `color-mix()` or a `::before` pseudo-element:

```css
.m3e-interactive:hover  { background-image: linear-gradient(color-mix(in srgb, currentColor 8%, transparent), color-mix(in srgb, currentColor 8%, transparent)); }
.m3e-interactive:active { background-image: linear-gradient(color-mix(in srgb, currentColor 10%, transparent), color-mix(in srgb, currentColor 10%, transparent)); }

```
