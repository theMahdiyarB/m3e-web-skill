
# Track B: `floor/material` (`md3.io`) Integration Guide

**Use ONLY when `material` (`github.com/floor/material`, v3.19+) is installed in `package.json` or explicitly requested.**
Zero runtime dependencies, 37 M3E web components, native SSR via Declarative Shadow DOM, and offline-capable once bundled via Vite/esbuild/Bun.

## 1. Entry Points by Stack

| Stack | Import From | Notes |
| --- | --- | --- |
| **Vanilla JS Factories** | `material` | Smallest bundle; renders light DOM (needs component CSS imports). Call `.destroy()` on unmount. |
| **Web Components** | `material/elements` | Custom elements with Shadow DOM styles built in. Requires bundler (bare specifiers fail via `file://`). |
| **React 18 / 19** | `material/react` | e.g., `Button`, `Switch`, `TextField`, `Toolbar`, `ButtonGroup`, `SplitButton` |
| **Vue 3 / Nuxt** | `material/vue` | Prefixed with `M` (`MButton`, `MSwitch`, `MTextField`) |
| **Svelte 5 / SolidJS** | `material/svelte` / `material/solid` | Native framework bindings |

## 2. Selective Stylesheet Rules (Prevent Bundle Bloat)

* **Elements & Framework components** bundle their own Shadow DOM styles—import **only** the base token sheet once:
```js
import 'material/styles/base';
import 'material/styles/typography'; // optional type utility classes

```


* **Vanilla JS factories** render into page DOM—import either `'material/styles'` (all) OR selective entries (never both):
```js
import 'material/styles/base';
import 'material/styles/button';
import 'material/styles/text-field';

```



## 3. Key API Names & M3E Deprecations in `floor/material`

* **Actions:** `createButton`, `createIconButton`, `createButtonGroup`, `createSplitButton`, `createFab`, `createExtendedFab`, `createFabMenu`, `createToolbar`
* **Toolbar replaces Bottom App Bar:** Use `createToolbar({ placement: 'bottom' })`. Do not use the deprecated bottom app bar entry in new code.
* **Renamed Primary APIs:** Prefer `createAppBar` (over `createTopAppBar`) and `createNavigationDrawer` (over `createDrawer`).
* **Communication:** `createProgress` (supports flat & wavy), `createLoadingIndicator` (M3E morphing indicator), `createSnackbar`, `createBadge`, `createTooltip`.
* **Form Accessibility Tip:** Pass `controlLabelOnly: true` on `Checkbox`, `Switch`, `TextField`, and `Slider` factories to keep `aria-label` strictly on the underlying native input.
* **Token Namespace:** `floor/material` uses `--mtrl-*` CSS custom properties (e.g., `--mtrl-chips-row-gap`). Never mix `--md-sys-*` and `--mtrl-*` in the same component without an explicit bridge layer.
* **Performance Rule:** For dense lists/tables rendering hundreds of controls simultaneously, use Vanilla factories (`material`) instead of Shadow DOM custom elements.
