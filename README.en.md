# Taste Atlas

English | [简体中文](README.md) | **[Explore the Interactive Atlas →](https://richard5087.github.io/taste-atlas/)**

> A curated atlas of human beauty, craft, and timeless ideas across **7 pillars, 21 domains, and 105 classic motifs**.  
> In an era when generation and execution grow ever cheaper, Taste Atlas helps you spend time with the finest things humanity has created—and steadily cultivate your own judgment and aesthetic compass.

---

## Why Taste Matters More Than Ever

As tools grow extraordinarily capable—and AI can generate code, images, essays, and proposals in seconds—the barrier to *making something* is collapsing toward zero. What increasingly separates memorable work from forgettable noise is an older, quieter faculty: **Taste**.

Taste is neither pretension nor mystery. At its core, it is the **cultivated intuition that distinguishes the enduring from the merely passable**:
- Faced with ten workable solutions, recognizing at a glance which one is clearest, most restrained, and most likely to hold up years from now;
- Looking at an interface, a sentence, a room, or a rule, noticing the one unnecessary detail—or the exact inch of breathing room that makes everything click;
- Carrying a high internal yardstick when creating where no textbook answer exists.

Steve Jobs once remarked that developing taste comes down to **exposing yourself to the best things that humans have done**, and bringing those things into what you are doing.

Just as importantly, **deep taste is rarely confined to a single discipline**. Seeing the negative space in Song Dynasty ceramics and painting sharpens restraint in product design; feeling the symmetry of Bach's counterpoint or Maxwell's equations pulls your architecture toward elegance; understanding separation of powers or Dujiangyan's water-guiding wisdom changes how you think about rules and collaboration. At their peaks, human achievements rhyme across fields.

---

## Our Curation Principles

Taste Atlas is neither an exhaustive encyclopedia nor an anxiety-inducing reading backlog. Every entry is chosen against five deliberate principles:

1. **Timeless Over Trending**  
   We prioritize motifs that have nourished generations across centuries—from Euclid's *Elements*, the Pantheon, and Dujiangyan to Bauhaus, Shannon's information theory, and the Unix philosophy.
2. **Organized by Aesthetic & Structural Insight, Not Syllabus Chapters**  
   Every entry must answer one question clearly: *why is this beautiful?* Whether it is infinite depth emerging from minimal rules (Go, fractals, Conway's Game of Life), grace forged under severe constraint (Tang poetic meter, Apollo guidance, Nintendo's lateral thinking), or compassionate clarity in the face of human nature (Ozu's cinema, Sima Qian's *Shiji*, constitutional checks and balances).
3. **Bridging Disciplines & Traditions**  
   Science, art, literature, craft, engineering, life, and civilization sit side by side, balancing Eastern and Western traditions—with explicit **cross-domain connections** linking every motif to unexpected kin in other fields.
4. **Low-Friction, Firsthand Entry Points**  
   Taste is not memorized from summaries; it grows by zooming into a painting, listening undisturbed to an eight-minute movement, reading ten pages of a primary text, or playing an interactive experiment. Each entry curates concrete 15–30 minute starting points alongside a question to spark reflection.
5. **Pluralism, Attribution, and Breathing Room**  
   In domains without a single final answer—philosophy, history, politics, and jurisprudence—perspectives are clearly attributed to their thinkers and traditions, highlighting both their elegance and their real-world tensions without dogma.

---

## Atlas Overview (7 Pillars · 21 Domains · 105 Motifs)

| Pillar | Domains |
| :--- | :--- |
| **1. Mathematics, Physics & Information** | `01` Mathematics · `02` Physics · `03` Computing & Information |
| **2. Visual, Spatial & Sonic Arts** | `04` Painting & Photography · `05` Architecture & Gardens · `06` Music |
| **3. Narrative & Empathy** | `07` Literature & Poetry · `08` Cinema & Animation |
| **4. Design, Script & Craft** | `09` Industrial & Product Design · `10` Typography & Calligraphy · `11` Traditional Craft & Objects |
| **5. Engineering & Systems** | `12` Grand Engineering & Space · `13` Software & Systems |
| **6. Life & Mind** | `14` Life Science · `15` Philosophy · `21` Psychology |
| **7. Civilization & Order** | `16` Economics & Game Theory · `17` Play & Everyday Art · `18` Politics & Jurisprudence · `19` History · `20` Linguistics |

See [`atlas/index.json`](atlas/index.json) for the full map and [`atlas/`](atlas/) for each domain file.

> Note: Entries in `atlas/*.json` are currently written in Simplified Chinese with English titles and bilingual keywords. Translations and new motifs are warmly welcomed via pull request.

---

## How to Use

Open the **[Interactive Taste Atlas](https://richard5087.github.io/taste-atlas/)** directly in your browser (or clone the repo and open `index.html` locally) to explore all **21 domains, 105 motifs, and 183 cross-domain bridges** as an interactive constellation graph and searchable index (with light/dark themes, reading drawer, and optional local `progress.json` drop-in)—or pair the repository with your own AI Agent to turn the map into a gentle, long-term personal subscription.

### Hand It to Your Agent

Clone the repository (or share its URL with your Agent) and say:

```text
Read AGENTS.md and skills/ in this taste-atlas repository, then run
taste-atlas-onboard to help me build a personal learning plan (focus domains,
serendipity ratio, and cadence) and start periodic drops and reflection notes.
```

### Lightweight CLI (Optional)

An optional Python 3 standard-library script (`scripts/atlas_cli.py`) handles validation, weighted picks, personal notes, and progress summaries:

```bash
python3 scripts/atlas_cli.py init
python3 scripts/atlas_cli.py plan --focus politics-law,architecture --serendipity 0.3
python3 scripts/atlas_cli.py pick
python3 scripts/atlas_cli.py show pol-02
python3 scripts/atlas_cli.py status pol-02 --set unlocked --note "Your reflection"
python3 scripts/atlas_cli.py stats
```

> Personal plans, progress, and notes are stored in the gitignored `workspace/` directory (or any external path set via `TASTE_ATLAS_WORKSPACE`), keeping personal records cleanly separated from upstream updates. See [`docs/methodology.md`](docs/methodology.md) and [`docs/deployment-patterns.md`](docs/deployment-patterns.md) for further guidance.

---

## Repository Structure

```text
taste-atlas/
├── index.html      # Self-contained interactive constellation graph & searchable index
├── atlas/          # Curated atlas (index.json + 21 domain files, 105 classic motifs)
├── skills/         # 4 reusable Agent workflows (onboard / daily / checkin / review)
├── scripts/        # Optional CLI helper & graph HTML builder (scripts/build_graph.py)
├── templates/      # Templates for personal plan, progress, and reflection notes
├── docs/           # Learning methodology, deployment patterns, contributing guide
├── AGENTS.md       # Agent operating guide
└── LICENSE         # MIT License
```

---

## Contributing & License

If a timeless work, idea, or cross-domain connection has profoundly shaped your sensibility, pull requests are welcome. Please read [`docs/contributing.md`](docs/contributing.md) and run `python3 scripts/atlas_cli.py validate` before submitting.

Released under the [MIT License](LICENSE).
