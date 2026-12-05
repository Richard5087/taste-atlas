---
name: taste-atlas-onboard
description: Initialize a user's personal Taste Atlas cognitive subscription. Use when a user first sets up Taste Atlas, wants to configure focus domains, serendipity ratio, cadence, or adapt delivery/scheduling to their own environment.
---

# Taste Atlas — Onboarding Skill

Guide a new user from zero to a running personal **Taste Atlas** subscription in one concise conversation, without coupling to any specific chat app or runtime.

## Workflow

1. **Inspect the Atlas & Workspace**
   - Run `python3 scripts/atlas_cli.py validate` to verify the atlas files are healthy.
   - Check whether the user's private workspace exists (`$TASTE_ATLAS_WORKSPACE` or `./workspace/`). If not, run `python3 scripts/atlas_cli.py init` (or ask if they prefer an external path via `TASTE_ATLAS_WORKSPACE`).

2. **Brief the User on the Map**
   - Read `atlas/index.json` and present the 7 pillars / 21 domains concisely so the user can pick without overwhelm.

3. **Collect 4 Lightweight Preferences** (offer sensible defaults so the user can reply in one line)
   - **Focus domains** (`focus_domains`): 1–3 domains to start with (e.g., `politics-law`, `architecture`).
   - **Serendipity & Bridge mix** (`serendipity_ratio`, `bridge_ratio`): default `0.3` random cross-domain + `0.2` bridge walk along `connections` (leaving `0.5` for focus domains).
   - **Cadence & Time** (`cadence`, `preferred_time`): e.g., daily at `09:00` or `21:00`, or 3×/week.
   - **Depth** (`depth`): `3min` (micro spark), `5min` (default curated read), or `15min` (deep essay + original quotes).

4. **Persist the Plan**
   - Save preferences using:
     ```bash
     python3 scripts/atlas_cli.py plan --focus <comma-separated-domain-ids> --serendipity <float> --bridge <float> --cadence <str> --time <HH:MM> --depth <3min|5min|15min>
     ```

5. **Adapt Delivery & Scheduling to the User's Own Runtime**
   - Inspect what scheduling/messaging tools exist in *your* current agent environment (local cron, `/loop`, IM bot scheduler, etc.).
   - Propose concrete setup steps for that runtime (for example: one daily schedule invoking `skills/taste-atlas-daily/SKILL.md`, plus one weekly schedule invoking `skills/taste-atlas-review/SKILL.md`).
   - Confirm before creating external channels/groups or recurring jobs.

6. **Offer Issue #1 Immediately**
   - Once initialized, ask if the user wants to run `taste-atlas-daily` right away to experience Issue #1.
