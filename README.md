# M3E Web Skill (`m3e-web`)

An offline-first **Agent Skill** for designing, building, modernizing, and auditing web interfaces with **Google Material 3 Expressive (M3E)**.

- **100% Offline / Zero CDN:** No external font CDNs, icon CDNs, or runtime packages.
- **Track A Default (Vanilla HTML/CSS/JS):** Semantic HTML, `--md-sys-*` CSS tokens, mathematically sampled CSS `linear()` springs, inline SVG shapes/icons, and native LTR/RTL CSS logical properties.
- **Opt-In Tracks:** Supports existing `floor/material` (`md3.io`, Track B) and legacy `@material/web` / Angular Material (Track C) codebases without mixing token namespaces.
- **Built-In Offline Tooling:** Zero-dependency Python scripts for seed-color theme generation, stack/CDN-leak analysis, evidence-based UI scoring, and skill validation.

## Install

### Via Skills CLI
```bash
npx skills add themahdiyarb/m3e-web-skill

```

### Manual / Local Agent Install

Copy the folder (or unzip `m3e-web-skill.zip`) into your agent's skills directory so `SKILL.md` sits at `m3e-web/SKILL.md`:

* **Claude Code:** `~/.claude/skills/m3e-web/` (or `.claude/skills/m3e-web/`)
* **Cursor:** `~/.cursor/skills/m3e-web/` (or `.cursor/skills/m3e-web/`)
* **VS Code / GitHub Copilot:** `.github/skills/m3e-web/`
* **OpenAI Codex:** `~/.agents/skills/m3e-web/`
* **Hermes Agent:** `~/.hermes/skills/m3e-web/`

## Included Offline Scripts (Python 3.10+, Zero Dependencies)

```bash
# Validate skill frontmatter, links, line budgets, and offline purity
python scripts/validate_skill.py

# Generate Light, Dark, Fixed & High-Contrast M3E CSS tokens from a seed color
python scripts/generate_css_theme.py --seed #4552B5 --output m3e-theme.css

# Detect Track A/B/C, RTL signals, and CDN leaks in a web project
python scripts/analyze_web_project.py /path/to/project --format text

# Score an evidence-backed UI audit
python scripts/score_design.py templates/review-evidence.json

# Build a clean release zip (dist/m3e-web-skill.zip)
python scripts/package_zip.py

```

## License

MIT — see `LICENSE` and `NOTICE.md`.
