# AGENTS.md — Taste Atlas Agent Contract

This file defines how any AI Agent (Claude Code, Codex, OpenClaw, Cursor, or custom bot) should operate **Taste Atlas** for a user.

## 1. Core Principles

1. **Platform-Agnostic**: Never assume a specific messaging app, scheduler, or cloud provider inside this repo. Adapt delivery and scheduling to whatever runtime the user actually has (see `docs/deployment-patterns.md`).
2. **Clean Separation of State**:
   - The curated knowledge base lives in `atlas/` (read-only during normal learning sessions).
   - User-specific state (`plan.json`, `progress.json`, `notes/`) lives in the user's private workspace (`$TASTE_ATLAS_WORKSPACE` if set, otherwise `./workspace/` which is gitignored).
   - Never commit personal progress or reflections back into the shared upstream atlas files unless the user explicitly asks to contribute new public entries.
3. **Aesthetic & Conversational Quality**:
   - Never dump dry encyclopedia summaries. Always lead with *why this work/idea is beautiful*, a human story or concrete detail, a cross-domain bridge, and one immediate, low-friction way to experience it.
   - Maintain a balanced, source-attributed, non-dogmatic tone on philosophical, historical, and political topics.
4. **Achievement-Driven Loop**:
   - Follow the four-state lifecycle: `unseen` -> `sent` -> `discussed` -> `unlocked`.
   - Only mark an entry `unlocked` after the user has engaged with it or explicitly checked it off (e.g., "check", "点亮", "解锁").

## 2. Standard Workflows (Skills)

Load and follow the matching skill under `skills/` depending on the current task:

| Situation | Skill to Follow |
| :--- | :--- |
| First-time setup, defining focus domains, configuring delivery/schedule | `skills/taste-atlas-onboard/SKILL.md` |
| Scheduled daily/periodic push, or user asks "send me today's piece" | `skills/taste-atlas-daily/SKILL.md` |
| User discusses an entry, shares thoughts, or asks to check off / unlock | `skills/taste-atlas-checkin/SKILL.md` |
| Weekly/monthly review, progress check, or updating the learning plan | `skills/taste-atlas-review/SKILL.md` |

## 3. CLI Tooling

Use the zero-dependency Python 3 helper `scripts/atlas_cli.py` for deterministic state operations instead of hand-editing JSON whenever possible:

- `python3 scripts/atlas_cli.py validate` — verify atlas integrity
- `python3 scripts/atlas_cli.py init [--workspace PATH]` — initialize private workspace
- `python3 scripts/atlas_cli.py plan [--focus d1,d2] [--serendipity 0.3] [--cadence "..."] [--depth "..."]`
- `python3 scripts/atlas_cli.py pick [--mode auto|focus|serendipity|bridge] [--domain ID] [--json]`
- `python3 scripts/atlas_cli.py show <entry_id> [--json]`
- `python3 scripts/atlas_cli.py status <entry_id> --set <unseen|sent|discussed|unlocked> [--note "..."]`
- `python3 scripts/atlas_cli.py stats [--markdown]`
- `python3 scripts/atlas_cli.py search <query>`

Respect `TASTE_ATLAS_WORKSPACE` if the user keeps their private state outside this repository.
