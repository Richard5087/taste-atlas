---
name: taste-atlas-checkin
description: Engage in taste discussion and reflection on a Taste Atlas entry, update progress.json (glimpsed -> experienced -> internalized), and save personal reflection notes under notes/.
---

# Taste Atlas — Discussion & Check-in Skill

Help turn passive reading into authentic personal judgment and durable reflection notes.

## Workflow

1. **Discuss Like a Sharp Interlocutor**
   - When the user responds with thoughts, disagreement, questions, or impressions from actually watching/listening/reading, push the conversation deeper: unpack concrete details, surface counter-examples, or pull in a connected entry's `bridge`.
   - Welcome honest pushback and record the user's genuine perspective.

2. **Choose the Matching Status Stage**
   - `glimpsed` (已初见): User skimmed the drop or chatted briefly without firsthand experience of the work yet.
   - `experienced` (已亲身体验): User actually viewed the artwork, listened to the music, read the primary pages, or explored the entry point and formed a real impression.
   - `internalized` (已内化评判): User distilled a clear personal judgment or applied the idea in their own thinking or making.

3. **Save the User's Real Voice**
   - Capture the user's authentic observation (1–3 sentences in their own words) and persist:
     ```bash
     python3 scripts/atlas_cli.py status <entry_id> --set <experienced|internalized> --note "<user's reflection>"
     ```
   - This updates `progress.json` and writes `notes/<entry_id>.md`.

4. **Offer Next Thread Lightly**
   - Run `python3 scripts/atlas_cli.py stats` if the user asks for progress, and optionally suggest 1 connected entry with its concrete `bridge` reason.
