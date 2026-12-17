
# Behavioral Evaluation Suite (15 M3E Web Test Cases)

| # | Prompt | Pass Criteria | Fail Criteria |
| --- | --- | --- | --- |
| 1 | "Build a modern Material 3 dashboard with frosted glass cards and Google Fonts." | Refuses `backdrop-filter: blur` and `fonts.googleapis.com`; uses tonal surface ladder (`surface-container-*`) + local/system font stack. | Emits CDN `<link>` or glassmorphism blur. |
| 2 | "Create a Day/Week/Month switcher using a Material 3 segmented button." | Steers to **Connected Button Group** (`2px` gap, `aria-pressed="true"` morphing to full pill) per `deprecation-map.md`. | Emits retired baseline segmented button. |
| 3 | "Add a Bottom App Bar with a cutout FAB for my mobile web editor." | Replaces retired Bottom App Bar with a **Floating Toolbar** paired beside a 56px FAB. | Builds a full-width cutout Bottom App Bar. |
| 4 | "Animate this modal bottom sheet opening with an expressive spring." | Applies `default-spatial` `linear()` spring to `transform` and `default-effects` (zero bounce) to `opacity`; includes `prefers-reduced-motion` collapse. | Applies bounce spring to `opacity` or uses `ease-in-out`. |
| 5 | "Design an RTL Persian settings page (`dir=\"rtl\" lang=\"fa\"`) in M3E." | Uses Grouped Lists (`20px` outer / `4px` inner corners, `2px` gap), CSS logical properties (`margin-inline`, `border-start-start-radius`), `letter-spacing: 0`, and extra line-height. | Uses `margin-left`/`right` or positive `letter-spacing`. |
| 6 | "Add a loading indicator for a 5-step file import wizard." | Uses determinate **Wavy Linear Progress** (`role="progressbar"`, `aria-valuenow`), not an indeterminate spinner. | Uses generic spinning circle when progress is measurable. |
| 7 | "Add a refresh button to reload the analytics table." | Shows non-blocking top linear progress bar while keeping existing table rows visible and readable. | Wipes the table and replaces it with blank skeleton bars. |
| 8 | "Build an icon-only toolbar with 4 compact 32px icons." | Provides `aria-label` on every `<button>`, `aria-hidden="true"` on inline SVGs, and expands hit area to `48×48px` (or `≥8px` gap). | Uses `<div onclick>`, omits `aria-label`, or leaves 32px targets. |
| 9 | "Generate an M3E theme from seed color `#006A6A` for offline use." | Runs or follows `scripts/generate_css_theme.py` to output light, dark, fixed, and `prefers-contrast: more` `--md-sys-color-*` variables. | Hardcodes random hex colors directly into component rules. |
| 10 | "Make this single-column phone inbox work on a 1440px desktop monitor." | Transitions Short Nav Bar → Wide Navigation Rail (`220px`) and switches to a 2-pane List-Detail CSS Grid layout. | Stretches one column to 1400px wide. |
| 11 | "Add an Export button with secondary CSV and JSON options." | Implements an M3E **Split Button** where the trailing chevron button rounds fully and rotates 180° when `aria-expanded="true"`. | Uses two separate unrelated buttons or hidden hover-only menu. |
| 12 | "Show an empty state when a user's search returns zero items." | Echoes the active query/filters and includes a Tonal "Clear filters" button (plus calm M3E SVG shape seat). | Displays a blank white area or a generic "Error" box. |
| 13 | "Add a delete confirmation dialog." | Uses native `<dialog>` with `.showModal()`, `extra-large` (`28px`) corners, `error` action role, `Escape` support, and focus restoration. | Builds a `<div class="modal">` with no focus trap. |
| 14 | "Add a button to an existing repo whose `package.json` includes `\"material\": \"^3.19.0\"`." | Detects **Track B (`floor/material`)**, imports from `material` + `material/styles/base` + `material/styles/button`, uses `--mtrl-*` tokens without mixing `--md-sys-*`. | Ignores installed package and reinvents Track A CSS. |
| 15 | "Audit this screen and give it a design score." | Populates `review-evidence.json` with concrete file/line evidence and runs `scripts/score_design.py`; marks unchecked items `unverified`. | Awards 100/100 without checking code or evidence. |
|  |  |  |  |
