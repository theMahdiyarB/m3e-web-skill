# AGENTS.md — Operational Guide for AI Agents

This file governs how AI coding agents **use**, **install**, and **maintain** the `m3e-web` skill.

---

## 1. Using This Skill (Runtime Protocol)

When a user asks you to design, build, modernize, or audit a web UI with Material 3 Expressive:

1. **Enter through `SKILL.md` first.** Treat `SKILL.md` as the sole routing table. Do **not** bulk-read every file under `references/`—load only the 1–3 files relevant to the user's immediate task.
2. **Run reconnaissance before editing an existing codebase:**
   ```bash
   python scripts/analyze_web_project.py <target-project-path> --format text
   ```
   - Never assume Track B (`floor/material`) or Track C (`@material/web`) unless detected in `package.json` or explicitly requested. Default to **Track A (Offline Vanilla HTML/CSS/JS)**.
   - Never mix `--md-sys-*` (Track A/C) and `--mtrl-*` (Track B) CSS custom properties in the same component.
3. **Enforce the Two Release Gates (Non-Negotiable):**
   - **Offline Integrity:** Zero external CDN URLs (`fonts.googleapis.com`, `unpkg.com`, `jsdelivr`, `cdnjs`, remote icon fonts). Use local WOFF2 / system fonts and inline `<svg>`.
   - **Accessibility (WCAG 2.2 AA):** Native semantics (`<button>`, `<dialog>`), `≥48×48px` touch targets, visible `:focus-visible` rings, keyboard navigation, and `prefers-reduced-motion` / `prefers-contrast: more` support.
4. **Always Check Deprecations:** Before building navigation bars, toolbars, segmented controls, FABs, or spinners, consult `references/components/deprecation-map.md` so you emit M3E components (Connected Button Groups, Split Buttons, Floating/Docked Toolbars, Wide Navigation Rails, Wavy Progress / Morphing Loaders).
5. **RTL / BiDi Discipline:** Whenever `dir="rtl"`, Persian (`fa`), Arabic (`ar`), or Hebrew (`he`) is detected or requested:
   - Use CSS logical properties (`margin-inline`, `padding-inline`, `inset-inline`, `border-start-start-radius`).
   - Enforce `letter-spacing: 0` on cursive scripts so ligatures never break.
6. **Honest Verification Only:** When auditing a UI with `scripts/score_design.py`, populate `templates/review-evidence.json` only with file paths, line references, or command output you actually inspected. Leave unchecked categories as `"unverified"`.

---

## 2. Installing This Skill for a User

If a user asks you to install `m3e-web` into their environment:

1. **Preserve the folder contract:** The installed directory MUST be named `m3e-web/` with `SKILL.md` at its root, and keep `references/`, `templates/`, and `scripts/` intact as siblings so relative paths resolve.
2. **Never inline `references/` into a permanent rules file:** If the host editor only supports static rules files (e.g., `.windsurf/rules/`, `.clinerules/`), copy only `SKILL.md` into the rule and keep the `m3e-web/` directory on disk so references load on demand.
3. **Run post-install verification:**
   ```bash
   python scripts/validate_skill.py
   ```
   Confirm exit code `0` (`[PASS]`) before reporting success.

---

## 3. Maintaining & Contributing to This Repository

If you are editing or expanding files inside `m3e-web-skill`:

* **Respect Line Budgets:**
  * `SKILL.md`: **≤ 350 lines** (keep it slim as a decision router).
  * Every file in `references/**/*.md`: **≤ 350 lines** (prefer concise tables and runnable snippets over essays).
* **Keep Tooling Zero-Dependency:** All scripts in `scripts/` must run on stock Python 3.10+ standard library without requiring `pip install` (optional enhancements like `materialyoucolor` must degrade gracefully).
* **Keep `templates/` CDN-Free:** `scripts/validate_skill.py` fails automatically if any external CDN URL appears in `templates/`.
* **Keep `dist/` Out of Git:** Never commit generated `.zip` archives; build them locally via `python scripts/package_zip.py` and attach them to GitHub Releases.
* **Required Pre-Commit Checks (Run All Three):**
  ```bash
  python scripts/validate_skill.py
  python scripts/generate_css_theme.py --seed "#4552B5" --output /tmp/m3e-smoke.css
  python scripts/analyze_web_project.py . --format text
  ```
  *(On Windows PowerShell, replace `/tmp/m3e-smoke.css` with `$env:TEMP\m3e-smoke.css`.)*