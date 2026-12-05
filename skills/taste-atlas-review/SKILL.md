---
name: taste-atlas-review
description: Generate a periodic Taste Atlas reflection review, resurface the user's own recent critique notes, spot aesthetic blind spots (e.g. minimalism bias), and tune the learning plan.
---

# Taste Atlas — Periodic Review Skill

Reflect on what the user has actually experienced and internalized over the past week or month, without gamification.

## Workflow

1. **Gather Live State**
   - Run `python3 scripts/atlas_cli.py stats --markdown`.
   - Read recent personal notes from `workspace/notes/` (or `$TASTE_ATLAS_WORKSPACE/notes/`).

2. **Synthesize a Thoughtful Review**
   - **Real Depth Over Raw Count**: Separate `glimpsed` (only skimmed) from `experienced` / `internalized` (actually experienced, contrasted, or critiqued).
   - **Echo Your Own Taste Evolution**: Quote 1–2 sharp lines from the user's recent notes and point out an emerging personal aesthetic pattern — or an aesthetic blind spot (e.g., gravitating exclusively toward minimalism while skipping baroque/maximalist or non-Western traditions).
   - **Unfinished Worth Revisiting**: Gently list 1–2 `glimpsed` entries whose contrast exercises are still worth trying firsthand.

3. **Adjust Plan & Prune the Map**
   - Show current `plan.json` and ask: swap focus domains, adjust cadence/serendipity, or even delete/replace any `seed` entry the user felt didn't belong?
   - Apply any updates via `python3 scripts/atlas_cli.py plan ...`.
