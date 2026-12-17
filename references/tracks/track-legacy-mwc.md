
# Track C: Legacy `@material/web` & Angular Material Maintenance

**Use ONLY when maintaining an existing codebase that already depends on `@material/web` or `@angular/material`.**

## 1. Platform Reality Check (Do Not Assume M3E Parity)

* **`@material/web` (`material-components/material-web`, v2.5.0):** Officially in **maintenance mode**. Implements baseline M3 (buttons, checkboxes, chips, dialogs, FABs, icon buttons, lists, menus, progress, radios, selects, sliders, switches, tabs, text fields) using `--md-sys-*` tokens, but **does NOT ship M3 Expressive components** (no Connected Button Groups, Split Buttons, Floating Toolbars, FAB Menus, Wavy Progress, or Morphing Loading Indicators).
* **Angular Material:** Actively maintained with M3 theming (`mat.theme()`), but lags behind Compose M3E on expressive spring components.

## 2. Safe Modernization Strategy (Hybrid Polyfill)

1. **Keep existing `--md-sys-*` tokens:** `@material/web` and Track A share the exact `--md-sys-*` naming convention. Append the new M3E tokens (the 3 increased corner radii + `--md-sys-motion-spring-*` curves + emphasized font weights from `templates/m3e-tokens.css`) directly to `:root`.
2. **Polyfill missing M3E components using Track A CSS:** Build Connected Button Groups, Split Buttons, Floating Toolbars, Grouped Lists, and Morphing Loaders using `references/tracks/track-vanilla-css.md`—they inherit `--md-sys-color-*` automatically from the existing `@material/web` theme.
3. **Never import external icon fonts:** If a legacy app links `fonts.googleapis.com/icon?family=Material+Symbols`, replace icons with local inline `<svg slot="icon">` inside `<md-icon>` to guarantee full offline operation.
