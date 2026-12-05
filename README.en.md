# Taste Atlas

English | [简体中文](README.md) | **[Explore the Interactive Atlas →](https://richard5087.github.io/taste-atlas/)**

> A living seed atlas of human beauty, craft, and timeless ideas across **7 pillars, 21 domains, and 81 curated motifs**.  
> Built to move beyond passive reading lists—cultivating real judgment through **side-by-side contrasts, reasoned cross-domain bridges, and firsthand practice**.

---

## Why Taste Matters More Than Ever

As AI collapses the cost of generating code, images, prose, and proposals toward zero, what increasingly separates enduring work from forgettable noise is **Taste**—not pretension or trivia, but the **cultivated intuition to distinguish what truly holds up from what merely passes**.

Steve Jobs famously said that developing taste comes down to *exposing yourself to the best things that humans have done* and bringing them into your own work. Yet reading 90-word summaries rarely builds taste; **taste grows through contrast and practice**—listening to Glenn Gould's 1955 vs. 1981 *Goldberg Variations* back to back, placing Song Dynasty monochrome restraint beside Dunhuang's Tang maximalist murals, or comparing Luis Barragán's saturated Mexican walls with Peter Zumthor's Alpine stone baths.

---

## An Honest Note: A Living Seed Atlas

Every initial entry in this repository is explicitly marked `curation_stage: "seed"`. This repo does not pretend its author has already mastered all 81 motifs overnight. Instead, it serves as an honest **cold-start map** co-drafted with AI to surface peaks across civilizations—meant to be walked slowly, critiqued firsthand, pruned, and gradually upgraded into `curated` personal judgment over months and years.

---

## Curation Principles

1. **Deliberate Weighting, Never Mechanical Uniformity**  
   Domains are weighted by breadth rather than padded to an artificial quota (from 6 entries in Mathematics, Visual Arts, Architecture, and Music down to 2 in Weiqi & Terroir). Entry points and links vary naturally with substance.
2. **Beyond Minimalism & Single-Culture Bias**  
   Alongside Song restraint, Ozu, and Bauhaus, Taste Atlas intentionally embraces **ornate geometry, Baroque drama, rhythmic vitality, and global traditions**: Islamic Girih quasicrystal tilings & the Alhambra, Indian Raga/Tala & the invention of Zero, West African polyrhythm & Benin Bronzes, Bernini & Caravaggio, Dunhuang Tang murals, Luis Barragán's color architecture, and Latin American magical realism.
3. **Every Cross-Domain Bridge Carries a Concrete Reason**  
   No bare ID arrays. Every link includes an explicit `bridge` explanation—visible both in the CLI and directly inside the interactive constellation graph—stating *why* two distant motifs structurally or historically rhyme.
4. **Built-In A/B Contrast Exercises**  
   No gamified stamp-collecting or badges. Every entry includes a **`contrast`** exercise pairing concrete works or paradigms side by side to train real visual, musical, structural, and intellectual discrimination.
5. **Pluralism & Attribution**  
   On philosophy, history, politics, and law, perspectives are explicitly attributed to their thinkers and traditions, highlighting both brilliance and real-world tensions.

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

Open the **[Interactive Taste Atlas](https://richard5087.github.io/taste-atlas/)** in your browser (or open `index.html` locally) to explore all 21 domains, 81 motifs, A/B contrast exercises, and reasoned bridges—with light/dark themes and optional local `progress.json` import.

### Run as a Long-Term Cognitive Subscription With Your Agent

Clone the repo (or share its URL with your AI Agent) and say:

```text
Read AGENTS.md and skills/ in this taste-atlas repository, then run
taste-atlas-onboard to set up my personal cultivation plan (focus domains,
bridge/serendipity ratio, and cadence) and start periodic contrast-driven drops.
```

### Zero-Dependency CLI (Python 3 Standard Library)

```bash
python3 scripts/atlas_cli.py validate
python3 scripts/atlas_cli.py init
python3 scripts/atlas_cli.py plan --focus politics-law,architecture --bridge 0.2 --serendipity 0.3
python3 scripts/atlas_cli.py pick
python3 scripts/atlas_cli.py show arch-02
python3 scripts/atlas_cli.py status arch-02 --set experienced --note "Your firsthand contrast takeaway"
python3 scripts/atlas_cli.py stats
python3 scripts/build_graph.py
```

Personal state lives in gitignored `workspace/` (or any external directory set via `TASTE_ATLAS_WORKSPACE`), keeping upstream updates conflict-free.

---

## License

Released under the [MIT License](LICENSE).
