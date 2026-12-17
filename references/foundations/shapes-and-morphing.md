
# M3E Shapes, Corner Scale & Offline SVG Shape Library

Material 3 Expressive uses **shape tension**—contrasting soft rounded pills, structured containers, and organic geometric shapes—to direct attention.

## 1. Expanded 8-Step Corner Hierarchy

| Token | Value | Primary Web Uses |
| --- | --- | --- |
| `--md-sys-shape-corner-none` | `0px` | Full-bleed edge banners, docked bars |
| `--md-sys-shape-corner-extra-small` | `4px` | Inner corners of grouped lists, split-button inner seam, text-field top/menu items |
| `--md-sys-shape-corner-small` | `8px` | Unselected connected button group items, chips, snackbars |
| `--md-sys-shape-corner-medium` | `12px` | Pressed button morph target, standard cards, tooltips |
| `--md-sys-shape-corner-large` | `16px` | Standard 56px FAB, navigation drawer active indicator, large cards |
| `--md-sys-shape-corner-large-increased` | `20px` | Outer corners of grouped settings lists, prominent feature containers |
| `--md-sys-shape-corner-extra-large` | `28px` | Dialogs, modal bottom sheets, 80px–96px FABs |
| `--md-sys-shape-corner-extra-large-increased` | `32px` | Hero bento panels, expanded onboarding sheets |
| `--md-sys-shape-corner-extra-extra-large` | `48px` | Full-bleed promotional hero surfaces |
| `--md-sys-shape-corner-full` | `9999px` | Resting buttons, selected button-group items, floating toolbars, search bars, pills |

## 2. Three Mandatory M3E Shape Morph Rules

1. **Press Morph (Pill → Squarer):** Pill buttons (`9999px`) tighten to `medium` (`12px`) while `:active`. Square/large FABs (`16px`) soften toward `extra-large` (`28px`) while `:active`.
2. **Selection Morph (Squared → Pill):** In Connected Button Groups and Toggle Icon Buttons, unselected options use `small` (`8px`) or `medium` (`12px`); selected options spring to `full` (`9999px`).
3. **Containment Rhythm (Grouped Lists):** Adjacent related items sit `2px` apart with `extra-small` (`4px`) inner corners and `large-increased` (`20px`) outer corners.

## 3. Offline Expressive Decorative Shapes (Zero-CDN Inline SVG)

Use M3E's organic polygon shapes selectively for **avatars, empty-state illustrations, badges, and loading indicators** (never as generic card wrappers). All paths below fit a `0 0 100 100` viewBox for direct `<svg>` or `<clipPath clipPathUnits="objectBoundingBox">` masking:

```html
<!-- Reusable Offline SVG Symbol / Clip Library (place once in body) -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <!-- Scalloped 8-lobe Cookie (Avatars, Loading Indicator) -->
    <clipPath id="m3e-shape-cookie" clipPathUnits="objectBoundingBox">
      <path d="M0.5,0.02 C0.59,0.02 0.65,0.10 0.73,0.13 C0.81,0.16 0.90,0.14 0.94,0.22 C0.98,0.30 0.94,0.39 0.96,0.47 C0.98,0.56 1.00,0.65 0.94,0.73 C0.88,0.81 0.80,0.82 0.73,0.87 C0.66,0.92 0.59,0.98 0.50,0.98 C0.41,0.98 0.34,0.92 0.27,0.87 C0.20,0.82 0.12,0.81 0.06,0.73 C0.00,0.65 0.02,0.56 0.04,0.47 C0.06,0.39 0.02,0.30 0.06,0.22 C0.10,0.14 0.19,0.16 0.27,0.13 C0.35,0.10 0.41,0.02 0.50,0.02 Z"/>
    </clipPath>

    <!-- Soft Clover / 4-Leaf (Feature Icon Seat) -->
    <clipPath id="m3e-shape-clover" clipPathUnits="objectBoundingBox">
      <path d="M0.50,0.04 C0.68,0.04 0.78,0.15 0.78,0.28 C0.78,0.33 0.76,0.38 0.73,0.42 C0.77,0.39 0.82,0.37 0.87,0.37 C0.95,0.37 0.98,0.44 0.98,0.50 C0.98,0.68 0.85,0.78 0.72,0.78 C0.67,0.78 0.62,0.76 0.58,0.73 C0.61,0.77 0.63,0.82 0.63,0.87 C0.63,0.95 0.56,0.98 0.50,0.98 C0.32,0.98 0.22,0.85 0.22,0.72 C0.22,0.67 0.24,0.62 0.27,0.58 C0.23,0.61 0.18,0.63 0.13,0.63 C0.05,0.63 0.02,0.56 0.02,0.50 C0.02,0.32 0.15,0.22 0.28,0.22 C0.33,0.22 0.38,0.24 0.42,0.27 C0.39,0.23 0.37,0.18 0.37,0.13 C0.37,0.05 0.44,0.04 0.50,0.04 Z"/>
    </clipPath>

    <!-- Arch (Media Cards, Portraits) -->
    <clipPath id="m3e-shape-arch" clipPathUnits="objectBoundingBox">
      <path d="M0.04,0.50 C0.04,0.20 0.24,0.02 0.50,0.02 C0.76,0.02 0.96,0.20 0.96,0.50 L0.96,0.88 C0.96,0.94 0.91,0.98 0.85,0.98 L0.15,0.98 C0.09,0.98 0.04,0.94 0.04,0.88 Z"/>
    </clipPath>

    <!-- Soft Burst / Badge (Promotions, Hero Badges) -->
    <clipPath id="m3e-shape-burst" clipPathUnits="objectBoundingBox">
      <path d="M0.50,0.01 L0.62,0.14 L0.80,0.08 L0.83,0.26 L0.99,0.34 L0.91,0.50 L0.99,0.66 L0.83,0.74 L0.80,0.92 L0.62,0.86 L0.50,0.99 L0.38,0.86 L0.20,0.92 L0.17,0.74 L0.01,0.66 L0.09,0.50 L0.01,0.34 L0.17,0.26 L0.20,0.08 L0.38,0.14 Z"/>
    </clipPath>
  </defs>
</svg>

```

Apply cleanly via CSS: `.m3e-avatar--cookie { clip-path: url(#m3e-shape-cookie); }`.
