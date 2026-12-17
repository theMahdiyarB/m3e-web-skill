
# M3 → M3E Component Deprecation & Replacement Map

Agents trained on older Material 3 documentation frequently generate retired components. Always apply the M3E replacement unless maintaining a frozen Track C codebase.

| Retired Baseline M3 Pattern | M3E Web Replacement | Why It Changed |
| --- | --- | --- |
| **Segmented Button** (single- or multi-select pill bar) | **Connected Button Group** (`role="group"` / `radiogroup`) | Selected item morphs to full pill (`9999px`) while unselected items stay squared (`8px–12px`) with `2px` inner gaps and `fast-spatial` width/corner flex. |
| **Bottom App Bar** (full-width edge-to-edge bar with cutout) | **Floating Toolbar** (pill floating above content) or **Docked Toolbar** | Floating toolbars preserve vertical content space, pair cleanly beside a FAB, and adapt better across mobile and desktop widths. |
| **Baseline Navigation Bar** (tall 80px bottom bar) | **Short Navigation Bar** (horizontal or compact vertical item layout) | Frees vertical viewport height and scales more gracefully into medium windows. |
| **Modal Navigation Drawer** (on medium/expanded screens) | **Wide Navigation Rail** (expandable rail with header FAB + labels) | Keeps top-level navigation persistent and collapses cleanly without covering primary content. |
| **Small 40px FAB** | **Standard 56px FAB**, **Medium 80px FAB**, **Large 96px FAB**, or **FAB Menu** | 40px failed comfortable touch/prominence targets; FAB Menu replaces ad-hoc stacked mini-FAB speed dials. |
| **Static Circular Spinner** (for hero/indeterminate loads) | **Morphing Loading Indicator** (cycles M3E polygons) or **Wavy Progress** (determinate/indeterminate wave) | Provides recognizable M3E feedback; fall back to calm fade under `prefers-reduced-motion`. |
| **Uniform 12px Rounded Cards Everywhere** | **Tonal Surface Containers** + **Grouped Settings Lists** (large outer corners `20px–28px`, tiny inner corners `4px`, `2px` gap) | Eliminates card soup and establishes hierarchy through surface tone + grouping rhythm. |
| **Single-Height Top App Bar** (static header) | **Flexible Top App Bar** (small / medium-flexible / large-flexible with emphasized title + subtitle slot) | Supports editorial hierarchy on top-level screens while collapsing cleanly on scroll. |
| **Plain Button + Separate Overflow `⋮` Icon** | **Split Button** (primary leading action + trailing chevron pill that rounds fully when open) | Clarifies relationship between the default action and secondary menu actions. |
