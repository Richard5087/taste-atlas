---
name: taste-atlas-onboard
description: Initialize a user's personal Taste Atlas cognitive subscription. Use when a user first sets up Taste Atlas, wants to configure focus domains, serendipity ratio, cadence, or adapt delivery/scheduling to their own environment.
---

# Taste Atlas — Onboarding Skill

Guide a user from zero to a running personal **Taste Atlas** cultivation loop in one concise conversation, without coupling to any specific chat app or runtime.

## Workflow

1. **Inspect the Atlas & Workspace**
   - Run `python3 scripts/atlas_cli.py validate` to verify the atlas files, contrast exercises, and reasoned bridges.
   - Check whether the user's private workspace exists (`$TASTE_ATLAS_WORKSPACE` or `./workspace/`). If not, run `python3 scripts/atlas_cli.py init`.

2. **Brief the User Honestly on the Map**
   - Read `atlas/index.json` and present the 7 pillars / 21 domains concisely (noting that domain counts are intentionally non-uniform and initial entries are `seed` starting coordinates meant to be critiqued, experienced firsthand, and reshaped over time).

3. **Collect 4 Lightweight Preferences**
   - **Focus domains** (`focus_domains`): 1–3 domains to start with.
   - **Serendipity & Bridge mix** (`serendipity_ratio`, `bridge_ratio`): default `0.3` cross-domain surprise + `0.2` reasoned bridge walk along `connections`.
   - **Cadence & Time** (`cadence`, `preferred_time`): e.g., daily at `09:00` or 3×/week (taste grows slowly; fewer deeper drops beat daily skimming).
   - **Depth** (`depth`): `5min`, `15min`, or `deep`.

4. **Persist the Plan**
   ```bash
   python3 scripts/atlas_cli.py plan --focus <domain_ids> --serendipity <float> --bridge <float> --cadence <str> --time <HH:MM> --depth <5min|15min|deep>
   ```

5. **Adapt Delivery & Scheduling to the User's Own Runtime**
   - Propose concrete scheduling/delivery steps matching the user's actual tools (`docs/deployment-patterns.md`), and confirm before creating external groups or recurring jobs.
