---
name: m3e-web
description: >-
  Design, build, modernize, and audit web interfaces using Google Material 3
  Expressive (M3E) guidelines. Offline-first (zero CDN dependencies), semantic
  --md-sys-* tokens, CSS spring physics, adaptive layouts, RTL/i18n, and WCAG AA
  accessibility. Defaults to Vanilla HTML/CSS/JS (Track A) with opt-in support
  for floor/material (Track B) and legacy @material/web (Track C).
---

# Material 3 Expressive (M3E) — Offline-First Web Skill

Build web UIs that apply **Material 3 Expressive** with architectural discipline: clear hierarchy, semantic color roles, spring-based motion, intentional shape tension, complete UI states, and strict accessibility—working **100% offline with zero external CDN requests**.

## Hard Constraints (Non-Negotiable)

1. **Zero CDN / Offline-First:**
   - NEVER link external CDNs (`fonts.googleapis.com`, `unpkg.com`, `jsdelivr.net`, `cdnjs.cloudflare.com`, external icon fonts, or remote image URLs) in HTML or CSS.
   - Use local self-hosted WOFF2 fonts (`@font-face` pointing to local `./assets/fonts/`), or clean system UI stacks.
   - Render icons exclusively via **inline `<svg>`** or a local SVG `<symbol>` sprite (24×24 viewBox, `fill="currentColor"`, `aria-hidden="true"` when decorative).
2. **Track Routing (Default = Track A):**
   - **Track A (Default — Pure Vanilla HTML/CSS/JS):** Zero-dependency semantic HTML + `--md-sys-*` CSS tokens (`templates/m3e-tokens.css`) + minimal ES module JS. Always default here for new projects or when no M3 library is detected.
   - **Track B (`floor/material` / `md3.io`):** Use ONLY if `material` (from `github.com/floor/material`) is already installed in `package.json` or explicitly requested. Uses `--mtrl-*` tokens and selective CSS imports. Never mix `--md-sys-*` and `--mtrl-*` in the same file.
   - **Track C (Legacy `@material/web` or Angular Material):** Use ONLY when maintaining an existing app using those packages. `@material/web` is in maintenance mode and lacks native M3E components—polyfill missing M3E patterns via Track A CSS.
3. **Expressive With Restraint:**
   - Expressiveness (bolder color contrast, emphasized type, contrasting shapes, spatial bounce) exists to accelerate recognition and hierarchy—not to turn every screen into a carnival.
   - Limit each viewport to **one primary focal moment** (e.g., a hero display numeral, primary FAB/split button, or key tonal container).

---

## Execution Workflow (Follow in Order)

1. **Reconnaissance:** Inspect the workspace (or run `python scripts/analyze_web_project.py .`) to detect:
   - Existing Track (A, B, or C), CSS framework, local fonts, and `dir="rtl"` / language needs.
   - Existing design tokens so you reuse them rather than inventing parallel variables.
2. **Structure Before Style:**
   - Define the user task, primary action, and information hierarchy first.
   - Choose the adaptive layout structure across Material's 5 width classes (`Compact <600px`, `Medium 600–839px`, `Expanded 840–1199px`, `Large 1200–1599px`, `Extra Large ≥1600px`) using CSS `@media` / `@container` queries.
3. **Load Only Needed References:**
   - Open 1–3 focused files from the Routing Table below matching the current task. Do not bulk-read the entire `references/` tree.
4. **Implement All States & M3E Replacements:**
   - Check `references/components/deprecation-map.md` so you never emit retired M3 patterns (e.g., use Connected Button Groups instead of Segmented Buttons; Floating/Docked Toolbars instead of Bottom App Bars).
   - Always implement: **default, hover, focus-visible, active/pressed, disabled, loading, empty, error, and recovery/retry** states. Keep valid data visible during refresh.
5. **Verify Before Finishing:**
   - Confirm: zero external URLs/CDNs, semantic HTML landmarks/buttons, visible focus rings, `≥48×48px` touch targets, `prefers-reduced-motion` fallback, `prefers-contrast: more` legibility, and CSS logical properties (`margin-inline`, `padding-inline`, `inset-inline`) for RTL safety.
   - Report only checks you actually ran or verified in code.

---

## Anti-"Fake Material" Rules

| NEVER Do (AI Anti-Patterns) | ALWAYS Do (Authentic M3E Web) |
| :--- | :--- |
| Glassmorphism (`backdrop-filter: blur()`), neon glows, or decorative gradients on cards | Solid tonal surface hierarchy (`surface-container-lowest` → `highest`) |
| Wrapping every section in nested rounded cards with 1px gray borders | Group logically with spacing, surface tone shifts, or 2px-gap grouped lists |
| Turning every button, badge, and input into identical full pills | Contrast shapes intentionally (pill action buttons morphing squarer on press; structured containers) |
| Arbitrary hex values (`#4f46e5`, `#f3f4f6`) in component CSS | Semantic tokens (`var(--md-sys-color-primary)`, `var(--md-sys-color-surface-container)`) |
| `ease-in-out` or `linear` on interactive M3E transitions | Spatial springs for position/size/radius; Effects springs (zero bounce) for color/opacity |
| Using `left`/`right`/`margin-left` for directional layout | CSS logical properties (`inline-start`, `inline-end`, `margin-inline`, `border-start-start-radius`) |
| Stretching a mobile single-column layout across a 1440px desktop screen | Switch navigation (`Short Nav Bar` → `Wide Nav Rail`) and use multi-pane canonical layouts |
| Skeleton loaders on unpredictable/fast loads or blanking valid content on refresh | Real progress (`wavy-progress`) when measurable; morphing loader when indeterminate; non-blocking refresh |

---

## Reference Routing Table (Progressive Disclosure)

Load only the file(s) required for the user's request:

| Task / Topic | File to Read |
| :--- | :--- |
| Drop-in offline CSS variables (color, type, shape, springs) | `templates/m3e-tokens.css` |
| Vanilla HTML/CSS/JS component recipes (Track A) | `references/tracks/track-vanilla-css.md` |
| Retired M3 components → M3E replacements | `references/components/deprecation-map.md` |
| Spring physics values, CSS `linear()` curves, reduced motion | `references/foundations/motion-css-springs.md` |
| Color roles (48 tokens), surface containers, dark & high-contrast | `references/foundations/color-and-contrast.md` |
| 15 base + 15 emphasized type styles, variable fonts, RTL | `references/foundations/typography-web.md` |
| 8 corner tokens, 35 decorative SVG shapes, shape morphing | `references/foundations/shapes-and-morphing.md` |
| 5 width classes, multi-pane layouts, responsive navigation | `references/foundations/adaptive-layout.md` |
| Choosing components by behavior (37 M3E components) | `references/components/selection-matrix.md` |
| Loading, skeletons, empty, error, offline, and retry states | `references/components/states-and-recovery.md` |
| Keyboard nav, ARIA, focus rings, touch targets, WCAG AA | `references/components/accessibility-web.md` |
| Complete web screen blueprints (dashboard, settings, forms) | `references/patterns/screen-patterns.md` |
| Existing `floor/material` (`md3.io`) project (Track B) | `references/tracks/track-floor-material.md` |
| Existing `@material/web` / Angular Material project (Track C) | `references/tracks/track-legacy-mwc.md` |
