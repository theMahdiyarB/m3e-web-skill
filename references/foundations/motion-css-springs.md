
# M3E Motion Physics for the Web

Material 3 Expressive replaces fixed duration/easing curves with **spring physics** defined by damping ratio (`ζ`, bounce control) and stiffness (`k`, speed), with mass = 1.

## 1. Spatial vs. Effects (The Core Split)

| Category | Animate These Properties | Overshoot Allowed? |
| --- | --- | --- |
| **Spatial** | `transform` (translate, scale, rotate), `width`, `height`, `border-radius`, SVG shape morphs | **Yes** (Expressive bounces; Standard is subtle) |
| **Effects** | `color`, `background-color`, `opacity`, `box-shadow`, `border-color` | **NEVER** (`ζ = 1.0`, critically damped) |

Never apply a spatial spring to `opacity` or `background-color`—overshoot creates visible flashing or inverted alpha artifacts.

## 2. Official M3E Spring Specification Table

| Token | Expressive (`ζ` / `k`) | Expressive Settle | Standard (`ζ` / `k`) | Standard Settle | Use Case |
| --- | --- | --- | --- | --- | --- |
| `fast-spatial` | `0.6 / 800` | `420ms` | `0.9 / 1400` | `229ms` | Press morphs, switches, button group expansion, chips |
| `default-spatial` | `0.8 / 380` | `475ms` | `0.9 / 700` | `324ms` | Sheets, menus, floating toolbars, nav rail expand |
| `slow-spatial` | `0.8 / 200` | `655ms` | `0.9 / 300` | `496ms` | Full-screen dialogs, large pane transitions |
| `fast-effects` | `1.0 / 3800` | `149ms` | `1.0 / 3800` | `149ms` | State-layer hover/press fades, icon color shifts |
| `default-effects` | `1.0 / 1600` | `230ms` | `1.0 / 1600` | `230ms` | Theme switches, scrim fades, tab indicator opacity |
| `slow-effects` | `1.0 / 800` | `326ms` | `1.0 / 800` | `326ms` | Ambient surface shifts, hero overlay fades |

## 3. CSS Implementation Pattern

Split spatial and effects transitions explicitly so bounce never leaks into color or opacity:

```css
.m3e-sheet {
  /* Fallback for legacy browsers without linear() */
  transition:
    transform 300ms var(--md-sys-motion-easing-emphasized-fallback),
    opacity 200ms var(--md-sys-motion-easing-standard-fallback);
}

@supports (transition-timing-function: linear(0, 1)) {
  .m3e-sheet {
    transition:
      transform var(--md-sys-motion-spring-default-spatial-duration)
                var(--md-sys-motion-spring-default-spatial-easing),
      border-radius var(--md-sys-motion-spring-fast-spatial-duration)
                    var(--md-sys-motion-spring-fast-spatial-easing),
      opacity var(--md-sys-motion-spring-default-effects-duration)
              var(--md-sys-motion-spring-default-effects-easing),
      background-color var(--md-sys-motion-spring-fast-effects-duration)
                       var(--md-sys-motion-spring-fast-effects-easing);
  }
}

```

## 4. When to Use JS Springs vs. CSS `linear()`

* **Use CSS `linear()`** for click/hover/focus/toggle state changes (buttons, chips, sheets, drawers, tabs). Zero runtime cost.
* **Use a lightweight JS spring integrator (`requestAnimationFrame`, < 40 lines, zero deps)** ONLY when a gesture carries **release velocity** (e.g., swipe-to-dismiss sheets, draggable sliders, fling carousels), because CSS transitions restart from zero velocity on interruption.

## 5. Reduced Motion Rule

Under `@media (prefers-reduced-motion: reduce)`:

* Spatial durations collapse to `0ms` (instant snap, no bounce or translation).
* Continuous decorative morphs (like the shape-morphing loading indicator) pause or switch to a subtle opacity pulse.
* Effects tokens drop to `fast-effects` (`149ms`) so state feedback remains perceptible without vestibular discomfort.
