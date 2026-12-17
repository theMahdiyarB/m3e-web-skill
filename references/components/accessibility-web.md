
# M3E Web Accessibility Release Checklist (WCAG 2.2 AA)

Accessibility is a release gate, not a polish pass. Every generated component must satisfy these requirements.

## 1. Semantic HTML & Native Top-Layer First

* Use `<button type="button">` for actions, `<a href="...">` for navigation, `<nav>`, `<main>`, `<header>`, `<aside>` for landmarks—never `<div onclick>`.
* Use native `<dialog>` with `.showModal()` for modal dialogs and sheets so the browser handles the top layer, `Escape` dismissal, backdrop `::backdrop`, and `inert` background automatically.
* Never remove focus outlines globally (`* { outline: none }` is banned). Always style `:focus-visible`.

## 2. Touch Targets & Pointer Ergonomics

* **Minimum target size: `48×48px`** for all primary interactive controls (buttons, icon buttons, FABs, switches, tabs, nav items).
* If a compact chip or dense control is visually `32px–40px` tall, expand its hit area to `48px` via an invisible `::after { content: ""; position: absolute; inset: -6px; }` target or maintain at least `8px` spacing between adjacent targets.

## 3. Keyboard Navigation Contracts

| Component | Required Keyboard Support |
| --- | --- |
| **Buttons / Links / FAB** | `Tab` focuses; `Enter` and `Space` activate buttons (`Enter` for links). |
| **Connected Button Group / Tabs / Radios** | `Tab` enters group; `ArrowLeft`/`ArrowRight` (reversed in RTL) move selection/focus; `Home`/`End` jump to ends. |
| **Menus / Split Button Dropdown** | `Enter`/`Space`/`ArrowDown` opens and focuses first item; `ArrowUp`/`ArrowDown` navigates; `Escape` closes and **restores focus to trigger**. |
| **Modal Dialog / Bottom Sheet** | Focus moves inside on open, stays trapped (`Tab`/`Shift+Tab`), closes on `Escape`, and **returns focus to opener** on close. |
| **Sliders** | `ArrowLeft`/`ArrowRight`/`ArrowUp`/`ArrowDown` step value; `PageUp`/`PageDown` large steps; `Home`/`End` min/max. |

## 4. Non-Color Cues & Screen Readers

* Never convey state by color alone: pair selected chips/switches with a checkmark icon, error fields with an error icon + text, and active nav items with bold weight + pill indicator.
* Every icon-only button requires `aria-label` (or visually hidden `.sr-only` text). Decorative SVGs MUST have `aria-hidden="true" focusable="false"`.
* Live feedback (Snackbars, form submission status, offline notices) must use `role="status"` (`aria-live="polite"`) or `role="alert"` (`aria-live="assertive"` for urgent errors only).

## 5. Zoom, Text Scaling & Media Queries

* Layout must remain usable with **no horizontal page scroll at 320px width** and **200% browser text zoom**.
* Honor `@media (prefers-reduced-motion: reduce)`, `@media (prefers-color-scheme: dark)`, and `@media (prefers-contrast: more)` natively in CSS.
