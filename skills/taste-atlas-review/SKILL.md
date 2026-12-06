---
name: taste-atlas-review
description: Generate a periodic Taste Atlas reflection review, resurface the user's own recent notes, spot blind spots across domains, and tune the learning plan.
---

# Taste Atlas — Periodic Review Skill

Reflect on what the user has explored and internalized over the past week or month.

## Workflow

1. **Gather Live State**
   - Run `python3 scripts/atlas_cli.py stats --markdown`.
   - Read recent personal notes from `workspace/notes/` (or `$TASTE_ATLAS_WORKSPACE/notes/`).

2. **Synthesize a Thoughtful Review**
   - **Real Depth Over Raw Count**: Separate `glimpsed` from `experienced` and `internalized`.
   - **Echo Your Own Taste Evolution**: Quote 1–2 sharp lines from the user's recent notes and point out an emerging personal aesthetic pattern or untouched domains.
   - **Pending Entries Worth Revisiting**: Gently list 1–2 `glimpsed` entries worth experiencing firsthand.

3. **Adjust Plan & Evolve the Map**
   - Show current `plan.json` and ask if the user wants to swap focus domains, adjust cadence/serendipity, or refine entries.
   - Apply any updates via `python3 scripts/atlas_cli.py plan ...`.
