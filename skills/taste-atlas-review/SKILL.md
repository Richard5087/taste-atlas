---
name: taste-atlas-review
description: Generate a periodic (weekly/monthly or on-demand) Taste Atlas progress report, highlight unlocked achievements and blind spots, and help the user adjust their learning plan.
---

# Taste Atlas — Periodic Review Skill

Give the user a rewarding, visually clean snapshot of their cognitive journey and keep their subscription fresh.

## Workflow

1. **Gather Live Stats**
   - Run:
     ```bash
     python3 scripts/atlas_cli.py stats --markdown
     ```
   - Read recent reflections from `workspace/notes/` (or `$TASTE_ATLAS_WORKSPACE/notes/`) and check recent items in `progress.json` (`history`).

2. **Synthesize the Review**
   - **Headline Progress**: Total unlocked (`X / 105`, percentage), items pushed & discussed this period, and newly earned badges.
   - **Domain Map**: Compact progress bars for active domains + highlight 2–3 untouched domains ("还未踏足的风景").
   - **Reflection Echo**: Quote or weave together 1–2 highlights from the user's own notes this period, pointing out any surprising cross-domain thread emerging in their taste.
   - **Pending Queue**: Gently list 1–3 `sent` / `discussed` entries waiting to be checked off (zero guilt—just easy reminders).

3. **Invite Lightweight Plan Tuning**
   - Show current `plan.json` (`focus_domains`, `serendipity_ratio`, `bridge_ratio`, `cadence`, `depth`).
   - Ask 1 simple question: keep the current plan, swap a focus domain, or tweak the serendipity ratio?
   - If the user requests changes, apply them via `python3 scripts/atlas_cli.py plan ...` and confirm.
