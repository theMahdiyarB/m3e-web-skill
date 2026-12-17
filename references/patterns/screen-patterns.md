
# M3E Complete Web Screen Patterns (Track A)

Reusable blueprints combining adaptive shells, tonal containers, and M3E components.

## 1. Dashboard / Analytics Overview

* **Shell:** Wide Navigation Rail (`Expanded+`) / Short Nav Bar (`Compact`).
* **Focal Moment (Limit 1):** Top-left Hero KPI in `display-medium` Emphasized (`tabular-nums`) seated on `primary-container` (`extra-large` `28px` corners).
* **Supporting Metrics:** Row of 2–4 stat tiles on `surface-container-low` (`large-increased` `20px` corners), adapting via `@container`.
* **Filters:** Connected Button Group (`Day / Week / Month`) + Filter Chips.
* **Primary Action:** Single Split Button (`Export report ▾`) in the top bar—no competing FAB unless there is a clear "New item" creation flow.
* **States:** Non-blocking wavy top progress bar during refresh; cached metric values stay visible.

## 2. Settings & Preferences Page

* **Layout:** Centered single column (`max-inline-size: 720px`) on Compact/Medium, or List-Detail (category list + active settings pane) on Expanded+.
* **Containment:** Group related settings into **Grouped Lists** (`2px` gap, `20px` outer corners, `4px` inner corners, `surface-container-low`). Place section labels in `title-small` Emphasized (`primary` color) `16px` above each group.
* **Controls:** Use **Switches** for immediate live preferences (Dark Mode, Motion Scheme) and trailing disclosure rows for sub-pages. Destructive actions ("Reset all data") sit in a separate group using `error` tone and trigger a confirmation `<dialog>`.

## 3. Master-Detail / Inbox / Knowledge Workspace

* **Compact (`<600px`):** List view with Search Bar (`full` pill, `surface-container-high`) and Floating Toolbar / FAB; selecting a row navigates to detail pane with back button.
* **Expanded+ (`≥840px`):** Persistent `360px` list pane on `surface-container-low` + `1fr` detail pane on `surface-container-lowest` (`extra-large` `28px` corner frame).
* **Empty Detail Pane:** Centered M3E `clover` shape icon seat + calm prompt ("Select an item to inspect").

## 4. Multi-Step Form / Editor

* **Header:** Small Flexible Top App Bar with back/close icon, title, and **Wavy Linear Progress** showing exact step completion (`aria-valuenow`).
* **Fields:** Outlined or Filled text fields (`min-block-size: 56px`), clear persistent labels (never placeholder-only labels), live inline validation on blur (`aria-invalid` + `aria-describedby`).
* **Action Bar:** Docked Toolbar or sticky bottom footer with `Cancel` (Text Button) and `Continue / Save` (Filled Button). Never lose form inputs if a save fails—display an `error-container` alert with Retry.
