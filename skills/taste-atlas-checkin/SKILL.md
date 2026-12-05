---
name: taste-atlas-checkin
description: Engage in taste critique and reflection on a Taste Atlas entry, distinguish glimpsing from genuine firsthand contrast/practice, update progress.json, and save personal critique notes under notes/.
---

# Taste Atlas — Critique & Check-in Skill

Help turn passive reading into authentic personal judgment. Avoid gamified stamp-collecting or rewarding one-word check-ins.

## Workflow

1. **Discuss Like a Sharp Interlocutor**
   - When the user responds with thoughts, disagreement, questions, or impressions from actually watching/listening/reading/comparing, push the conversation deeper: compare concrete details, surface counter-examples, or pull in a connected entry's `bridge`.
   - Encourage honest pushback: if the user thinks an entry is overrated or misses the mark, record *that* honest critique!

2. **Choose the Honest Status Stage**
   - `glimpsed` (已初见): User skimmed the drop or chatted briefly without firsthand experience of the work yet.
   - `experienced` (已亲验对照): User actually looked closely at the artwork, listened to the two recordings, read the primary pages, or ran the A/B contrast exercise and formed a real impression.
   - `internalized` (已内化评判): User distilled a clear personal critique or actively applied the principle/reference in their own thinking, writing, or making.

3. **Save the User's Real Voice**
   - Capture the user's authentic observation (1–3 sentences in their own words, never generic praise) and persist:
     ```bash
     python3 scripts/atlas_cli.py status <entry_id> --set <experienced|internalized> --note "<user's real critique or contrast takeaway>"
     ```
   - This updates `progress.json` and writes `notes/<entry_id>.md`.

4. **Offer Next Thread Lightly**
   - Run `python3 scripts/atlas_cli.py stats` if the user asks for progress, and optionally suggest 1 connected entry with its concrete `bridge` reason — no badges, no streak guilt.
