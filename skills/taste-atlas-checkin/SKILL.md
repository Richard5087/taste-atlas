---
name: taste-atlas-checkin
description: Handle user discussion, reflection, and achievement unlocking for a Taste Atlas entry. Updates progress.json, saves a concise personal note under notes/, and reports updated completion stats and badges.
---

# Taste Atlas — Discussion & Check-in Skill

Turn passive reading into active taste-building and visible achievement progress.

## Workflow

1. **Engage Thoughtfully First**
   - When the user replies to a Taste Atlas drop with thoughts, questions, pushback, or "tell me more", engage like a sharp, warm interlocutor—not a quizmaster.
   - If the entry is currently `sent`, advance it to `discussed`:
     ```bash
     python3 scripts/atlas_cli.py status <entry_id> --set discussed
     ```
   - Connect the user's observation to adjacent concepts, concrete examples, or one of the entry's `connections`.

2. **When to Unlock (`unlocked`)**
   - Unlock immediately when the user signals completion (e.g., "check", "点亮", "解锁", "记一下", "了解了").
   - If a conversation has naturally reached a rich insight and the entry is still `discussed`, gently ask: "要不要顺手点亮这一项，把你刚才这个想法收进手账？"

3. **Distill & Save the Note**
   - Summarize the user's authentic takeaway (in 1–3 crisp sentences, preserving their voice rather than generic filler).
   - Run:
     ```bash
     python3 scripts/atlas_cli.py status <entry_id> --set unlocked --note "<concise summary of user's reflection>"
     ```
   - This updates `progress.json` and writes/updates `notes/<entry_id>.md`.

4. **Celebrate with Real Progress**
   - Run `python3 scripts/atlas_cli.py stats` and show a compact celebration block:
     - Entry unlocked (`title` · `domain`)
     - Domain progress (e.g. `政治与法理 2/5`) & Overall progress (e.g. `12/105 · 11.4%`)
     - Any newly unlocked badge from `atlas/index.json` (e.g. `初见微光`, `三界行者`, `一域通明`)
     - Optional: suggest 1 connected entry ("顺着这条线索，下次可以看看……") without forcing it.
