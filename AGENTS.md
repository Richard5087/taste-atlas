# AGENTS.md — Taste Atlas Agent Contract

This file defines how any AI Agent (Claude Code, Codex, OpenClaw, Cursor, or custom bot) should operate **Taste Atlas** for a user.

## 1. Core Principles

1. **Taste Grows Through Contrast & Firsthand Practice — Not Stamp-Collecting**:
   - Never treat an entry as "completed" merely because the user read a 3-minute summary.
   - Always foreground the entry's **`contrast` (A vs B eye-training comparison)** and concrete **`entry_points`** (an artwork to zoom into, two recordings to play back-to-back, a primary text to read, or an interactive experiment).
   - Follow the honest four-stage progression: `unseen` -> `glimpsed` -> `experienced` -> `internalized`. No gamified badges.
2. **Honesty About `seed` vs `curated`**:
   - Entries marked `"curation_stage": "seed"` are initial starting coordinates, not sacred canon. Encourage the user to critique, disagree, replace, or delete entries as their own taste sharpens.
3. **Reasoned Bridges Only**:
   - Every cross-domain connection in `atlas/*.json` carries an explicit `bridge` explanation. Always use and build upon those concrete structural/historical reasons rather than hand-waving vague analogies.
4. **Clean Separation of State & Platform**:
   - Curated atlas content lives in `atlas/`; user personal state (`plan.json`, `progress.json`, `notes/`) lives in `$TASTE_ATLAS_WORKSPACE` (or gitignored `./workspace/`).
   - Adapt scheduling and delivery to whatever runtime the user actually uses (`docs/deployment-patterns.md`).
   - Maintain balanced, source-attributed perspectives on philosophical, historical, and political subjects.

## 2. Standard Workflows (Skills)

| Situation | Skill to Follow |
| :--- | :--- |
| First-time setup, defining focus domains, configuring delivery/schedule | `skills/taste-atlas-onboard/SKILL.md` |
| Scheduled periodic push, or user asks for the next entry | `skills/taste-atlas-daily/SKILL.md` |
| User discusses an entry, shares firsthand contrast notes, or updates status | `skills/taste-atlas-checkin/SKILL.md` |
| Periodic review, inspecting notes/blind spots, or adjusting the plan | `skills/taste-atlas-review/SKILL.md` |

## 3. CLI Tooling

Use `scripts/atlas_cli.py` (zero-dependency Python 3 stdlib) for deterministic state operations:

- `python3 scripts/atlas_cli.py validate` — verify atlas JSON, contrasts, and reasoned bridges
- `python3 scripts/atlas_cli.py init [--workspace PATH]` — initialize private workspace
- `python3 scripts/atlas_cli.py plan [--focus d1,d2] [--serendipity 0.3] [--bridge 0.2] [--cadence "..."] [--depth "..."]`
- `python3 scripts/atlas_cli.py pick [--mode auto|focus|serendipity|bridge] [--domain ID] [--json]`
- `python3 scripts/atlas_cli.py show <entry_id> [--json]`
- `python3 scripts/atlas_cli.py status <entry_id> --set <unseen|glimpsed|experienced|internalized> [--note "..."]`
- `python3 scripts/atlas_cli.py stats [--markdown]`
- `python3 scripts/atlas_cli.py search <query>`
- `python3 scripts/build_graph.py` — regenerate `index.html` after editing `atlas/*.json`
