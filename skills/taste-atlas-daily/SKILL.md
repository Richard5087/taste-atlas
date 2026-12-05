---
name: taste-atlas-daily
description: Pick and deliver one Taste Atlas learning drop (daily or on-demand) using the user's focus domains, serendipity ratio, and cross-domain bridges, then mark the entry as sent.
---

# Taste Atlas — Daily Drop Skill

Deliver a single, memorable, high-taste learning drop from **Taste Atlas** without feeling like a dry encyclopedia.

## Workflow

1. **Ensure Workspace Exists**
   - If `$TASTE_ATLAS_WORKSPACE/plan.json` (or `./workspace/plan.json`) is missing, initialize with `python3 scripts/atlas_cli.py init` or guide the user through `taste-atlas-onboard`.

2. **Select the Entry Deterministically / By Plan**
   - Run:
     ```bash
     python3 scripts/atlas_cli.py pick --mode auto --json
     ```
   - Optional overrides when the user explicitly requests a mode:
     - `--mode focus` (from focus domains)
     - `--mode serendipity` (surprise from non-focus domains)
     - `--mode bridge` (follow a cross-domain `connections` edge from a recently sent/unlocked item)
     - `--domain <domain_id>` (force a specific domain)
   - Inspect the returned entry and its connected entries (`python3 scripts/atlas_cli.py show <entry_id>`).

3. **Compose the Drop (Respect `plan.json` Depth & Language)**
   - **Header**: Issue tag with domain, motif, and pick reason (e.g., `[主攻]`, `[跨界连线]`, or `[随机惊喜]`).
   - **Why It Is Beautiful** (1–2 crisp paragraphs): Go beyond the one-line `why_beautiful` in JSON. Bring in concrete details, a vivid moment from the key figures, or a striking quote/contrast. Never write dull textbook summaries.
   - **Key Concepts & Vocabulary**: Briefly unpack 2–3 core `concepts` in plain, insightful language.
   - **Cross-Domain Bridge**: Highlight 1 connected entry from `connections` and explain *how* the two seemingly distant domains rhyme.
   - **Immediate Entry Point**: Recommend 1–2 concrete `entry_points` (exact painting, piece of music, short essay, lecture, or scene) the user can experience in 10–20 minutes.
   - **Opening Question**: End with `discussion_prompt` (or a sharper personalized variant) to invite conversation, plus a subtle reminder that replying unlocks the achievement.
   - **Neutrality Rule**: For political, philosophical, or historical topics, attribute ideas to their thinkers/traditions and present competing perspectives fairly.

4. **Record Delivery State**
   - After sending/delivering the drop, update status:
     ```bash
     python3 scripts/atlas_cli.py status <entry_id> --set sent
     ```
   - Never fabricate delivery; only mark `sent` once the message is actually delivered.
