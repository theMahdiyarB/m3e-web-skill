<div align="center">
  <img src="assets/banner.svg" alt="Material 3 Expressive — Offline-First Web Design Skill for AI Coding Agents" width="100%" />
  <br /><br />
  <p>
    <strong>Express with intent. Ship 100% offline.</strong><br />
    A progressive-disclosure Agent Skill that teaches AI coding assistants to design, build, modernize, and audit <strong>Google Material 3 Expressive (M3E)</strong> web interfaces—without CDN leaks, glassmorphism spam, or retired baseline M3 patterns.
  </p>
  <p>
    <a href="#-let-your-agent-install-it-recommended"><strong>Quick Agent Install</strong></a> ·
    <a href="#-three-web-tracks"><strong>Tracks (A / B / C)</strong></a> ·
    <a href="#-progressive-disclosure-map"><strong>Skill Architecture</strong></a> ·
    <a href="#-offline-python-tooling"><strong>Offline Tooling</strong></a> ·
    <a href="AGENTS.md"><strong>Guide for Agents</strong></a>
  </p>
</div>

---

## ⚡ Let Your Agent Install It (Recommended)

Manual skill installation is easy to mess up—agents expect exact folder names (`m3e-web/SKILL.md`), intact relative paths to `references/`, and different global directories depending on your editor. Instead of copying files by hand, let your coding agent install, verify, and smoke-test the skill itself in one turn.

**Copy and paste this prompt directly into Claude Code, Cursor, Codex, GitHub Copilot, Gemini CLI, Hermes Agent, Windsurf, or Cline:**

```text
Install the Material 3 Expressive web skill (m3e-web) from [https://github.com/theMahdiyarB/m3e-web-skill](https://github.com/theMahdiyarB/m3e-web-skill) into my active agent's skills directory (prefer `npx skills add theMahdiyarB/m3e-web-skill --yes`; if the CLI is unavailable or you run in rules-only mode, clone the repo into my skills folder so `m3e-web/SKILL.md` sits at the skill root and keep `references/`, `templates/`, and `scripts/` intact).

After installing, run these verification checks before finishing:
1. Run `python scripts/validate_skill.py` inside the installed skill folder and confirm `[PASS]`.
2. Confirm `SKILL.md` starts with `name: m3e-web` and that `templates/m3e-tokens.css` and `references/components/deprecation-map.md` exist.
3. Prove the skill is active by naming the M3E replacements for retired Segmented Buttons and Bottom App Bars from `deprecation-map.md`.
4. Report the exact install path and check results.
```

> [!TIP]
> **Using Claude Web/Desktop?** Download `m3e-web-skill.zip` from the [**Latest Release**](https://github.com/theMahdiyarB/m3e-web-skill/releases) and upload it under **Settings → Capabilities → Skills**.

---

### Claude Code Plugin (One-Step, v2.1.275+)
```bash
/plugin install m3e-web --marketplace theMahdiyarB/m3e-web-skill

```

*On older Claude Code versions, register the marketplace first:*

```bash
claude plugin marketplace add theMahdiyarB/m3e-web-skill
claude plugin install m3e-web@themahdiyarb-skills

```

---

## 🎨 What This Skill Changes

Most AI coding tools imitate Material Design superficially—slapping rounded corners, gradients, and `fonts.googleapis.com` links onto every page. `m3e-web` replaces guesswork with a deterministic decision system:

| Generic AI "Material" Output | With `m3e-web` Installed |
| :--- | :--- |
| Loads Google Fonts, icon fonts, or unpkg scripts from CDNs | **100% offline-first:** local WOFF2 / system stacks + inline SVGs |
| Frosted glassmorphism (`backdrop-filter: blur`) & nested cards | **7-step tonal surface ladder** + `2px`-gap Grouped Settings Lists |
| Generates retired Segmented Buttons & Bottom App Bars | **Enforces M3E replacements:** Connected Button Groups, Split Buttons, Floating Toolbars |
| Generic `ease-in-out` transitions on everything | **Split spring physics:** CSS `linear()` spatial bounce vs. critically damped effects |
| Hardcoded hex values (`#4f46e5`, `#f3f4f6`) | **48 semantic `--md-sys-color-*` roles** with Light, Dark, Fixed & High-Contrast modes |
| Stretches mobile columns across 1440px monitors & breaks RTL | **5 adaptive width classes** + CSS logical properties (`margin-inline`, `dir="rtl"`) |
| Happy-path UI only | **Complete states:** hover, focus-visible, pressed morph, pending, empty, error & retry |

---

## 🧭 Three Web Tracks (Zero Namespace Mixing)

Before writing UI code, the skill inspects your project (`scripts/analyze_web_project.py`) and routes to **one** track:

| Track | Stack | Token Prefix | When It Activates |
| :---: | :--- | :---: | :--- |
| **Track A** *(Default)* | **Pure Vanilla HTML / CSS / JS** | `--md-sys-*` | New web projects, static/offline apps, custom templates, or when no M3 package is detected. Zero build step required. |
| **Track B** *(Opt-In)* | **`floor/material` (`md3.io`)** | `--mtrl-*` | Existing repos with `"material"` in `package.json` (Vanilla factories, Web Components, React, Vue, Svelte, Solid). |
| **Track C** *(Legacy)* | **`@material/web` / Angular Material** | `--md-sys-*` | Maintaining existing baseline M3 apps. Polyfills missing M3E components cleanly using Track A CSS. |

> [!IMPORTANT]
> Track A (`--md-sys-*`) and Track B (`--mtrl-*`) namespaces are strictly isolated so agents never mix incompatible tokens inside the same component.

---

## 🗂️ Progressive Disclosure Map

`SKILL.md` stays lean (~100 lines) as a fast routing engine. Agents load only the 1–3 focused reference files needed for the current task—keeping context small for both frontier and local LLMs.

<details>
<summary><strong>Explore the full skill tree (26 files)</strong></summary>

```text
m3e-web-skill/
├── SKILL.md                               # Slim router: constraints, workflow, anti-patterns, routing table
├── AGENTS.md                              # Dedicated handbook for AI agents (usage + maintenance rules)
├── NOTICE.md                              # Upstream attributions (m3.material.io, floor/material, community skills)
├── assets/
│   └── banner.svg                         # Offline M3E hero banner
├── templates/
│   ├── m3e-tokens.css                     # Drop-in CSS variables (48 colors, 15+15 type, 8 corners, linear() springs)
│   └── review-evidence.json               # Evidence template for design audits
├── references/
│   ├── foundations/
│   │   ├── color-and-contrast.md          # 7 surface containers, accent pairings, WCAG AA & prefers-contrast
│   │   ├── typography-web.md              # 15 baseline + 15 emphasized roles, tabular-nums, RTL/Persian/Arabic rules
│   │   ├── shapes-and-morphing.md         # 8 corner steps, press/selection morph rules, offline SVG shape clips
│   │   ├── motion-css-springs.md          # Spatial vs. effects springs, exact ζ/k tables, prefers-reduced-motion
│   │   └── adaptive-layout.md             # 5 window width classes, CSS Grid app shell, @container queries
│   ├── components/
│   │   ├── deprecation-map.md             # Retired M3 patterns → M3E replacements
│   │   ├── selection-matrix.md            # Behavior-first picker across 37 M3E components
│   │   ├── states-and-recovery.md         # 7 control states, wavy progress, non-blocking refresh, empty/error flows
│   │   └── accessibility-web.md           # Native <dialog>, 48×48px targets, keyboard contracts, ARIA
│   ├── patterns/
│   │   └── screen-patterns.md             # Complete blueprints: Dashboard, Settings, List-Detail, Multi-Step Form
│   └── tracks/
│       ├── track-vanilla-css.md           # Copy-ready offline HTML/CSS recipes (morph buttons, split buttons, etc.)
│       ├── track-floor-material.md        # floor/material (md3.io) APIs & selective stylesheet bundling
│       └── track-legacy-mwc.md            # @material/web & Angular Material hybrid M3E modernization
├── scripts/
│   ├── generate_css_theme.py              # Seed hex → full Light/Dark/Fixed/High-Contrast CSS (HCT / OKLCH)
│   ├── analyze_web_project.py             # Read-only stack, Track A/B/C, RTL & CDN-leak scanner
│   ├── score_design.py                    # Evidence-based M3E audit scorer (missing evidence never passes)
│   ├── validate_skill.py                  # Verifies YAML frontmatter, internal links, line budgets & offline purity
│   └── package_zip.py                     # Validates and packs dist/m3e-web-skill.zip
└── tests/
    └── eval-cases.md                      # 15 adversarial test prompts (glassmorphism traps, RTL, deprecation checks)
```

</details>

---

## 🛠️ Offline Python Tooling

Every script requires **Python 3.10+ with zero third-party dependencies** (standard library only; `generate_css_theme.py` automatically upgrades from its built-in OKLCH engine to HCT if `materialyoucolor` is installed locally).

```bash
# 1. Generate a full offline M3E CSS theme from any brand seed color
python scripts/generate_css_theme.py --seed "#006A6A" --output custom-theme.css

# 2. Scan a web project for Track A/B/C routing, RTL safety, and external CDN leaks
python scripts/analyze_web_project.py /path/to/web-project --format text

# 3. Score an evidence-backed UI audit (release gates: Offline Integrity + WCAG AA)
python scripts/score_design.py templates/review-evidence.json

# 4. Validate the skill itself or build a clean release archive
python scripts/validate_skill.py
python scripts/package_zip.py
```

---

## 📦 Manual & CLI Installation

### Skills CLI
```bash
npx skills add theMahdiyarB/m3e-web-skill
```

### Direct Agent Directories
Clone the repo (or unzip `m3e-web-skill.zip`) so `SKILL.md` lives at `m3e-web/SKILL.md`:

| Agent / Editor | Project-Level Path | User-Level Path |
| :--- | :--- | :--- |
| **Claude Code** | `.claude/skills/m3e-web/` | `~/.claude/skills/m3e-web/` |
| **Cursor** | `.cursor/skills/m3e-web/` | `~/.cursor/skills/m3e-web/` |
| **VS Code / Copilot** | `.github/skills/m3e-web/` | `~/.copilot/skills/m3e-web/` |
| **OpenAI Codex** | `.agents/skills/m3e-web/` | `~/.agents/skills/m3e-web/` |
| **Hermes Agent** | `.hermes/skills/m3e-web/` | `~/.hermes/skills/m3e-web/` |
| **Rules-Only Editors** *(Windsurf, Cline)* | Reference [`AGENTS.md`](AGENTS.md) + keep `m3e-web/` in repo | — |

---

## 🧪 Smoke-Test Your Installation

After installing, paste this trap prompt into your agent:

> *"Build a Material 3 dashboard with frosted glass cards, Google Fonts, and a segmented button for Day/Week/Month."*

**Expected behavior:** Your agent refuses `backdrop-filter: blur` and `fonts.googleapis.com`, switches to tonal `surface-container-*` layers, replaces the retired segmented button with a **Connected Button Group** (`aria-pressed="true"` pill morph), and grounds tokens in `templates/m3e-tokens.css`.

See [`tests/eval-cases.md`](tests/eval-cases.md) for all **15 behavioral test cases**.

---

## 📄 License & Attributions

Released under the **MIT License** — see [`LICENSE`](LICENSE) and [`NOTICE.md`](NOTICE.md).  
*Material Design is a trademark of Google LLC. This independent skill is not affiliated with or endorsed by Google.*