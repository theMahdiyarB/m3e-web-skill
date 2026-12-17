
# M3E Loading, Empty, Error, Offline & Recovery States

A web screen is incomplete if it only renders the "happy path." Every view and interactive control MUST handle real-world state transitions.

## 1. Interactive Control States (All 7 Required)

Every clickable/editable control must have distinct, accessible styling for:

1. **Default** (semantic container + `on-*` foreground)
2. **Hover** (`+8%` state layer)
3. **Focus-visible** (`3px solid` ring with `2px` offset + `10%` state layer; never `outline: none` without a replacement)
4. **Pressed / Active** (`+10%` state layer + M3E corner shape morph)
5. **Selected / Checked** (`aria-pressed="true"` or `aria-checked="true"` + shape/tone shift + icon check where applicable)
6. **Disabled** (`12%` container / `38%` content opacity, `disabled` or `aria-disabled="true"`)
7. **Pending / Submitting** (disable duplicate submits, show inline progress indicator, preserve button width to prevent layout shift)

## 2. Loading & Refresh Rules

* **Never blank valid content on refresh:** When re-fetching data that is already on screen, show a subtle top linear progress bar (`4px` height, `wavy` or flat) while keeping existing items interactive and readable.
* **Determinate first:** If progress percentage or step count is known, use **Wavy Progress** (`<progress>` / `role="progressbar"` with `aria-valuenow`).
* **Indeterminate waits:** Use the **Morphing Loading Indicator** for waits > 300ms (delay appearance by ~200ms to prevent flicker on instant local operations).
* **Skeleton restraint:** Use tonal skeleton blocks (`surface-container-highest`, subtle opacity pulse) **only** when the final layout geometry is strictly predictable (e.g., identical feed cards). Never render generic fake skeletons for variable dashboards.

## 3. Empty, Error & Offline Recovery Blueprint

| State | Visual Structure | Mandatory Elements |
| --- | --- | --- |
| **Empty (First-Time)** | Centered M3E shape seat (`cookie`/`clover`, `surface-container-high`) + inline SVG | Clear headline ("No projects yet"), 1-line guidance, **1 Filled Primary CTA** |
| **Empty (Zero Search Results)** | Inline banner or calm centered block | Echo active filter/query + **Tonal "Clear filters" button** |
| **Inline Field Error** | `error` outline (`2px`) + supporting text (`error` role) linked via `aria-describedby` | Exact fix instruction ("Enter a valid email like name@domain.com"), never just red borders |
| **Action / Network Error** | `error-container` banner or `inverse-surface` Snackbar | Explain what failed in plain words + **explicit Retry button**; preserve user's unsaved form input |
| **Offline Mode (Local App)** | Non-blocking tonal status chip/banner (`surface-container-highest`) | Clearly state what still works offline (e.g., "Saved locally to this device")—never fake a cloud sync error on local-only tools |
