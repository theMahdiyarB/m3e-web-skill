
# M3E Behavior-Based Component Selection Matrix

Choose components strictly by **user intent and semantics**—never by visual aesthetic.

## 1. Actions

| User Intent | Correct M3E Component | Avoid |
| --- | --- | --- |
| Single most important screen action | **FAB** (`56/80/96px`) or **Extended FAB** (max 1 per view) | Multiple competing FABs |
| Primary action + 2–6 closely related sub-actions | **FAB Menu** or **Split Button** | Ad-hoc floating buttons or hidden overflow menus |
| Standard form submit / primary confirm | **Filled Button** (`--md-sys-color-primary`) | Putting 3+ filled buttons side-by-side |
| Secondary / supporting action | **Tonal Button** or **Outlined Button** | Low-contrast text links for major actions |
| Mutually exclusive 2–5 view/mode toggles | **Connected Button Group** (`aria-pressed`) | Retired Segmented Button or Tabs for actions |
| Contextual screen actions (format, filter, share) | **Floating Toolbar** or **Docked Toolbar** | Retired Bottom App Bar |
| Compact toolbar / card icon action | **Icon Button** (48×48px target, mandatory `aria-label`) | Unlabeled `<svg>` inside `<div>` |

## 2. Navigation

| User Intent | Correct M3E Component | Avoid |
| --- | --- | --- |
| 3–5 top-level destinations on Compact (`<600px`) | **Short Navigation Bar** | Hamburger drawer hiding core tabs |
| 3–7 top-level destinations on Medium+ (`≥600px`) | **Wide Navigation Rail** (collapsed `80px`, expanded `220px`) | Top bar crammed with 8 links |
| Sub-views within the *same* screen context | **Primary / Secondary Tabs** | Using tabs for unrelated top-level routes |
| Screen title + up/back + 1–3 actions | **Flexible Top App Bar** (small / medium / large) | Deep nested multi-row headers |

## 3. Selection & Input

| User Intent | Correct M3E Component | Avoid |
| --- | --- | --- |
| Immediate on/off setting (applies without Save) | **Switch** (`role="switch"`) | Checkbox for instant live toggles |
| Multi-select options committed on Save | **Checkbox** | Switch when user must click Submit |
| Pick 1 of 2–5 visible choices | **Radio Group** (in forms) or **Connected Button Group** (in toolbars) | Dropdown for only 2 choices |
| Pick 1 of 6+ choices | **Select** (native `<select>` or accessible combobox menu) | 15 radio buttons |
| Filter a feed or list live | **Filter Chips** (wrapping row) | Chips used as primary CTA buttons |
| Continuous or stepped numeric adjustment | **Expressive Slider** (thick 16px track + stop dot + bar handle) | Tiny 4px range inputs |

## 4. Containment & Feedback

| User Intent | Correct M3E Component | Avoid |
| --- | --- | --- |
| Settings rows / preference items | **Grouped List** (`2px` gap, `20px` outer / `4px` inner corners) | Stacking 10 separate shadowed cards |
| Blocking decision requiring confirmation | **Modal Dialog** (`<dialog>` via `.showModal()`) | Custom `div` overlays missing focus trap |
| Contextual secondary task / filters on Compact | **Bottom Sheet** (or **Side Sheet** on Expanded+) | Modal dialog for long multi-field drawers |
| Brief confirmation with optional Undo (4–6s) | **Snackbar** (`role="status"`, max 1 action, `inverse-surface`) | Blocking `alert()` or stacking 4 toasts |
| Determinate progress (uploads, steps) | **Wavy Linear / Circular Progress** (`role="progressbar"`) | Indeterminate spinner when `%` is known |
| Short indeterminate wait | **Morphing Loading Indicator** (`role="status"`) | Full-page blank skeleton flash |
