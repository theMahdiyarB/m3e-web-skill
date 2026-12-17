
# M3E Adaptive Web Layout & Canonical Panes

Never stretch a mobile single-column layout across desktop monitors. Adapt navigation and pane counts across Material's **5 official window width classes**.

## 1. Five Window Width Classes (CSS Breakpoints)

| Width Class | Viewport Range | Margins | Columns | Navigation Chrome | Canonical Structure |
| --- | --- | --- | --- | --- | --- |
| **Compact** | `< 600px` | `16px` | 4 | Short Navigation Bar (bottom) + Floating Toolbar | Single pane; sheets/dialogs are full-width or bottom-docked |
| **Medium** | `600px – 839px` | `24px` | 8 | Collapsed Navigation Rail (`80px` inline-start) | Single pane with generous cards or 2-column feed grid |
| **Expanded** | `840px – 1199px` | `24px` | 12 | Wide Navigation Rail (collapsible `80px ↔ 220px`) | 2 panes: List-Detail (`360px` + `1fr`) or Supporting Pane (`1fr` + `320px`) |
| **Large** | `1200px – 1599px` | `24px` | 12 | Expanded Wide Navigation Rail (`220px`) | 2–3 panes with `max-inline-size` reading measure (`65ch–75ch`) |
| **Extra Large** | `≥ 1600px` | `24px` | 12 | Expanded Wide Navigation Rail (`240px`) | Centered multi-pane workspace (`max-inline-size: 1680px`)—no infinite horizontal stretching |

## 2. Offline Adaptive App Shell (CSS Grid + Logical Properties)

```css
.m3e-shell {
  display: grid;
  min-block-size: 100dvh;
  background: var(--md-sys-color-surface);
  color: var(--md-sys-color-on-surface);
  grid-template-columns: 1fr;
  grid-template-rows: auto 1fr auto;
  grid-template-areas:
    "topbar"
    "main"
    "nav";
}

.m3e-shell__topbar { grid-area: topbar; }
.m3e-shell__nav    { grid-area: nav; background: var(--md-sys-color-surface-container); }
.m3e-shell__main   { grid-area: main; padding: 16px; container-type: inline-size; }

/* Medium+: Move Short Nav Bar to Leading-Edge Navigation Rail */
@media (min-width: 600px) {
  .m3e-shell {
    grid-template-columns: 80px 1fr;
    grid-template-rows: auto 1fr;
    grid-template-areas:
      "nav topbar"
      "nav main";
  }
  .m3e-shell__main { padding: 24px; }
}

/* Large+: Expand to Wide Navigation Rail */
@media (min-width: 1200px) {
  .m3e-shell {
    grid-template-columns: 220px 1fr;
  }
}

/* Canonical List-Detail Pane Pattern */
.m3e-list-detail {
  display: grid;
  gap: 24px;
  grid-template-columns: 1fr;
}
@media (min-width: 840px) {
  .m3e-list-detail {
    grid-template-columns: minmax(300px, 380px) 1fr;
    align-items: start;
  }
}

```

## 3. Container Queries for Reusable Cards

Use `@container` (not viewport `@media`) inside components so a card adapts smoothly whether placed in a 320px supporting pane or an 800px main pane:

```css
@container (min-width: 520px) {
  .m3e-stat-grid { grid-template-columns: repeat(3, 1fr); }
}

```
