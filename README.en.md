# Taste Atlas

English | [简体中文](README.md) | **[Explore the Interactive Atlas →](https://richard5087.github.io/taste-atlas/)**

> An atlas of human beauty, craft, and timeless ideas across **7 pillars, 21 domains, and 81 curated motifs**.  
> Cultivate aesthetic judgment and cross-disciplinary perspective over the long term through **reasoned cross-domain bridges and firsthand experience**.

---

## Why Taste Matters More Than Ever

As AI drives the cost of generating code, images, prose, and proposals toward zero, what separates enduring work from forgettable output is **Taste**—the cultivated intuition to recognize what truly holds up.

Steve Jobs remarked that developing taste comes down to *exposing yourself to the best things that humans have done*, and bringing those sensibilities into your own craft. Deep taste also travels across disciplines: the negative space of Song ceramics sharpens restraint in interface design; the structural symmetry of Bach's counterpoint and the Alhambra's geometry informs software architecture; understanding constitutional balance or Dujiangyan's water-guiding wisdom deepens how we design rules and collaboration.

---

## Curation Principles

1. **Weighted by Depth**  
   Each domain carries as many motifs as its breadth calls for (from 6 in Mathematics, Visual Arts, Architecture, and Music to 2 in Weiqi & Terroir), with entry points and bridges scaled naturally to each subject.
2. **Spanning Aesthetic Poles & Global Traditions**  
   Hold restraint and splendor, silence and exuberance, rigor and intuition in the same frame—bringing together Song ceramics, Bauhaus, and Ozu alongside Islamic Girih quasicrystal geometry and the Alhambra, Indian Raga/Tala and the invention of Zero, West African polyrhythm and Benin Bronzes, Bernini and Caravaggio, Dunhuang Tang murals, Luis Barragán's color architecture, and Latin American magical realism.
3. **Reasoned Cross-Domain Bridges**  
   Every cross-domain connection includes an explicit `bridge` note explaining how two distant works rhyme structurally, historically, or aesthetically—visible directly in both the CLI and the interactive graph.
4. **Low-Friction Primary Entry Points**  
   Each motif pairs concrete 15–30 minute starting points (an artwork to zoom into, a recording to listen to, a short primary text, or an interactive piece) with a question to spark reflection.
5. **Pluralism & Attribution**  
   Across philosophy, history, politics, and law, ideas are attributed to their thinkers and traditions, presenting both their brilliance and their real-world tensions.

---

## Atlas Overview (7 Pillars · 21 Domains · 81 Motifs)

| Pillar | Domains (entry count) |
| :--- | :--- |
| **1. Mathematics, Physics & Information** | `01` Mathematics (6) · `02` Physics (5) · `03` Computing & Information (3) |
| **2. Visual, Spatial & Sonic Arts** | `04` Painting, Sculpture & Photography (6) · `05` Architecture & Gardens (6) · `06` Music (6) |
| **3. Narrative & Empathy** | `07` Literature & Poetry (5) · `08` Cinema & Animation (4) |
| **4. Design, Script & Craft** | `09` Industrial & Product Design (3) · `10` Typography, Calligraphy & Data Viz (3) · `11` Traditional Craft (3) |
| **5. Engineering & Systems** | `12` Grand Engineering & Space (4) · `13` Software & Systems (3) |
| **6. Life & Mind** | `14` Life Science (3) · `15` Philosophy (3) · `16` Psychology (3) |
| **7. Civilization & Order** | `17` Politics & Jurisprudence (4) · `18` Economics & Game Theory (3) · `19` History (3) · `20` Linguistics (3) · `21` Weiqi & Terroir (2) |

---

## How to Use

Open the **[Interactive Taste Atlas](https://richard5087.github.io/taste-atlas/)** in your browser (or open `index.html` locally) to explore all 21 domains, 81 motifs, entry points, and reasoned bridges—with light/dark themes and optional local `progress.json` import.

### Run as a Long-Term Cognitive Subscription With Your Agent

Clone the repo (or share its URL with your AI Agent) and say:

```text
Read AGENTS.md and skills/ in this taste-atlas repository, then run
taste-atlas-onboard to set up my personal cultivation plan (focus domains,
bridge/serendipity ratio, and cadence) and start periodic drops and reflection notes.
```

### Command-Line Tools (Python 3 Standard Library)

```bash
python3 scripts/atlas_cli.py validate
python3 scripts/atlas_cli.py init
python3 scripts/atlas_cli.py plan --focus politics-law,architecture --bridge 0.2 --serendipity 0.3
python3 scripts/atlas_cli.py pick
python3 scripts/atlas_cli.py show arch-02
python3 scripts/atlas_cli.py status arch-02 --set experienced --note "Your reflection note"
python3 scripts/atlas_cli.py stats
python3 scripts/build_graph.py
```

Personal state lives in gitignored `workspace/` (or any external directory set via `TASTE_ATLAS_WORKSPACE`), keeping upstream updates conflict-free.

---

## License

Released under the [MIT License](LICENSE).
