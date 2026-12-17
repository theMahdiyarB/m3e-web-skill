
# Track A: Offline Vanilla HTML/CSS/JS M3E Recipes

Zero frameworks. Zero CDNs. Requires only `templates/m3e-tokens.css`.
All examples use CSS logical properties (`inline`, `block`) for native LTR/RTL support.

---

## 1. Morphing Expressive Pill Button (5 Sizes + Press Shape Morph)

M3E buttons rest as full pills (`9999px`) and **tighten their corners** on `:active` (pressed) using `fast-spatial`.

```html
<button class="m3e-btn m3e-btn--filled m3e-btn--md" type="button">
  <svg class="m3e-icon" viewBox="0 0 24 24" aria-hidden="true">
    <path fill="currentColor" d="M11 13H5v-2h6V5h2v6h6v2h-6v6h-2z"/>
  </svg>
  <span>Create project</span>
</button>

```

```css
.m3e-btn {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-block-size: 48px; /* Enforces >=48px touch target */
  padding-inline: 24px;
  border: 0;
  border-radius: var(--md-sys-shape-corner-full);
  font-family: var(--md-ref-typeface-plain);
  font-size: var(--md-sys-typescale-label-large-size);
  font-weight: var(--md-sys-typescale-emphasized-label-weight);
  cursor: pointer;
  user-select: none;
  overflow: hidden;
  transition:
    border-radius var(--md-sys-motion-spring-fast-spatial-duration)
                  var(--md-sys-motion-spring-fast-spatial-easing),
    transform var(--md-sys-motion-spring-fast-spatial-duration)
              var(--md-sys-motion-spring-fast-spatial-easing),
    background-color var(--md-sys-motion-spring-fast-effects-duration)
                     var(--md-sys-motion-spring-fast-effects-easing);
}

/* State Layer Overlay (no color math needed) */
.m3e-btn::before {
  content: "";
  position: absolute;
  inset: 0;
  background-color: currentColor;
  opacity: 0;
  pointer-events: none;
  transition: opacity var(--md-sys-motion-spring-fast-effects-duration)
                      var(--md-sys-motion-spring-fast-effects-easing);
}

.m3e-btn:hover::before { opacity: var(--md-sys-state-hover-opacity); }
.m3e-btn:focus-visible { outline: 3px solid var(--md-sys-color-secondary); outline-offset: 2px; }
.m3e-btn:focus-visible::before { opacity: var(--md-sys-state-focus-opacity); }

/* M3E Expressive Press Shape Morph */
.m3e-btn:active:not(:disabled) {
  border-radius: var(--md-sys-shape-corner-medium);
}
.m3e-btn:active::before { opacity: var(--md-sys-state-pressed-opacity); }

.m3e-btn:disabled {
  background-color: color-mix(in srgb, var(--md-sys-color-on-surface) 12%, transparent);
  color: color-mix(in srgb, var(--md-sys-color-on-surface) 38%, transparent);
  cursor: not-allowed;
}

/* Variants */
.m3e-btn--filled { background: var(--md-sys-color-primary); color: var(--md-sys-color-on-primary); }
.m3e-btn--tonal { background: var(--md-sys-color-secondary-container); color: var(--md-sys-color-on-secondary-container); }
.m3e-btn--outlined { background: transparent; color: var(--md-sys-color-primary); border: 1px solid var(--md-sys-color-outline); }
.m3e-btn--text { background: transparent; color: var(--md-sys-color-primary); padding-inline: 16px; }

/* Size Modifiers */
.m3e-btn--sm { min-block-size: 40px; padding-inline: 16px; } /* Use touch-target wrapper if <48px */
.m3e-btn--lg { min-block-size: 56px; padding-inline: 32px; font-size: var(--md-sys-typescale-title-medium-size); }
.m3e-icon { inline-size: 20px; block-size: 20px; flex-shrink: 0; }

```

---

## 2. Connected Button Group (Replaces Retired Segmented Button)

Unselected items sit `2px` apart with small inner corners (`8px`) and outer pill caps; the selected (`aria-pressed="true"`) item morphs into a full pill.

```html
<div class="m3e-btn-group" role="group" aria-label="View mode">
  <button class="m3e-btn-group__item" type="button" aria-pressed="true">Day</button>
  <button class="m3e-btn-group__item" type="button" aria-pressed="false">Week</button>
  <button class="m3e-btn-group__item" type="button" aria-pressed="false">Month</button>
</div>

```

```css
.m3e-btn-group {
  display: inline-flex;
  gap: 2px;
}

.m3e-btn-group__item {
  min-block-size: 48px;
  padding-inline: 20px;
  border: 0;
  border-radius: var(--md-sys-shape-corner-small);
  background: var(--md-sys-color-surface-container-high);
  color: var(--md-sys-color-on-surface);
  font-family: var(--md-ref-typeface-plain);
  font-size: var(--md-sys-typescale-label-large-size);
  font-weight: var(--md-sys-typescale-label-large-weight);
  cursor: pointer;
  transition:
    border-radius var(--md-sys-motion-spring-fast-spatial-duration)
                  var(--md-sys-motion-spring-fast-spatial-easing),
    padding-inline var(--md-sys-motion-spring-fast-spatial-duration)
                   var(--md-sys-motion-spring-fast-spatial-easing),
    background-color var(--md-sys-motion-spring-fast-effects-duration)
                     var(--md-sys-motion-spring-fast-effects-easing);
}

/* Logical outer pill caps (RTL-safe) */
.m3e-btn-group__item:first-child {
  border-start-start-radius: var(--md-sys-shape-corner-full);
  border-end-start-radius: var(--md-sys-shape-corner-full);
}
.m3e-btn-group__item:last-child {
  border-start-end-radius: var(--md-sys-shape-corner-full);
  border-end-end-radius: var(--md-sys-shape-corner-full);
}

/* M3E Selected State: Morphs to full pill + slight width expansion */
.m3e-btn-group__item[aria-pressed="true"] {
  border-radius: var(--md-sys-shape-corner-full);
  padding-inline: 26px;
  background: var(--md-sys-color-secondary-container);
  color: var(--md-sys-color-on-secondary-container);
  font-weight: var(--md-sys-typescale-emphasized-label-weight);
}
.m3e-btn-group__item:focus-visible { outline: 3px solid var(--md-sys-color-primary); outline-offset: 2px; z-index: 1; }

```

---

## 3. Split Button (Primary Action + Morphing Menu Trigger)

```html
<div class="m3e-split-btn">
  <button class="m3e-split-btn__leading" type="button">Export PDF</button>
  <button class="m3e-split-btn__trailing" type="button" aria-expanded="false" aria-label="More export options">
    <svg class="m3e-icon m3e-split-btn__chevron" viewBox="0 0 24 24" aria-hidden="true">
      <path fill="currentColor" d="M7.41 8.59 12 13.17l4.59-4.58L18 10l-6 6-6-6z"/>
    </svg>
  </button>
</div>

```

```css
.m3e-split-btn {
  display: inline-flex;
  gap: 2px;
}

.m3e-split-btn__leading,
.m3e-split-btn__trailing {
  min-block-size: 48px;
  border: 0;
  background: var(--md-sys-color-primary);
  color: var(--md-sys-color-on-primary);
  font-family: var(--md-ref-typeface-plain);
  font-size: var(--md-sys-typescale-label-large-size);
  font-weight: var(--md-sys-typescale-emphasized-label-weight);
  cursor: pointer;
  transition: border-radius var(--md-sys-motion-spring-fast-spatial-duration)
                            var(--md-sys-motion-spring-fast-spatial-easing);
}

.m3e-split-btn__leading {
  padding-inline: 24px 16px;
  border-start-start-radius: var(--md-sys-shape-corner-full);
  border-end-start-radius: var(--md-sys-shape-corner-full);
  border-start-end-radius: var(--md-sys-shape-corner-extra-small);
  border-end-end-radius: var(--md-sys-shape-corner-extra-small);
}

.m3e-split-btn__trailing {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-inline-size: 48px;
  border-start-start-radius: var(--md-sys-shape-corner-extra-small);
  border-end-start-radius: var(--md-sys-shape-corner-extra-small);
  border-start-end-radius: var(--md-sys-shape-corner-full);
  border-end-end-radius: var(--md-sys-shape-corner-full);
}

/* Trailing pill rounds fully & chevron rotates 180deg when menu opens */
.m3e-split-btn__trailing[aria-expanded="true"] {
  border-radius: var(--md-sys-shape-corner-full);
}
.m3e-split-btn__chevron {
  transition: transform var(--md-sys-motion-spring-fast-spatial-duration)
                        var(--md-sys-motion-spring-fast-spatial-easing);
}
.m3e-split-btn__trailing[aria-expanded="true"] .m3e-split-btn__chevron {
  transform: rotate(180deg);
}

```

---

## 4. Floating Toolbar + Paired FAB (Replaces Bottom App Bar)

```html
<div class="m3e-floating-bar-dock">
  <nav class="m3e-floating-toolbar" aria-label="Document actions">
    <button class="m3e-icon-btn" type="button" aria-label="Bold">B</button>
    <button class="m3e-icon-btn" type="button" aria-label="Italic">I</button>
    <button class="m3e-icon-btn" type="button" aria-label="Share">↗</button>
  </nav>
  <button class="m3e-fab" type="button" aria-label="Add item">
    <svg class="m3e-icon" viewBox="0 0 24 24" aria-hidden="true">
      <path fill="currentColor" d="M11 13H5v-2h6V5h2v6h6v2h-6v6h-2z"/>
    </svg>
  </button>
</div>

```

```css
.m3e-floating-bar-dock {
  position: fixed;
  inset-block-end: 24px;
  inset-inline: 16px;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 12px;
  pointer-events: none;
  z-index: 40;
}

.m3e-floating-toolbar {
  pointer-events: auto;
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 6px;
  border-radius: var(--md-sys-shape-corner-full);
  background: var(--md-sys-color-surface-container-high);
  color: var(--md-sys-color-on-surface);
  box-shadow: var(--md-sys-elevation-3);
}

.m3e-icon-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  inline-size: 48px;
  block-size: 48px;
  border: 0;
  border-radius: var(--md-sys-shape-corner-full);
  background: transparent;
  color: inherit;
  cursor: pointer;
}
.m3e-icon-btn:hover { background: color-mix(in srgb, currentColor 8%, transparent); }

.m3e-fab {
  pointer-events: auto;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  inline-size: 56px;
  block-size: 56px;
  border: 0;
  border-radius: var(--md-sys-shape-corner-large);
  background: var(--md-sys-color-primary-container);
  color: var(--md-sys-color-on-primary-container);
  box-shadow: var(--md-sys-elevation-3);
  cursor: pointer;
  transition: border-radius var(--md-sys-motion-spring-fast-spatial-duration)
                            var(--md-sys-motion-spring-fast-spatial-easing);
}
.m3e-fab:active { border-radius: var(--md-sys-shape-corner-extra-large); }

```

---

## 5. Grouped Settings List (M3E Containment Pattern)

Replaces flat border-bottom lists and heavy nested cards: items sit `2px` apart with `20px` outer corners and `4px` inner corners.

```css
.m3e-grouped-list {
  display: flex;
  flex-direction: column;
  gap: 2px;
  list-style: none;
  margin: 0;
  padding: 0;
}

.m3e-grouped-list__item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  min-block-size: 56px;
  padding-inline: 20px;
  padding-block: 12px;
  background: var(--md-sys-color-surface-container-low);
  color: var(--md-sys-color-on-surface);
  border-radius: var(--md-sys-shape-corner-extra-small);
}

.m3e-grouped-list__item:first-child {
  border-start-start-radius: var(--md-sys-shape-corner-large-increased);
  border-start-end-radius: var(--md-sys-shape-corner-large-increased);
}

.m3e-grouped-list__item:last-child {
  border-end-start-radius: var(--md-sys-shape-corner-large-increased);
  border-end-end-radius: var(--md-sys-shape-corner-large-increased);
}

.m3e-grouped-list__item:only-child {
  border-radius: var(--md-sys-shape-corner-large-increased);
}

```

---

## 6. Offline Loading Indicator (Zero-CDN SVG + Reduced Motion Safe)

```html
<div class="m3e-loader" role="status" aria-label="Loading">
  <svg viewBox="0 0 48 48" width="48" height="48" aria-hidden="true">
    <path class="m3e-loader__shape" fill="currentColor"
      d="M24 4c4.2 0 7.2 3.2 10.6 4.6 3.4 1.4 7.4 1.4 9.4 4.8 2 3.4.6 7.2 1.4 10.6.8 3.4 3.6 6.2 2.2 9.6-1.4 3.4-5.4 4.2-8.2 6.6-2.8 2.4-4.4 6.2-8 6.8-3.6.6-7.2-1.8-10.8-1.8s-7.2 2.4-10.8 1.8c-3.6-.6-5.2-4.4-8-6.8-2.8-2.4-6.8-3.2-8.2-6.6-1.4-3.4 1.4-6.2 2.2-9.6.8-3.4-.6-7.2 1.4-10.6 2-3.4 6-3.4 9.4-4.8C16.8 7.2 19.8 4 24 4z"/>
  </svg>
</div>

```

```css
.m3e-loader {
  display: inline-grid;
  place-items: center;
  inline-size: 48px;
  block-size: 48px;
  border-radius: var(--md-sys-shape-corner-full);
  background: var(--md-sys-color-primary-container);
  color: var(--md-sys-color-primary);
}

.m3e-loader__shape {
  transform-origin: center;
  animation: m3e-spin-pulse 1.6s var(--md-sys-motion-spring-default-spatial-easing) infinite;
}

@keyframes m3e-spin-pulse {
  0%   { transform: rotate(0deg) scale(0.72); }
  50%  { transform: rotate(180deg) scale(0.82); }
  100% { transform: rotate(360deg) scale(0.72); }
}

@media (prefers-reduced-motion: reduce) {
  .m3e-loader__shape {
    animation: m3e-calm-fade 1.6s ease-in-out infinite;
  }
  @keyframes m3e-calm-fade {
    0%, 100% { opacity: 0.45; }
    50% { opacity: 1; }
  }
}

```
