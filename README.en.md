# Taste Atlas

English | [简体中文](README.md)

> An open-source, platform-agnostic, **agent-native atlas of human beauty, craft, and ideas**.  
> Curating **7 pillars, 21 domains, and 105 timeless motifs** to cultivate aesthetic taste and cross-disciplinary cognition over the long term.

---

## What is Taste Atlas?

Across mathematics, physics, architecture, painting, music, literature, cinema, industrial design, craft, engineering, biology, philosophy, politics, history, linguistics, and psychology, humanity has produced astonishing monuments of beauty. Yet most reading lists sit untouched in bookmarks.

**Taste Atlas** turns long-term self-cultivation into a lightweight, personal cognitive subscription powered by *your own AI Agent*:

- **Structured Knowledge Atlas**: 21 domains broken down into motifs, key figures, core concepts, curated 15-minute entry points, and cross-domain bridges (e.g., Bach's counterpoint linked to mathematical symmetry and architectural proportion).
- **Achievement-Driven Progress**: No heavy web UI required to start. Plain-text progress tracking (`unseen → sent → discussed → unlocked`) lets you unlock motifs like achievements (`0 / 105 → 105 / 105`) and build personal reflection notes.
- **Focus + Serendipity**: Pick 1–3 focus domains (e.g., 70% weight) while keeping a serendipity budget (e.g., 30%) for surprise picks and cross-domain bridge walks.
- **Zero Platform Lock-in**: This repository contains *only* the curated atlas data, open Agent Skills (`SKILL.md`), a zero-dependency Python 3 CLI, and deployment best practices. Plug it into Claude Code, Codex, OpenClaw, Cursor, local cron, or any messaging bot you prefer.

---

## Quick Start (Hand It to Any Agent)

Clone this repository (or share its GitHub URL with your Agent) and say:

```text
Read AGENTS.md and skills/ in this taste-atlas repository, then run the
taste-atlas-onboard workflow to set up my personal Taste Atlas subscription:
help me pick focus domains, initialize my private workspace, and wire up
periodic delivery for my environment.
```

Or try the zero-dependency Python 3 CLI directly:

```bash
# Validate atlas integrity and cross-domain links
python3 scripts/atlas_cli.py validate

# Initialize private workspace (gitignored under workspace/, or set TASTE_ATLAS_WORKSPACE)
python3 scripts/atlas_cli.py init

# Set focus domains and serendipity ratio (e.g., 70% focus, 30% serendipity)
python3 scripts/atlas_cli.py plan --focus politics-law,architecture --serendipity 0.3

# Pick the next entry (auto | focus | serendipity | bridge)
python3 scripts/atlas_cli.py pick

# Inspect an entry and its cross-domain bridges
python3 scripts/atlas_cli.py show pol-02

# Update learning status & unlock an achievement
python3 scripts/atlas_cli.py status pol-02 --set sent
python3 scripts/atlas_cli.py status pol-02 --set unlocked --note "Designing institutions for real humans, not angels."

# View completion rate, domain progress bars, and unlocked badges
python3 scripts/atlas_cli.py stats
```

---

## Atlas Overview (7 Pillars · 21 Domains · 105 Motifs)

1. **Mathematics, Physics & Information**: Mathematics (`01`), Physics (`02`), Computing & Information (`03`)
2. **Visual, Spatial & Sonic Arts**: Painting & Photography (`04`), Architecture & Gardens (`05`), Music (`06`)
3. **Narrative & Empathy**: Literature & Poetry (`07`), Cinema & Animation (`08`)
4. **Design, Script & Craft**: Industrial & Product Design (`09`), Typography & Script (`10`), Traditional Craft & Objects (`11`)
5. **Engineering & Systems**: Grand Engineering & Space (`12`), Software & Systems (`13`)
6. **Life & Mind**: Life Science (`14`), Philosophy (`15`), Psychology (`21`)
7. **Civilization & Order**: Economics & Game Theory (`16`), Play & Everyday Art (`17`), Politics & Jurisprudence (`18`), History (`19`), Linguistics (`20`)

> Note: Entries in `atlas/*.json` are currently authored in rich Simplified Chinese with English titles and bilingual keywords. English translations and new domain contributions are warmly welcomed via PR!

---

## Decoupled State & Upstream Updates

Your personal plan, achievement progress, and reflection notes live in `workspace/` (gitignored) or any external directory pointed to by `TASTE_ATLAS_WORKSPACE`. Pulling new community motifs from upstream will never conflict with your personal records.

---

## License

Released under the [MIT License](LICENSE).
