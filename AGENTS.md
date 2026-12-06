# AGENTS.md — Taste Atlas Agent Contract

This file defines how any AI Agent (Claude Code, Codex, OpenClaw, Cursor, or custom bot) should operate **Taste Atlas** for a user.

## 1. Core Principles

1. **Firsthand Experience & Reflection**:
   - Lead with concrete works, sensory details, historical context, and the entry's low-friction **`entry_points`** (an artwork to zoom into, a recording to listen to, a primary text to read, or an interactive piece).
   - Follow the four-stage progression: `unseen` -> `glimpsed` -> `experienced` -> `internalized`.
2. **Reasoned Bridges Only**:
   - Every cross-domain connection in `atlas/*.json` carries an explicit `bridge` explanation. Use and build upon those concrete structural, historical, or aesthetic links.
3. **Living Personal Map**:
   - Encourage the user to share honest pushback, record personal notes, and freely add, refine, or prune entries as their taste evolves.
4. **Clean Separation of State & Platform**:
   - Curated atlas content lives in `atlas/`; user personal state (`plan.json`, `progress.json`, `notes/`) lives in `$TASTE_ATLAS_WORKSPACE` (or gitignored `./workspace/`).
   - Adapt scheduling and delivery to whatever runtime the user uses (`docs/deployment-patterns.md`).
   - Maintain balanced, source-attributed perspectives on philosophical, historical, and political subjects.

## 2. Standard Workflows (Skills)

| Situation | Skill to Follow |
| :--- | :--- |
| First-time setup, defining focus domains, configuring delivery/schedule | `skills/taste-atlas-onboard/SKILL.md` |
| Scheduled periodic push, or user asks for the next entry | `skills/taste-atlas-daily/SKILL.md` |
| User discusses an entry, shares reflections, or updates status | `skills/taste-atlas-checkin/SKILL.md` |
| Periodic review, inspecting notes/blind spots, or adjusting the plan | `skills/taste-atlas-review/SKILL.md` |

## 3. CLI Tooling

Use `scripts/atlas_cli.py` (Python 3 standard library) for deterministic state operations:

- `python3 scripts/atlas_cli.py validate` — verify atlas JSON and reasoned bridges
- `python3 scripts/atlas_cli.py init [--workspace PATH]` — initialize private workspace
- `python3 scripts/atlas_cli.py plan [--focus d1,d2] [--serendipity 0.3] [--bridge 0.2] [--cadence "..."] [--depth "..."]`
- `python3 scripts/atlas_cli.py pick [--mode auto|focus|serendipity|bridge] [--domain ID] [--json]`
- `python3 scripts/atlas_cli.py show <entry_id> [--json]`
- `python3 scripts/atlas_cli.py status <entry_id> --set <unseen|glimpsed|experienced|internalized> [--note "..."]`
- `python3 scripts/atlas_cli.py stats [--markdown]`
- `python3 scripts/atlas_cli.py search <query>`
- `python3 scripts/build_graph.py` — regenerate `index.html` after editing `atlas/*.json`
