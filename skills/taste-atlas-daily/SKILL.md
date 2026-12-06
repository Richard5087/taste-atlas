---
name: taste-atlas-daily
description: Pick and deliver one Taste Atlas learning drop using focus domains, serendipity ratio, and reasoned cross-domain bridges, highlighting vivid details and firsthand entry points.
---

# Taste Atlas — Periodic Drop Skill

Deliver a single, vivid, well-crafted Taste Atlas drop that invites the user to look, listen, read, and reflect firsthand.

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
   - **Header**: Domain, motif, and pick reason (`[主攻]`, `[跨界连线]`, or `[随机跨界]`).
   - **Why It Is Beautiful**: Expand concretely on `why_beautiful` with sensory details, structural insight, or historical moments.
   - **Reasoned Cross-Domain Bridge**: Highlight 1–2 `connected_entries` using their concrete `bridge` explanation.
   - **Firsthand Entry Point**: Share the concrete `entry_points` (exact painting to zoom into, recording to listen to, primary text, or interactive piece).
   - **Opening Question**: End with `discussion_prompt` (or a sharper personalized variant) to spark conversation.
   - **Neutrality Rule**: On political, philosophical, and historical topics, attribute ideas to their thinkers/traditions and surface real tensions fairly.

4. **Record Initial Delivery**
   - After actual delivery, mark the entry as `glimpsed`:
     ```bash
     python3 scripts/atlas_cli.py status <entry_id> --set glimpsed
     ```
