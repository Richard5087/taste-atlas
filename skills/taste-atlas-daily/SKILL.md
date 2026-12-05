---
name: taste-atlas-daily
description: Pick and deliver one Taste Atlas learning drop using focus domains, serendipity ratio, and reasoned cross-domain bridges, emphasizing firsthand contrast (A vs B) rather than passive summaries.
---

# Taste Atlas — Periodic Drop Skill

Deliver a single, sharp, contrast-driven Taste Atlas drop that invites the user to actually look, listen, compare, and judge — never a bland encyclopedia summary.

## Workflow

1. **Ensure Workspace Exists**
   - If `plan.json` is missing, initialize with `python3 scripts/atlas_cli.py init` or run `taste-atlas-onboard`.

2. **Pick the Entry**
   ```bash
   python3 scripts/atlas_cli.py pick --mode auto --json
   ```
   - Supports overrides: `--mode focus|serendipity|bridge`, `--domain <domain_id>`.
   - Inspect `entry` and `connected_entries` (each includes a concrete `bridge` explanation).

3. **Compose the Drop**
   - **Header**: Domain, motif, pick reason (`[主攻]`, `[跨界连线]`, or `[随机跨界]`), and note `curation_stage` honestly if relevant.
   - **Why It Matters**: Expand concretely on `why_beautiful` with sensory details, historical tension, or real excerpts.
   - **Contrast Exercise (The Core of Taste)**: Present the entry's **`contrast` (A vs B comparison)** clearly so the user knows *what* to compare side-by-side to sharpen their own eye/ear.
   - **Reasoned Cross-Domain Bridge**: Highlight 1–2 `connected_entries` using their concrete `bridge` explanation (never invent empty analogies).
   - **Firsthand Entry Point**: Share the concrete `entry_points` (exact painting to zoom into, two recordings to compare, primary text, or interactive piece).
   - **Opening Question**: End with `discussion_prompt` (or a sharper personalized question) inviting real pushback or comparison notes.
   - **Neutrality Rule**: On political, philosophical, and historical topics, attribute ideas to their thinkers/traditions and surface real tensions fairly.

4. **Record Initial Delivery**
   - After actual delivery, mark the entry as `glimpsed` (not finished!):
     ```bash
     python3 scripts/atlas_cli.py status <entry_id> --set glimpsed
     ```
