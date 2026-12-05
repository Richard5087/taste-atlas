#!/usr/bin/env python3
"""
Build the self-contained, zero-dependency interactive Taste Atlas graph (index.html)
from atlas/index.json and atlas/*.json.

Usage:
    python3 scripts/build_graph.py
    python3 scripts/build_graph.py --output index.html
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ATLAS_DIR = REPO_ROOT / "atlas"


def load_atlas_bundle() -> dict:
    index = json.loads((ATLAS_DIR / "index.json").read_text(encoding="utf-8"))
    categories = index["categories"]
    cat_map = {c["id"]: c for c in categories}
    domains = []
    entries = []
    entry_ids = set()

    for dm in sorted(index["domains"], key=lambda x: x["order"]):
        d = json.loads((ATLAS_DIR / dm["file"]).read_text(encoding="utf-8"))
        domains.append(
            {
                "id": d["id"],
                "order": d["order"],
                "category_id": d["category_id"],
                "category_name": cat_map[d["category_id"]]["name"],
                "name": d["name"],
                "name_en": d["name_en"],
                "tagline": d["tagline"],
                "entry_ids": [e["id"] for e in d["entries"]],
            }
        )
        for e in d["entries"]:
            entry_ids.add(e["id"])
            entries.append(
                {
                    **e,
                    "domain_id": d["id"],
                    "domain_name": d["name"],
                    "domain_name_en": d["name_en"],
                    "category_id": d["category_id"],
                    "category_name": cat_map[d["category_id"]]["name"],
                }
            )

    # Unique undirected cross-domain / cross-motif reasoned bridge edges
    edge_map: dict[tuple[str, str], dict] = {}
    for e in entries:
        for conn in e["connections"]:
            target = conn["target"]
            reason = conn["bridge"]
            if target in entry_ids and target != e["id"]:
                pair = tuple(sorted((e["id"], target)))
                if pair not in edge_map:
                    edge_map[pair] = {
                        "source": pair[0],
                        "target": pair[1],
                        "bridges": [reason],
                    }
                elif reason not in edge_map[pair]["bridges"]:
                    edge_map[pair]["bridges"].append(reason)

    edges = list(edge_map.values())

    return {
        "version": index.get("version", "1.0.0"),
        "title": index.get("title", "Taste Atlas"),
        "categories": categories,
        "domains": domains,
        "entries": entries,
        "edges": edges,
    }


HTML_TEMPLATE = r"""<!doctype html>
<html lang="zh-CN" data-theme="light">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1"/>
<title>Taste Atlas · 人类之美品味图谱</title>
<style>
  :root {
    color-scheme: light;
    --bg: #F7F4EE;
    --bg-radial: #FDFCF9;
    --bg-edge: #EFE9DC;
    --dot-grid: rgba(90, 82, 70, 0.08);
    --surface: rgba(255, 253, 249, 0.92);
    --surface-solid: #FFFDF9;
    --surface-subtle: rgba(31, 30, 27, 0.04);
    --surface-hover: rgba(31, 30, 27, 0.07);
    --border: rgba(31, 30, 27, 0.11);
    --border-strong: rgba(31, 30, 27, 0.20);
    --text-primary: #1F1E1B;
    --text-secondary: #5E594F;
    --text-muted: #7C766B;
    --shadow: 0 12px 34px rgba(42, 34, 22, 0.11);
    --shadow-sm: 0 2px 10px rgba(42, 34, 22, 0.06);
    --seg-active-bg: #1F1E1B;
    --seg-active-text: #F7F4EE;
    --edge-base: #6B6256;
    --gold-ring: #D49B27;

    /* Validated 7-pillar mineral palette (Light on #F7F4EE: all 5 dataviz checks PASS) */
    --c-math-physics-info: #2A68B8;
    --c-visual-spatial-sound: #C95B2B;
    --c-narrative-empathy: #0E967E;
    --c-design-craft: #B87D0A;
    --c-engineering-systems: #D14B88;
    --c-life-mind: #1F7A33;
    --c-civilization-order: #6E52CC;
  }

  :root[data-theme="dark"] {
    color-scheme: dark;
    --bg: #0E1015;
    --bg-radial: #181E2C;
    --bg-edge: #0B0D12;
    --dot-grid: rgba(255, 255, 255, 0.05);
    --surface: rgba(19, 23, 33, 0.92);
    --surface-solid: #151924;
    --surface-subtle: rgba(255, 255, 255, 0.045);
    --surface-hover: rgba(255, 255, 255, 0.085);
    --border: rgba(255, 255, 255, 0.10);
    --border-strong: rgba(255, 255, 255, 0.20);
    --text-primary: #ECE8DF;
    --text-secondary: #B4BAC7;
    --text-muted: #848B9C;
    --shadow: 0 16px 42px rgba(0, 0, 0, 0.50);
    --shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.30);
    --seg-active-bg: rgba(255, 255, 255, 0.14);
    --seg-active-text: #F5F1E8;
    --edge-base: #C8D0E4;
    --gold-ring: #E6B54C;

    /* Validated 7-pillar mineral palette (Dark on #0E1015: all 5 dataviz checks PASS) */
    --c-math-physics-info: #4B8FE8;
    --c-visual-spatial-sound: #D97642;
    --c-narrative-empathy: #2FA98E;
    --c-design-craft: #C49030;
    --c-engineering-systems: #CE598A;
    --c-life-mind: #5CA84A;
    --c-civilization-order: #947BE8;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%; height: 100%; overflow: hidden;
    background: var(--bg); color: var(--text-primary);
    font-family: "Noto Sans CJK SC", "PingFang SC", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    -webkit-font-smoothing: antialiased;
  }

  /* Subtle archival background */
  .stage {
    position: fixed; inset: 0;
    background:
      radial-gradient(circle at 48% 46%, var(--bg-radial) 0%, var(--bg) 58%, var(--bg-edge) 100%);
  }
  .stage::before {
    content: ""; position: absolute; inset: 0; pointer-events: none;
    background-image: radial-gradient(var(--dot-grid) 1px, transparent 1px);
    background-size: 34px 34px;
  }

  #graph-canvas {
    position: absolute; inset: 0; width: 100%; height: 100%;
    display: block; cursor: grab;
  }
  #graph-canvas.dragging { cursor: grabbing; }
  #graph-canvas.pointer { cursor: pointer; }

  /* Top Floating Chrome */
  .topbar {
    position: fixed; top: 18px; left: 22px; right: 22px; z-index: 30;
    display: flex; align-items: center; justify-content: space-between; gap: 12px;
    pointer-events: none; transition: right 0.28s cubic-bezier(.22,1,.36,1);
  }
  body.drawer-open .topbar { right: 458px; }
  body.no-anim * { transition: none !important; }

  .brand {
    pointer-events: auto;
    display: flex; align-items: baseline; gap: 11px;
    background: var(--surface); backdrop-filter: blur(12px);
    border: 1px solid var(--border); border-radius: 10px;
    padding: 8px 15px; box-shadow: var(--shadow-sm);
  }
  .brand-title {
    font-family: "Noto Serif CJK SC", "Songti SC", Georgia, serif;
    font-size: 17.5px; font-weight: 700; letter-spacing: 0.3px;
    color: var(--text-primary);
  }
  .brand-sub { font-size: 12px; color: var(--text-muted); white-space: nowrap; }
  .progress-pill {
    display: none; align-items: center; gap: 5px;
    font-size: 11.5px; font-weight: 600; color: var(--text-primary);
    padding: 2px 8px; border-radius: 999px;
    background: rgba(212, 155, 39, 0.16); border: 1px solid rgba(212, 155, 39, 0.45);
  }
  .progress-pill.visible { display: inline-flex; }

  .top-actions {
    pointer-events: auto; display: flex; align-items: center; gap: 8px;
  }

  .search-wrap { position: relative; }
  .search-input {
    width: 256px; height: 36px;
    background: var(--surface); backdrop-filter: blur(12px);
    border: 1px solid var(--border); border-radius: 9px;
    padding: 0 42px 0 12px; font-size: 12.5px; color: var(--text-primary);
    outline: none; box-shadow: var(--shadow-sm);
    transition: border-color 0.15s, width 0.2s;
  }
  .search-input::placeholder { color: var(--text-muted); }
  .search-input:focus { border-color: var(--border-strong); width: 292px; }
  .search-kbd {
    position: absolute; right: 9px; top: 50%; transform: translateY(-50%);
    font-size: 10.5px; padding: 2px 5px; border-radius: 4px;
    background: var(--surface-subtle); color: var(--text-muted); pointer-events: none;
  }
  .search-results {
    position: absolute; top: 42px; left: 0; right: 0; max-height: 360px; overflow-y: auto;
    background: var(--surface-solid); border: 1px solid var(--border);
    border-radius: 10px; box-shadow: var(--shadow); padding: 6px;
    display: none; z-index: 60;
  }
  .search-results.open { display: block; }
  .sr-item {
    display: flex; align-items: center; gap: 9px; padding: 8px 10px;
    border-radius: 7px; cursor: pointer; transition: background 0.12s;
  }
  .sr-item:hover, .sr-item.active { background: var(--surface-hover); }
  .sr-title { font-size: 13px; font-weight: 600; color: var(--text-primary); }
  .sr-meta { font-size: 11px; color: var(--text-muted); margin-top: 1px; }
  .sr-empty { padding: 14px; text-align: center; font-size: 12px; color: var(--text-muted); }

  .seg {
    display: flex; background: var(--surface); backdrop-filter: blur(12px);
    border: 1px solid var(--border); border-radius: 9px; padding: 3px;
    box-shadow: var(--shadow-sm);
  }
  .seg button {
    border: none; background: transparent; color: var(--text-secondary);
    font-size: 12px; padding: 5px 11px; border-radius: 6px; cursor: pointer;
    font-family: inherit; transition: background 0.15s, color 0.15s;
  }
  .seg button.active {
    background: var(--seg-active-bg); color: var(--seg-active-text); font-weight: 600;
  }

  .btn {
    height: 36px; padding: 0 11px; border-radius: 9px;
    background: var(--surface); backdrop-filter: blur(12px);
    border: 1px solid var(--border); color: var(--text-primary);
    font-size: 12px; font-family: inherit; cursor: pointer;
    display: inline-flex; align-items: center; gap: 5px;
    box-shadow: var(--shadow-sm); transition: background 0.15s, border-color 0.15s;
  }
  .btn:hover { background: var(--surface-solid); border-color: var(--border-strong); }

  /* Bottom Pillar Filter Legend */
  .legend-bar {
    position: fixed; bottom: 18px; left: 22px; z-index: 25;
    display: flex; flex-wrap: wrap; gap: 7px; max-width: calc(100vw - 220px);
    transition: max-width 0.28s;
  }
  body.drawer-open .legend-bar { max-width: calc(100vw - 640px); }

  .pill {
    display: inline-flex; align-items: center; gap: 7px;
    padding: 6px 11px; border-radius: 999px; font-size: 12px;
    background: var(--surface); backdrop-filter: blur(10px);
    border: 1px solid var(--border); color: var(--text-primary);
    cursor: pointer; user-select: none; box-shadow: var(--shadow-sm);
    transition: transform 0.12s, border-color 0.15s, opacity 0.15s, background 0.15s;
  }
  .pill:hover { border-color: var(--border-strong); transform: translateY(-1px); }
  .pill.dim { opacity: 0.45; }
  .pill.active { font-weight: 600; border-color: var(--border-strong); background: var(--surface-solid); }
  .dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; display: inline-block; }

  /* Bottom-Right Graph Controls & Obsidian-style Gear Popover */
  .zoom-box {
    position: fixed; bottom: 18px; right: 22px; z-index: 25;
    display: flex; gap: 6px; transition: right 0.28s cubic-bezier(.22,1,.36,1);
  }
  body.drawer-open .zoom-box { right: 458px; }
  .zbtn {
    width: 34px; height: 34px; border-radius: 8px;
    background: var(--surface); backdrop-filter: blur(10px);
    border: 1px solid var(--border); color: var(--text-secondary);
    font-size: 14px; cursor: pointer; display: flex; align-items: center; justify-content: center;
    box-shadow: var(--shadow-sm); transition: background 0.15s, color 0.15s;
  }
  .zbtn:hover, .zbtn.active { background: var(--surface-solid); color: var(--text-primary); border-color: var(--border-strong); }

  .gear-popover {
    position: fixed; bottom: 60px; right: 22px; width: 248px; z-index: 35;
    background: var(--surface-solid); border: 1px solid var(--border);
    border-radius: 12px; padding: 14px 15px; box-shadow: var(--shadow);
    display: none; flex-direction: column; gap: 11px;
    transition: right 0.28s cubic-bezier(.22,1,.36,1);
  }
  body.drawer-open .gear-popover { right: 454px; }
  .gear-popover.open { display: flex; }
  .gp-title { font-size: 11.5px; font-weight: 700; color: var(--text-muted); letter-spacing: 0.5px; }
  .gp-row { display: flex; align-items: center; justify-content: space-between; font-size: 12px; color: var(--text-primary); gap: 8px; }
  .gp-slider { width: 100%; accent-color: var(--text-primary); cursor: pointer; }
  .gp-divider { height: 1px; background: var(--border); margin: 2px 0; }
  .gp-upload {
    width: 100%; padding: 7px 10px; border-radius: 7px; font-size: 11.5px;
    border: 1px dashed var(--border-strong); background: var(--surface-subtle);
    color: var(--text-secondary); cursor: pointer; text-align: center;
  }
  .gp-upload:hover { background: var(--surface-hover); color: var(--text-primary); }

  /* Floating Hover Preview Card */
  .hover-card {
    position: fixed; z-index: 28; width: 308px; pointer-events: none;
    background: var(--surface-solid); border: 1px solid var(--border);
    border-top: 3px solid var(--c-math-physics-info);
    border-radius: 12px; padding: 14px 15px; box-shadow: var(--shadow);
    opacity: 0; transform: translateY(4px);
    transition: opacity 0.14s ease, transform 0.14s ease;
  }
  .hover-card.visible { opacity: 1; transform: translateY(0); }
  .hc-meta { display: flex; align-items: center; gap: 7px; font-size: 11.5px; color: var(--text-muted); margin-bottom: 5px; }
  .hc-title {
    font-family: "Noto Serif CJK SC", "Songti SC", Georgia, serif;
    font-size: 15.5px; font-weight: 700; color: var(--text-primary); line-height: 1.35;
  }
  .hc-why { font-size: 12px; color: var(--text-secondary); line-height: 1.62; margin-top: 7px; }
  .hc-foot {
    margin-top: 10px; padding-top: 8px; border-top: 1px solid var(--border);
    font-size: 11px; color: var(--text-muted); display: flex; justify-content: space-between;
  }

  /* Right Editorial Reading Drawer */
  .drawer {
    position: fixed; top: 16px; right: 16px; bottom: 16px; width: 422px; z-index: 40;
    background: var(--surface-solid); border: 1px solid var(--border);
    border-radius: 14px; box-shadow: var(--shadow);
    display: flex; flex-direction: column; overflow: hidden;
    transform: translateX(460px); opacity: 0; pointer-events: none;
    transition: transform 0.28s cubic-bezier(.22,1,.36,1), opacity 0.22s ease;
  }
  body.drawer-open .drawer { transform: translateX(0); opacity: 1; pointer-events: auto; }

  .drawer-head {
    padding: 18px 20px 14px; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
  }
  .drawer-eyebrow { display: flex; align-items: center; gap: 7px; font-size: 12px; color: var(--text-secondary); }
  .drawer-close {
    width: 28px; height: 28px; border-radius: 7px; border: 1px solid var(--border);
    background: transparent; color: var(--text-muted); cursor: pointer; font-size: 15px;
    display: flex; align-items: center; justify-content: center;
  }
  .drawer-close:hover { background: var(--surface-hover); color: var(--text-primary); }

  .drawer-scroll {
    flex: 1; overflow-y: auto; padding: 18px 20px 22px;
    display: flex; flex-direction: column; gap: 16px;
  }
  .d-title-row { display: flex; align-items: flex-start; justify-content: space-between; gap: 10px; }
  .d-title {
    font-family: "Noto Serif CJK SC", "Songti SC", Georgia, serif;
    font-size: 21px; font-weight: 700; line-height: 1.32; color: var(--text-primary);
  }
  .d-title-en { font-size: 12.5px; color: var(--text-muted); margin-top: 3px; }
  .motif-badge {
    padding: 3px 9px; border-radius: 999px; font-size: 11px; white-space: nowrap;
    background: var(--surface-subtle); color: var(--text-secondary);
    border: 1px solid var(--border); flex-shrink: 0; margin-top: 3px;
  }
  .status-banner {
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
    padding: 9px 12px; border-radius: 9px; font-size: 12px;
    background: rgba(212, 155, 39, 0.12); border: 1px solid rgba(212, 155, 39, 0.35);
    color: var(--text-primary);
  }
  .why-box {
    padding: 13px 15px; border-radius: 10px;
    background: var(--surface-subtle); border-left: 3px solid var(--c-math-physics-info);
    font-size: 13px; line-height: 1.72; color: var(--text-primary);
  }
  .contrast-box {
    padding: 12px 14px; border-radius: 10px;
    background: var(--surface-subtle); border: 1px solid var(--border);
    font-size: 12.5px; line-height: 1.66; color: var(--text-primary);
  }
  .contrast-head {
    font-size: 11px; font-weight: 700; letter-spacing: 0.5px;
    color: var(--text-muted); margin-bottom: 5px;
  }
  .stage-tag {
    font-size: 10.5px; padding: 2px 7px; border-radius: 999px;
    background: var(--surface-subtle); color: var(--text-muted);
    border: 1px solid var(--border);
  }
  .stage-tag.curated {
    background: rgba(212, 155, 39, 0.14); border-color: rgba(212, 155, 39, 0.45);
    color: var(--text-primary); font-weight: 600;
  }
  .bridge-reason {
    font-size: 11.5px; color: var(--text-secondary); line-height: 1.52; margin-top: 4px;
  }
  .sec-label {
    font-size: 11px; letter-spacing: 0.6px; text-transform: uppercase;
    color: var(--text-muted); margin-bottom: 8px; font-weight: 700;
  }
  .figures { font-size: 12.5px; color: var(--text-secondary); line-height: 1.55; }
  .chips { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
  .chip {
    font-size: 11.5px; padding: 3px 9px; border-radius: 6px;
    background: var(--surface-subtle); color: var(--text-secondary);
    border: 1px solid var(--border);
  }
  .ep-list { display: flex; flex-direction: column; gap: 8px; }
  .ep-item {
    display: flex; gap: 10px; align-items: flex-start;
    padding: 10px 12px; border-radius: 9px;
    background: var(--surface-subtle); border: 1px solid var(--border);
  }
  .ep-tag {
    font-size: 9.5px; font-weight: 700; padding: 2px 6px; border-radius: 4px;
    background: var(--surface-hover); color: var(--text-secondary);
    flex-shrink: 0; margin-top: 2px; letter-spacing: 0.4px;
  }
  .ep-title { font-size: 12.5px; font-weight: 600; color: var(--text-primary); line-height: 1.4; }
  .ep-note { font-size: 11.5px; color: var(--text-muted); line-height: 1.52; margin-top: 3px; }
  .prompt-box {
    padding: 12px 14px; border-radius: 10px;
    background: var(--surface-subtle); border: 1px solid var(--border);
    font-size: 12.5px; line-height: 1.65; color: var(--text-secondary);
  }
  .prompt-box strong { color: var(--text-primary); }
  .bridges { display: flex; flex-direction: column; gap: 6px; }
  .bridge-item {
    display: flex; align-items: center; gap: 10px;
    padding: 9px 11px; border-radius: 9px; cursor: pointer;
    background: var(--surface-subtle); border: 1px solid var(--border);
    transition: background 0.14s, border-color 0.14s, transform 0.12s;
  }
  .bridge-item:hover { background: var(--surface-hover); border-color: var(--border-strong); transform: translateX(2px); }
  .bridge-body { flex: 1; min-width: 0; }
  .bridge-title { font-size: 12.5px; font-weight: 600; color: var(--text-primary); }
  .bridge-meta { font-size: 11px; color: var(--text-muted); margin-top: 1px; }
  .bridge-arrow { color: var(--text-muted); font-size: 13px; }

  /* Table / Index View (Accessible Complement to Graph) */
  .table-view {
    position: fixed; inset: 0; z-index: 20;
    background: var(--bg); overflow-y: auto;
    padding: 84px 36px 48px; display: none;
  }
  body.mode-table .table-view { display: block; }
  body.mode-table .legend-bar, body.mode-table .zoom-box, body.mode-table .gear-popover, body.mode-table .hover-card { display: none !important; }
  body.drawer-open.mode-table .table-view { padding-right: 468px; }

  .table-wrap { max-width: 1180px; margin: 0 auto; }
  .table-filters { display: flex; flex-wrap: wrap; gap: 7px; margin-bottom: 18px; }
  .atlas-table {
    width: 100%; border-collapse: collapse; font-size: 13px;
    background: var(--surface-solid); border: 1px solid var(--border); border-radius: 12px;
    overflow: hidden; box-shadow: var(--shadow-sm);
  }
  .atlas-table th {
    text-align: left; padding: 11px 14px; font-size: 11.5px; font-weight: 700;
    color: var(--text-muted); background: var(--surface-subtle); border-bottom: 1px solid var(--border);
    letter-spacing: 0.4px;
  }
  .atlas-table td {
    padding: 11px 14px; border-bottom: 1px solid var(--border); vertical-align: top;
    color: var(--text-primary); line-height: 1.5;
  }
  .atlas-table tr:last-child td { border-bottom: none; }
  .atlas-table tbody tr { cursor: pointer; transition: background 0.12s; }
  .atlas-table tbody tr:hover { background: var(--surface-hover); }
  .td-sub { font-size: 11.5px; color: var(--text-muted); margin-top: 2px; }
  .td-why { font-size: 12px; color: var(--text-secondary); max-width: 440px; }

  /* Subtle drag-drop hint overlay */
  .drop-overlay {
    position: fixed; inset: 0; z-index: 90; pointer-events: none;
    background: rgba(212, 155, 39, 0.10); border: 3px dashed var(--gold-ring);
    display: none; align-items: center; justify-content: center;
    font-size: 18px; font-weight: 700; color: var(--text-primary);
    backdrop-filter: blur(4px);
  }
  .drop-overlay.active { display: flex; }

  @media (max-width: 900px) {
    .brand-sub { display: none; }
    .search-input { width: 150px; }
    .search-input:focus { width: 190px; }
    .drawer { left: 12px; right: 12px; width: auto; top: auto; height: 72vh; }
    body.drawer-open .topbar { right: 22px; }
    body.drawer-open .zoom-box { right: 22px; }
  }
</style>
</head>
<body>
  <div class="stage">
    <canvas id="graph-canvas"></canvas>
  </div>

  <header class="topbar">
    <div class="brand">
      <span class="brand-title">Taste Atlas</span>
      <span class="brand-sub" id="brand-sub">7 板块 · 21 领域 · 105 母题</span>
      <span class="progress-pill" id="progress-pill">★ <span id="progress-count">0/105</span></span>
    </div>
    <div class="top-actions">
      <div class="search-wrap">
        <input id="search-input" class="search-input" type="text" placeholder="搜索母题、人物、概念…" autocomplete="off"/>
        <span class="search-kbd">⌘K</span>
        <div id="search-results" class="search-results"></div>
      </div>
      <div class="seg" role="tablist" aria-label="视图切换">
        <button id="btn-view-graph" class="active" type="button">星图 Graph</button>
        <button id="btn-view-table" type="button">索引 Table</button>
      </div>
      <button id="btn-theme" class="btn" type="button" title="切换深浅色主题">☾ 暗色</button>
    </div>
  </header>

  <div id="hover-card" class="hover-card" aria-hidden="true"></div>
  <div id="legend-bar" class="legend-bar" aria-label="板块筛选"></div>

  <div class="zoom-box">
    <button id="btn-zoom-out" class="zbtn" type="button" title="缩小">−</button>
    <button id="btn-zoom-in" class="zbtn" type="button" title="放大">+</button>
    <button id="btn-zoom-reset" class="zbtn" type="button" title="重置全景">◎</button>
    <button id="btn-gear" class="zbtn" type="button" title="图谱显示设置">⚙</button>
  </div>

  <div id="gear-popover" class="gear-popover">
    <div class="gp-title">图谱显示调节</div>
    <label class="gp-row"><span>显示跨界连线</span><input id="opt-bridges" type="checkbox" checked/></label>
    <label class="gp-row"><span>显示领域标签</span><input id="opt-domain-labels" type="checkbox" checked/></label>
    <label class="gp-row"><span>常驻母题标签</span><input id="opt-motif-labels" type="checkbox"/></label>
    <div>
      <div class="gp-row" style="margin-bottom:4px;"><span>连线可见度</span><span id="val-edge-alpha">16%</span></div>
      <input id="opt-edge-alpha" class="gp-slider" type="range" min="4" max="45" value="16"/>
    </div>
    <div>
      <div class="gp-row" style="margin-bottom:4px;"><span>星团呼吸斥力</span><span id="val-repel">中</span></div>
      <input id="opt-repel" class="gp-slider" type="range" min="50" max="170" value="100"/>
    </div>
    <div class="gp-divider"></div>
    <button id="btn-import-progress" class="gp-upload" type="button">导入本地 progress.json 点亮已学星辰</button>
    <input id="file-progress" type="file" accept=".json,application/json" style="display:none"/>
  </div>

  <aside id="drawer" class="drawer" aria-label="详情阅读抽屉">
    <div class="drawer-head">
      <div id="drawer-eyebrow" class="drawer-eyebrow"></div>
      <button id="drawer-close" class="drawer-close" type="button" title="关闭 (Esc)">×</button>
    </div>
    <div id="drawer-scroll" class="drawer-scroll"></div>
  </aside>

  <main id="table-view" class="table-view">
    <div class="table-wrap">
      <div id="table-filters" class="table-filters"></div>
      <table class="atlas-table">
        <thead>
          <tr>
            <th style="width:140px">领域</th>
            <th style="width:230px">母题与作品</th>
            <th>为什么美</th>
            <th style="width:175px">代表人物</th>
            <th style="width:86px">跨界连线</th>
          </tr>
        </thead>
        <tbody id="table-body"></tbody>
      </table>
    </div>
  </main>

  <div id="drop-overlay" class="drop-overlay">松开以导入本地 progress.json 点亮成就星辰</div>

  <script id="atlas-data" type="application/json">__ATLAS_JSON__</script>
  <script>
  (() => {
    const DATA = JSON.parse(document.getElementById("atlas-data").textContent);

    // Validated dataviz 7-pillar palettes (both pass 5/5 checks with 0 warnings)
    const PALETTES = {
      light: {
        surface: "#F7F4EE",
        ink: "#1F1E1B",
        inkMuted: "#6B655B",
        edgeBase: "#6B6256",
        labelBg: "rgba(255,253,249,0.92)",
        labelBorder: "rgba(31,30,27,0.16)",
        gold: "#D49B27",
        cats: {
          "math-physics-info": "#2A68B8",
          "visual-spatial-sound": "#C95B2B",
          "narrative-empathy": "#0E967E",
          "design-craft": "#B87D0A",
          "engineering-systems": "#D14B88",
          "life-mind": "#1F7A33",
          "civilization-order": "#6E52CC"
        }
      },
      dark: {
        surface: "#0E1015",
        ink: "#ECE8DF",
        inkMuted: "#9BA0AC",
        edgeBase: "#C8D0E4",
        labelBg: "rgba(21,25,36,0.94)",
        labelBorder: "rgba(255,255,255,0.18)",
        gold: "#E6B54C",
        cats: {
          "math-physics-info": "#4B8FE8",
          "visual-spatial-sound": "#D97642",
          "narrative-empathy": "#2FA98E",
          "design-craft": "#C49030",
          "engineering-systems": "#CE598A",
          "life-mind": "#5CA84A",
          "civilization-order": "#947BE8"
        }
      }
    };

    const catMap = Object.fromEntries(DATA.categories.map(c => [c.id, c]));
    const domainMap = Object.fromEntries(DATA.domains.map(d => [d.id, d]));
    const entryMap = Object.fromEntries(DATA.entries.map(e => [e.id, e]));

    // Build bidirectional reasoned adjacency (true Obsidian backlinks with concrete reasons!)
    const adj = {};
    const bridgeReasonMap = {};
    DATA.entries.forEach(e => { adj[e.id] = new Set(); });
    DATA.edges.forEach(ed => {
      adj[ed.source].add(ed.target);
      adj[ed.target].add(ed.source);
      const k = ed.source + "|" + ed.target;
      bridgeReasonMap[k] = ed.bridges[0] || "";
    });
    // Prefer entry's own authored outgoing bridge text when present
    DATA.entries.forEach(e => {
      (e.connections || []).forEach(c => {
        if (c && c.target && c.bridge) {
          bridgeReasonMap[e.id + "->" + c.target] = c.bridge;
        }
      });
    });
    function getBridgeReason(fromId, toId) {
      if (bridgeReasonMap[fromId + "->" + toId]) return bridgeReasonMap[fromId + "->" + toId];
      if (bridgeReasonMap[toId + "->" + fromId]) return bridgeReasonMap[toId + "->" + fromId];
      const k = [fromId, toId].sort().join("|");
      return bridgeReasonMap[k] || "";
    }
    document.getElementById("brand-sub").textContent =
      `${DATA.categories.length} 板块 · ${DATA.domains.length} 领域 · ${DATA.entries.length} 母题`;

    // App State (Scheme B Light by default!)
    let theme = "light";
    try {
      const saved = localStorage.getItem("taste-atlas-theme");
      if (saved === "dark" || saved === "light") theme = saved;
    } catch {}
    document.documentElement.dataset.theme = theme;

    const state = {
      view: "graph",
      activeCategory: null,
      selectedNode: null,   // { kind: "motif"|"domain", id }
      hoveredNode: null,    // { kind: "motif"|"domain", id }
      showBridges: true,
      showDomainLabels: true,
      showMotifLabels: false,
      edgeAlpha: 0.16,
      repelScale: 1.0,
      progress: {},         // optional imported progress.json entries map
      cam: { x: 0, y: 0, k: 1, tx: 0, ty: 0, tk: 1 },
      draggingNode: null,
      panning: false,
      panStart: null,
      mouseDownPos: null,
      mouse: { x: 0, y: 0 },
      alpha: 0.35
    };

    // Build simulation nodes in world space (centered at 0,0, ~1400x860 span)
    const catOrder = [
      "math-physics-info",
      "engineering-systems",
      "design-craft",
      "visual-spatial-sound",
      "narrative-empathy",
      "life-mind",
      "civilization-order"
    ];
    const catDomains = Object.fromEntries(catOrder.map(c => [c, []]));
    DATA.domains.forEach(d => catDomains[d.category_id].push(d));

    const nodes = [];
    const nodeByKey = {};
    const totalD = DATA.domains.length;
    const rx = 510, ry = 315;
    let curAng = -Math.PI * 0.85;

    catOrder.forEach(cid => {
      const dlist = catDomains[cid];
      const span = 2 * Math.PI * (dlist.length / totalD);
      dlist.forEach((d, i) => {
        const ang = curAng + span * ((i + 0.5) / dlist.length);
        let ring = (i % 2 === 0) ? 0.94 : 0.61;
        if (cid === "civilization-order" && i === 2) ring = 0.40;
        const dx = rx * ring * Math.cos(ang);
        const dy = ry * ring * Math.sin(ang);
        const dn = {
          key: "d:" + d.id, kind: "domain", id: d.id,
          category_id: d.category_id, label: d.name,
          x: dx, y: dy, vx: 0, vy: 0, ax: dx, ay: dy, r: 10
        };
        nodes.push(dn);
        nodeByKey[dn.key] = dn;

        const nM = d.entry_ids.length;
        d.entry_ids.forEach((eid, j) => {
          const mAng = ang + (2 * Math.PI * j / nM) + 0.35;
          const mr = 58 * (0.86 + 0.26 * ((j * 7 + i) % 3) / 2);
          const mx = dx + mr * Math.cos(mAng);
          const my = dy + mr * Math.sin(mAng);
          const mn = {
            key: "m:" + eid, kind: "motif", id: eid,
            domain_id: d.id, category_id: d.category_id,
            label: entryMap[eid].title,
            x: mx, y: my, vx: 0, vy: 0, ax: mx, ay: my, r: 5
          };
          nodes.push(mn);
          nodeByKey[mn.key] = mn;
        });
      });
      curAng += span;
    });

    // Pre-settle initial layout cleanly before first paint (zero chaotic burst on load)
    function stepPhysics(iterations = 1, damp = 0.82) {
      const n = nodes.length;
      const rep = state.repelScale;
      for (let it = 0; it < iterations; it++) {
        for (let i = 0; i < n; i++) {
          const a = nodes[i];
          for (let j = i + 1; j < n; j++) {
            const b = nodes[j];
            let dx = a.x - b.x, dy = a.y - b.y;
            let dist = Math.hypot(dx, dy) + 0.01;
            const minD = (a.kind === "domain" && b.kind === "domain") ? 128 * rep
              : (a.kind === "domain" || b.kind === "domain") ? 56 * rep : 36 * rep;
            if (dist < minD) {
              const push = (minD - dist) * 0.14;
              const ux = dx / dist, uy = dy / dist;
              a.vx += ux * push; a.vy += uy * push;
              b.vx -= ux * push; b.vy -= uy * push;
            }
          }
        }
        // Soft springs: motif -> parent domain + gentle constellation anchor
        for (let i = 0; i < n; i++) {
          const nd = nodes[i];
          if (state.draggingNode === nd) { nd.vx = 0; nd.vy = 0; continue; }
          const pull = nd.kind === "domain" ? 0.025 : 0.008;
          nd.vx += (nd.ax - nd.x) * pull;
          nd.vy += (nd.ay - nd.y) * pull;
          if (nd.kind === "motif") {
            const p = nodeByKey["d:" + nd.domain_id];
            const dx = p.x - nd.x, dy = p.y - nd.y;
            const dist = Math.hypot(dx, dy) + 0.01;
            const target = 56 * (0.88 + 0.12 * rep);
            const sp = (dist - target) * 0.055;
            nd.vx += (dx / dist) * sp;
            nd.vy += (dy / dist) * sp;
          }
        }
        // Gentle pull along cross-domain bridges when dragging a motif
        if (state.draggingNode && state.draggingNode.kind === "motif") {
          const src = state.draggingNode;
          adj[src.id].forEach(tid => {
            const tn = nodeByKey["m:" + tid];
            if (tn) {
              tn.vx += (src.x - tn.x) * 0.004;
              tn.vy += (src.y - tn.y) * 0.004;
            }
          });
        }
        for (let i = 0; i < n; i++) {
          const nd = nodes[i];
          if (state.draggingNode === nd) continue;
          nd.vx *= damp; nd.vy *= damp;
          nd.x += nd.vx; nd.y += nd.vy;
        }
      }
    }
    stepPhysics(120, 0.72);
    nodes.forEach(nd => { nd.vx = 0; nd.vy = 0; });

    // Canvas setup
    const canvas = document.getElementById("graph-canvas");
    const ctx = canvas.getContext("2d");
    let vw = window.innerWidth, vh = window.innerHeight, dpr = Math.min(window.devicePixelRatio || 1, 2);

    function resize() {
      vw = window.innerWidth; vh = window.innerHeight;
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.round(vw * dpr);
      canvas.height = Math.round(vh * dpr);
      canvas.style.width = vw + "px";
      canvas.style.height = vh + "px";
    }

    function fitCamera(immediate = false) {
      const rightReserve = document.body.classList.contains("drawer-open") && vw > 900 ? 440 : 0;
      const availW = Math.max(320, vw - rightReserve - 100);
      const availH = Math.max(280, vh - 170);
      let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
      nodes.forEach(nd => {
        if (nd.x < minX) minX = nd.x; if (nd.x > maxX) maxX = nd.x;
        if (nd.y < minY) minY = nd.y; if (nd.y > maxY) maxY = nd.y;
      });
      const bw = maxX - minX + 120;
      const bh = maxY - minY + 110;
      const k = Math.min(1.22, Math.max(0.45, Math.min(availW / bw, availH / bh)));
      const cx = (minX + maxX) / 2;
      const cy = (minY + maxY) / 2;
      const targetScreenX = (vw - rightReserve) / 2;
      const targetScreenY = vh / 2 + 6;
      state.cam.tk = k;
      state.cam.tx = targetScreenX - cx * k;
      state.cam.ty = targetScreenY - cy * k;
      if (immediate) {
        state.cam.k = state.cam.tk;
        state.cam.x = state.cam.tx;
        state.cam.y = state.cam.ty;
      }
    }

    function focusCameraOn(nd, targetZoom = null) {
      const rightReserve = (vw > 900) ? 458 : 0;
      const availW = Math.max(320, vw - rightReserve - 160);
      const availH = Math.max(280, vh - 210);

      // Frame the selected motif together with all its cross-domain neighbors so the entire bridge constellation stays in view!
      if (nd.kind === "motif" && !targetZoom) {
        const group = [nd];
        adj[nd.id].forEach(nid => {
          const tn = nodeByKey["m:" + nid];
          if (tn) group.push(tn);
        });
        let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
        group.forEach(g => {
          if (g.x < minX) minX = g.x; if (g.x > maxX) maxX = g.x;
          if (g.y < minY) minY = g.y; if (g.y > maxY) maxY = g.y;
        });
        const spanW = Math.max(240, maxX - minX + 160);
        const spanH = Math.max(180, maxY - minY + 140);
        const fitK = Math.min(1.16, Math.max(0.72, Math.min(availW / spanW, availH / spanH)));
        const cx = (minX + maxX) / 2;
        const cy = (minY + maxY) / 2;
        state.cam.tk = fitK;
        state.cam.tx = (vw - rightReserve) / 2 - cx * fitK;
        state.cam.ty = vh / 2 + 8 - cy * fitK;
        return;
      }

      const k = targetZoom || Math.max(state.cam.tk, 1.02);
      state.cam.tk = Math.min(2.1, k);
      state.cam.tx = (vw - rightReserve) / 2 - nd.x * state.cam.tk;
      state.cam.ty = vh / 2 + 4 - nd.y * state.cam.tk;
    }

    function screenToWorld(sx, sy) {
      return {
        x: (sx - state.cam.x) / state.cam.k,
        y: (sy - state.cam.y) / state.cam.k
      };
    }

    function worldToScreen(wx, wy) {
      return {
        x: wx * state.cam.k + state.cam.x,
        y: wy * state.cam.k + state.cam.y
      };
    }

    function hexToRgba(hex, a) {
      const r = parseInt(hex.slice(1, 3), 16);
      const g = parseInt(hex.slice(3, 5), 16);
      const b = parseInt(hex.slice(5, 7), 16);
      return `rgba(${r},${g},${b},${a})`;
    }

    function curveControl(x1, y1, x2, y2, bend = 0.14) {
      const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
      return { cx: mx - (y2 - y1) * bend, cy: my + (x2 - x1) * bend };
    }

    function roundRect(ctx, x, y, w, h, r) {
      ctx.beginPath();
      ctx.moveTo(x + r, y);
      ctx.arcTo(x + w, y, x + w, y + h, r);
      ctx.arcTo(x + w, y + h, x, y + h, r);
      ctx.arcTo(x, y + h, x, y, r);
      ctx.arcTo(x, y, x + w, y, r);
      ctx.closePath();
    }

    // Determine highlighted set based on selection / hover / active category
    function getHighlightState() {
      const primary = state.selectedNode || state.hoveredNode;
      const litMotifs = new Set();
      const litDomains = new Set();
      const litEdges = new Set();
      let hasFocus = false;

      if (primary) {
        hasFocus = true;
        if (primary.kind === "motif") {
          const eid = primary.id;
          litMotifs.add(eid);
          litDomains.add(entryMap[eid].domain_id);
          adj[eid].forEach(nid => {
            litMotifs.add(nid);
            litDomains.add(entryMap[nid].domain_id);
            litEdges.add([eid, nid].sort().join("|"));
          });
        } else if (primary.kind === "domain") {
          const did = primary.id;
          litDomains.add(did);
          domainMap[did].entry_ids.forEach(eid => {
            litMotifs.add(eid);
            adj[eid].forEach(nid => {
              litMotifs.add(nid);
              litDomains.add(entryMap[nid].domain_id);
              litEdges.add([eid, nid].sort().join("|"));
            });
          });
        }
      } else if (state.activeCategory) {
        hasFocus = true;
        DATA.domains.forEach(d => {
          if (d.category_id === state.activeCategory) {
            litDomains.add(d.id);
            d.entry_ids.forEach(eid => litMotifs.add(eid));
          }
        });
        DATA.edges.forEach(ed => {
          if (litMotifs.has(ed.source) || litMotifs.has(ed.target)) {
            litEdges.add([ed.source, ed.target].sort().join("|"));
          }
        });
      }
      return { primary, hasFocus, litMotifs, litDomains, litEdges };
    }

    // Collision-free screen-space floating label layout for focused / hovered motifs
    function layoutScreenLabels(targets, domainBoxes, maxX) {
      const boxes = targets.map(t => {
        const sp = worldToScreen(t.node.x, t.node.y);
        const text = (!t.isMain && t.label.length > 13) ? t.label.slice(0, 12) + "…" : t.label;
        ctx.font = `${t.isMain ? 700 : 500} ${t.isMain ? 12.5 : 11}px "Noto Sans CJK SC", sans-serif`;
        const tw = ctx.measureText(text).width;
        const w = tw + 26;
        const h = t.isMain ? 25 : 22;
        const parent = nodeByKey["d:" + t.node.domain_id];
        const psp = worldToScreen(parent.x, parent.y);
        const oy = (sp.y <= psp.y) ? -22 : 22;
        return {
          ...t, text, w, h, ax: sp.x, ay: sp.y,
          x: Math.max(14, Math.min(maxX - w, sp.x - w / 2)),
          y: Math.max(70, Math.min(vh - 76 - h, sp.y + oy - h / 2))
        };
      });
      const pad = 7;
      for (let it = 0; it < 60; it++) {
        let moved = false;
        for (let i = 0; i < boxes.length; i++) {
          const a = boxes[i];
          for (let j = i + 1; j < boxes.length; j++) {
            const b = boxes[j];
            const ox = Math.min(a.x + a.w + pad, b.x + b.w + pad) - Math.max(a.x, b.x);
            const oy = Math.min(a.y + a.h + pad, b.y + b.h + pad) - Math.max(a.y, b.y);
            if (ox > 0 && oy > 0) {
              moved = true;
              if (oy <= ox) {
                const s = oy / 2 + 1.2;
                if (a.y <= b.y) { a.y -= s; b.y += s; } else { a.y += s; b.y -= s; }
              } else {
                const s = ox / 2 + 1.2;
                if (a.x <= b.x) { a.x -= s; b.x += s; } else { a.x += s; b.x -= s; }
              }
            }
          }
          for (const d of domainBoxes) {
            const ox = Math.min(a.x + a.w + 4, d.x2) - Math.max(a.x - 4, d.x1);
            const oy = Math.min(a.y + a.h + 4, d.y2) - Math.max(a.y - 4, d.y1);
            if (ox > 0 && oy > 0) {
              moved = true;
              if (a.y + a.h / 2 <= (d.y1 + d.y2) / 2) a.y -= (oy + 1.5);
              else a.y += (oy + 1.5);
            }
          }
          a.x = Math.max(14, Math.min(maxX - a.w, a.x));
          a.y = Math.max(70, Math.min(vh - 76 - a.h, a.y));
        }
        if (!moved) break;
      }
      return boxes;
    }

    // Main Render Loop (split drawFrame so frame 0 paints synchronously with zero flash)
    let dashOffset = 0;
    function drawFrame() {
      // Ease camera smoothly
      state.cam.x += (state.cam.tx - state.cam.x) * 0.16;
      state.cam.y += (state.cam.ty - state.cam.y) * 0.16;
      state.cam.k += (state.cam.tk - state.cam.k) * 0.16;

      if (state.alpha > 0.004 || state.draggingNode) {
        stepPhysics(1, 0.80);
        if (!state.draggingNode) state.alpha *= 0.96;
      }
      dashOffset = (dashOffset + 0.18) % 14;

      const pal = PALETTES[theme];
      const { primary, hasFocus, litMotifs, litDomains, litEdges } = getHighlightState();
      const dimMode = Boolean(state.selectedNode || state.activeCategory);
      const isDark = theme === "dark";

      ctx.save();
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, vw, vh);

      // World transform for edges & nodes
      ctx.save();
      ctx.translate(state.cam.x, state.cam.y);
      ctx.scale(state.cam.k, state.cam.k);

      // 1. Background cross-domain bridge curves
      if (state.showBridges) {
        ctx.lineWidth = 0.9 / Math.sqrt(state.cam.k);
        const bgAlpha = dimMode ? Math.max(0.03, state.edgeAlpha * 0.32) : state.edgeAlpha;
        ctx.strokeStyle = hexToRgba(pal.edgeBase, bgAlpha);
        ctx.beginPath();
        for (const ed of DATA.edges) {
          const k = ed.source + "|" + ed.target;
          if (litEdges.has(k)) continue;
          const a = nodeByKey["m:" + ed.source];
          const b = nodeByKey["m:" + ed.target];
          const cp = curveControl(a.x, a.y, b.x, b.y, 0.13);
          ctx.moveTo(a.x, a.y);
          ctx.quadraticCurveTo(cp.cx, cp.cy, b.x, b.y);
        }
        ctx.stroke();
      }

      // 2. Domain -> Motif structural tethers
      for (const e of DATA.entries) {
        const dNode = nodeByKey["d:" + e.domain_id];
        const mNode = nodeByKey["m:" + e.id];
        const col = pal.cats[e.category_id];
        const isLit = !dimMode || litMotifs.has(e.id);
        const isPrimary = primary && primary.kind === "motif" && primary.id === e.id;
        ctx.beginPath();
        ctx.moveTo(dNode.x, dNode.y);
        ctx.lineTo(mNode.x, mNode.y);
        ctx.lineWidth = (isPrimary ? 1.8 : 1.0) / Math.sqrt(state.cam.k);
        ctx.strokeStyle = hexToRgba(col, isPrimary ? 0.72 : (isLit ? 0.28 : 0.08));
        ctx.stroke();
      }

      // 3. Highlighted cross-domain bridge trajectories
      if (litEdges.size > 0) {
        for (const ed of DATA.edges) {
          const k = ed.source + "|" + ed.target;
          if (!litEdges.has(k)) continue;
          const a = nodeByKey["m:" + ed.source];
          const b = nodeByKey["m:" + ed.target];
          const other = (primary && primary.kind === "motif" && ed.source === primary.id) ? b : a;
          const col = pal.cats[other.category_id];
          const cp = curveControl(a.x, a.y, b.x, b.y, 0.15);

          // Soft halo
          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.quadraticCurveTo(cp.cx, cp.cy, b.x, b.y);
          ctx.lineWidth = 4.2 / Math.sqrt(state.cam.k);
          ctx.strokeStyle = hexToRgba(col, isDark ? 0.22 : 0.16);
          ctx.stroke();

          // Luminous dashed core
          ctx.save();
          ctx.setLineDash([4.5 / Math.sqrt(state.cam.k), 3.5 / Math.sqrt(state.cam.k)]);
          ctx.lineDashOffset = -dashOffset / Math.sqrt(state.cam.k);
          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.quadraticCurveTo(cp.cx, cp.cy, b.x, b.y);
          ctx.lineWidth = 1.65 / Math.sqrt(state.cam.k);
          ctx.strokeStyle = hexToRgba(col, 0.92);
          ctx.stroke();
          ctx.restore();
        }
      }

      // 4. Motif star nodes (with 2px surface rings + optional gold unlocked halo)
      for (const e of DATA.entries) {
        const nd = nodeByKey["m:" + e.id];
        const col = pal.cats[e.category_id];
        const isPrimary = primary && primary.kind === "motif" && primary.id === e.id;
        const isNeighbor = hasFocus && litMotifs.has(e.id) && !isPrimary;
        const isDim = dimMode && !litMotifs.has(e.id);
        const stVal = state.progress[e.id]?.status;
        const isUnlocked = stVal === "experienced" || stVal === "internalized" || stVal === "unlocked";

        if (isPrimary) {
          ctx.beginPath(); ctx.arc(nd.x, nd.y, 15.5, 0, Math.PI * 2);
          ctx.fillStyle = hexToRgba(col, isDark ? 0.22 : 0.16); ctx.fill();
          ctx.beginPath(); ctx.arc(nd.x, nd.y, 10.2, 0, Math.PI * 2);
          ctx.strokeStyle = hexToRgba(col, 0.80); ctx.lineWidth = 1.4; ctx.stroke();
        } else if (isNeighbor && primary) {
          ctx.beginPath(); ctx.arc(nd.x, nd.y, 10.5, 0, Math.PI * 2);
          ctx.fillStyle = hexToRgba(col, isDark ? 0.18 : 0.14); ctx.fill();
        }

        if (isUnlocked && !isDim) {
          ctx.beginPath(); ctx.arc(nd.x, nd.y, isPrimary ? 12.5 : 8.2, 0, Math.PI * 2);
          ctx.strokeStyle = pal.gold; ctx.lineWidth = 1.7; ctx.stroke();
        }

        const r = isPrimary ? 6.6 : (isNeighbor && primary ? 5.4 : (isDim ? 3.4 : 4.2));
        ctx.beginPath(); ctx.arc(nd.x, nd.y, r, 0, Math.PI * 2);
        ctx.fillStyle = hexToRgba(col, isDim ? 0.22 : 0.92);
        ctx.fill();
        ctx.lineWidth = 1.8;
        ctx.strokeStyle = hexToRgba(pal.surface, isDim ? 0.35 : 1.0);
        ctx.stroke();
      }

      // 5. Domain hub nodes
      for (const d of DATA.domains) {
        const nd = nodeByKey["d:" + d.id];
        const col = pal.cats[d.category_id];
        const isPrimary = primary && primary.kind === "domain" && primary.id === d.id;
        const isDim = dimMode && !litDomains.has(d.id);

        ctx.beginPath(); ctx.arc(nd.x, nd.y, isPrimary ? 14 : 11, 0, Math.PI * 2);
        ctx.fillStyle = hexToRgba(col, isDim ? 0.04 : 0.14);
        ctx.fill();
        ctx.lineWidth = 1.2;
        ctx.strokeStyle = hexToRgba(col, isDim ? 0.14 : 0.55);
        ctx.stroke();

        ctx.beginPath(); ctx.arc(nd.x, nd.y, 5.5, 0, Math.PI * 2);
        ctx.fillStyle = hexToRgba(col, isDim ? 0.24 : 0.96);
        ctx.fill();
        ctx.lineWidth = 2;
        ctx.strokeStyle = pal.surface;
        ctx.stroke();
      }

      ctx.restore(); // end world transform

      // 6. Crisp Screen-Space Domain Labels
      const domainBoxes = [];
      if (state.showDomainLabels) {
        ctx.font = '600 11.5px "Noto Sans CJK SC", "PingFang SC", sans-serif';
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        for (const d of DATA.domains) {
          const nd = nodeByKey["d:" + d.id];
          const sp = worldToScreen(nd.x, nd.y);
          const isDim = dimMode && !litDomains.has(d.id);
          const tw = ctx.measureText(d.name).width;
          const pw = tw + 12, ph = 19;
          const bx = sp.x - pw / 2, by = sp.y + 13 * Math.min(1.2, Math.max(0.85, state.cam.k));
          domainBoxes.push({ x1: bx, y1: by, x2: bx + pw, y2: by + ph });
          roundRect(ctx, bx, by, pw, ph, 4);
          ctx.fillStyle = hexToRgba(pal.surface, isDim ? 0.45 : 0.82);
          ctx.fill();
          ctx.fillStyle = hexToRgba(pal.ink, isDim ? 0.26 : 0.94);
          ctx.fillText(d.name, sp.x, by + ph / 2 + 0.5);
        }
      }

      // 7. Optional Always-On Motif Labels (when zoomed in or toggle enabled)
      if (state.showMotifLabels || state.cam.k >= 1.55) {
        ctx.font = '500 10.5px "Noto Sans CJK SC", "PingFang SC", sans-serif';
        ctx.textAlign = "center";
        ctx.textBaseline = "middle";
        for (const e of DATA.entries) {
          if (primary && (primary.id === e.id || litMotifs.has(e.id))) continue;
          const nd = nodeByKey["m:" + e.id];
          const sp = worldToScreen(nd.x, nd.y);
          const isDim = dimMode && !litMotifs.has(e.id);
          if (isDim) continue;
          const st = e.title.length > 10 ? e.title.slice(0, 9) + "…" : e.title;
          ctx.fillStyle = hexToRgba(pal.inkMuted, 0.86);
          ctx.fillText(st, sp.x, sp.y - 11);
        }
      }

      // 8. Collision-Free Floating Labels for Active Motif & Cross-Domain Neighbors
      if (primary && primary.kind === "motif") {
        const targets = [{ node: nodeByKey["m:" + primary.id], label: entryMap[primary.id].title, isMain: true }];
        adj[primary.id].forEach(nid => {
          targets.push({ node: nodeByKey["m:" + nid], label: entryMap[nid].title, isMain: false });
        });
        const maxX = (document.body.classList.contains("drawer-open") && vw > 900) ? vw - 446 : vw - 18;
        const boxes = layoutScreenLabels(targets, domainBoxes, maxX);
        ctx.textAlign = "left";
        ctx.textBaseline = "middle";
        for (const box of boxes) {
          const col = pal.cats[box.node.category_id];
          const cxB = box.x + box.w / 2, cyB = box.y + box.h / 2;
          if (Math.hypot(cxB - box.ax, cyB - box.ay) > 30) {
            ctx.beginPath(); ctx.moveTo(box.ax, box.ay); ctx.lineTo(cxB, cyB);
            ctx.strokeStyle = hexToRgba(col, 0.45); ctx.lineWidth = 0.9; ctx.stroke();
          }
          roundRect(ctx, box.x, box.y, box.w, box.h, 6);
          ctx.fillStyle = pal.labelBg;
          ctx.fill();
          ctx.lineWidth = box.isMain ? 1.45 : 1.0;
          ctx.strokeStyle = box.isMain ? col : pal.labelBorder;
          ctx.stroke();

          ctx.beginPath(); ctx.arc(box.x + 10, box.y + box.h / 2, 3.3, 0, Math.PI * 2);
          ctx.fillStyle = col; ctx.fill();

          ctx.font = `${box.isMain ? 700 : 500} ${box.isMain ? 12.5 : 11}px "Noto Sans CJK SC", "PingFang SC", sans-serif`;
          ctx.fillStyle = pal.ink;
          ctx.fillText(box.text, box.x + 19, box.y + box.h / 2 + 0.5);
        }
      }

      ctx.restore();
    }

    function render() {
      drawFrame();
      requestAnimationFrame(render);
    }

    // Hit testing (generous hit targets per dataviz spec!)
    function hitTest(sx, sy) {
      const w = screenToWorld(sx, sy);
      const hitR = 13 / Math.max(0.7, state.cam.k);
      let best = null, bestDist = Infinity;
      for (const nd of nodes) {
        const d = Math.hypot(nd.x - w.x, nd.y - w.y);
        const lim = nd.kind === "domain" ? hitR * 1.25 : hitR;
        if (d < lim && d < bestDist) { best = nd; bestDist = d; }
      }
      return best;
    }

    // Floating Hover Preview Card
    const hoverCard = document.getElementById("hover-card");
    function updateHoverCard(nd) {
      if (!nd || state.draggingNode || (state.selectedNode && state.selectedNode.id === nd.id && state.selectedNode.kind === nd.kind)) {
        hoverCard.classList.remove("visible");
        return;
      }
      const pal = PALETTES[theme];
      const col = pal.cats[nd.category_id];
      hoverCard.style.borderTopColor = col;
      if (nd.kind === "motif") {
        const e = entryMap[nd.id];
        const st = state.progress[e.id]?.status;
        const badge = st === "unlocked" ? " · ★ 已点亮" : (st ? ` · ${st}` : "");
        const why = e.why_beautiful.length > 78 ? e.why_beautiful.slice(0, 78) + "…" : e.why_beautiful;
        hoverCard.innerHTML = `
          <div class="hc-meta"><span class="dot" style="background:${col}"></span><span>${esc(e.domain_name)} · ${esc(e.motif)}${badge}</span></div>
          <div class="hc-title">${esc(e.title)}</div>
          <div class="hc-why">${esc(why)}</div>
          <div class="hc-foot"><span>已高亮 ${adj[e.id].size} 条跨界连线</span><span>点击展开精读 →</span></div>
        `;
      } else {
        const d = domainMap[nd.id];
        hoverCard.innerHTML = `
          <div class="hc-meta"><span class="dot" style="background:${col}"></span><span>${esc(d.category_name)} · 领域枢纽</span></div>
          <div class="hc-title">${esc(d.name)}</div>
          <div class="hc-why">${esc(d.tagline)}</div>
          <div class="hc-foot"><span>包含 ${d.entry_ids.length} 个经典母题</span><span>点击查看本领域 →</span></div>
        `;
      }
      const sp = worldToScreen(nd.x, nd.y);
      const rightBound = (document.body.classList.contains("drawer-open") && vw > 900) ? vw - 450 : vw - 22;
      let cx = sp.x + 28;
      let cy = sp.y + 22;
      if (cx + 312 > rightBound) cx = sp.x - 336;
      if (cx < 18) cx = 18;
      if (cy + 215 > vh - 68) cy = sp.y - 210;
      if (cy < 74) cy = 74;
      hoverCard.style.left = cx + "px";
      hoverCard.style.top = cy + "px";
      hoverCard.classList.add("visible");
    }

    function esc(s) {
      return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }

    // Editorial Reading Drawer
    const drawerEyebrow = document.getElementById("drawer-eyebrow");
    const drawerScroll = document.getElementById("drawer-scroll");

    function openMotifDrawer(eid, flyTo = true) {
      const e = entryMap[eid];
      if (!e) return;
      state.selectedNode = { kind: "motif", id: eid };
      hoverCard.classList.remove("visible");
      document.body.classList.add("drawer-open");

      const pal = PALETTES[theme];
      const col = pal.cats[e.category_id];
      const stageBadge = e.curation_stage === "curated"
        ? '<span class="stage-tag curated">已亲验策展</span>'
        : '<span class="stage-tag">起点坐标 · seed</span>';
      drawerEyebrow.innerHTML = `<span class="dot" style="background:${col}"></span><span>${esc(e.category_name)} · ${esc(e.domain_name)}</span>${stageBadge}`;

      const prog = state.progress[eid];
      const stLabels = { glimpsed: "已初见", experienced: "已亲验对照", internalized: "已内化评判", unlocked: "已修习" };
      const statusHtml = (prog && prog.status && prog.status !== "unseen") ? `
        <div class="status-banner">
          <span><strong>${esc(stLabels[prog.status] || prog.status)}</strong>${prog.updated_at ? " · " + esc(prog.updated_at.slice(0,10)) : ""}</span>
          ${prog.note ? `<span style="color:var(--text-secondary)">「${esc(prog.note)}」</span>` : ""}
        </div>` : "";

      const epHtml = e.entry_points.map(ep => `
        <div class="ep-item">
          <span class="ep-tag">${esc(ep.type.toUpperCase())}</span>
          <div>
            <div class="ep-title">${esc(ep.title)}</div>
            <div class="ep-note">${esc(ep.note)}</div>
          </div>
        </div>
      `).join("");

      const neighbors = Array.from(adj[eid]);
      const bridgeHtml = neighbors.map(nid => {
        const ce = entryMap[nid];
        const ccol = pal.cats[ce.category_id];
        const reason = getBridgeReason(eid, nid);
        return `
          <div class="bridge-item" data-jump="${esc(nid)}" style="align-items:flex-start;">
            <span class="dot" style="background:${ccol};margin-top:5px;"></span>
            <div class="bridge-body">
              <div class="bridge-title">${esc(ce.title)}</div>
              <div class="bridge-meta">${esc(ce.domain_name)} · ${esc(ce.motif)}</div>
              ${reason ? `<div class="bridge-reason">${esc(reason)}</div>` : ""}
            </div>
            <span class="bridge-arrow" style="margin-top:2px;">→</span>
          </div>`;
      }).join("");

      drawerScroll.innerHTML = `
        <div class="d-title-row">
          <div>
            <div class="d-title">${esc(e.title)}</div>
            <div class="d-title-en">${esc(e.title_en)}</div>
          </div>
          <span class="motif-badge">${esc(e.motif)}</span>
        </div>
        ${statusHtml}
        <div class="why-box" style="border-left-color:${col}">${esc(e.why_beautiful)}</div>
        ${e.contrast ? `<div class="contrast-box"><div class="contrast-head">对照练习 · 辨别高下</div>${esc(e.contrast)}</div>` : ""}
        <div>
          <div class="sec-label">代表人物与核心概念</div>
          <div class="figures">${esc(e.figures.join(" · "))}</div>
          <div class="chips">${e.concepts.map(c => `<span class="chip">${esc(c)}</span>`).join("")}</div>
        </div>
        <div>
          <div class="sec-label">亲身体验入口</div>
          <div class="ep-list">${epHtml}</div>
        </div>
        <div class="prompt-box"><strong>思考引子：</strong>${esc(e.discussion_prompt)}</div>
        <div>
          <div class="sec-label">跨界连线与呼应理由（点击飞跃 · 共 ${neighbors.length} 条）</div>
          <div class="bridges">${bridgeHtml}</div>
        </div>
      `;
      drawerScroll.scrollTop = 0;

      drawerScroll.querySelectorAll("[data-jump]").forEach(el => {
        el.addEventListener("click", () => {
          const targetId = el.getAttribute("data-jump");
          if (state.view === "table") switchView("graph");
          openMotifDrawer(targetId, true);
        });
      });

      if (flyTo && state.view === "graph") {
        focusCameraOn(nodeByKey["m:" + eid]);
      }
    }

    function openDomainDrawer(did) {
      const d = domainMap[did];
      if (!d) return;
      state.selectedNode = { kind: "domain", id: did };
      hoverCard.classList.remove("visible");
      document.body.classList.add("drawer-open");

      const pal = PALETTES[theme];
      const col = pal.cats[d.category_id];
      drawerEyebrow.innerHTML = `<span class="dot" style="background:${col}"></span><span>${esc(d.category_name)} · 第 ${String(d.order).padStart(2, "0")} 领域</span>`;

      const listHtml = d.entry_ids.map(eid => {
        const e = entryMap[eid];
        const unlocked = state.progress[eid]?.status === "unlocked" ? " ★" : "";
        return `
          <div class="bridge-item" data-jump="${esc(eid)}">
            <span class="dot" style="background:${col}"></span>
            <div class="bridge-body">
              <div class="bridge-title">${esc(e.title)}${unlocked}</div>
              <div class="bridge-meta">${esc(e.motif)} · ${adj[eid].size} 条跨界连线</div>
            </div>
            <span class="bridge-arrow">→</span>
          </div>`;
      }).join("");

      drawerScroll.innerHTML = `
        <div>
          <div class="d-title">${esc(d.name)}</div>
          <div class="d-title-en">${esc(d.name_en)}</div>
        </div>
        <div class="why-box" style="border-left-color:${col}">${esc(d.tagline)}</div>
        <div>
          <div class="sec-label">本领域精选母题（${d.entry_ids.length} 项）</div>
          <div class="bridges">${listHtml}</div>
        </div>
      `;
      drawerScroll.scrollTop = 0;
      drawerScroll.querySelectorAll("[data-jump]").forEach(el => {
        el.addEventListener("click", () => openMotifDrawer(el.getAttribute("data-jump"), true));
      });
      if (state.view === "graph") focusCameraOn(nodeByKey["d:" + did], 1.0);
    }

    function closeDrawer() {
      state.selectedNode = null;
      document.body.classList.remove("drawer-open");
      if (state.view === "graph") fitCamera(false);
    }

    // Pointer Events on Canvas
    canvas.addEventListener("mousedown", ev => {
      const rect = canvas.getBoundingClientRect();
      const sx = ev.clientX - rect.left, sy = ev.clientY - rect.top;
      state.mouseDownPos = { x: sx, y: sy };
      const hit = hitTest(sx, sy);
      if (hit) {
        state.draggingNode = hit;
        canvas.classList.add("dragging");
        state.alpha = 0.4;
      } else {
        state.panning = true;
        state.panStart = { x: sx - state.cam.x, y: sy - state.cam.y };
        canvas.classList.add("dragging");
      }
    });

    window.addEventListener("mousemove", ev => {
      const rect = canvas.getBoundingClientRect();
      const sx = ev.clientX - rect.left, sy = ev.clientY - rect.top;
      state.mouse = { x: sx, y: sy };

      if (state.draggingNode) {
        const w = screenToWorld(sx, sy);
        state.draggingNode.x = w.x;
        state.draggingNode.y = w.y;
        state.draggingNode.ax = w.x;
        state.draggingNode.ay = w.y;
        hoverCard.classList.remove("visible");
        return;
      }
      if (state.panning && state.panStart) {
        state.cam.x = state.cam.tx = sx - state.panStart.x;
        state.cam.y = state.cam.ty = sy - state.panStart.y;
        hoverCard.classList.remove("visible");
        return;
      }
      if (state.view === "graph" && ev.target === canvas) {
        const hit = hitTest(sx, sy);
        state.hoveredNode = hit ? { kind: hit.kind, id: hit.id } : null;
        canvas.classList.toggle("pointer", Boolean(hit));
        updateHoverCard(hit);
      }
    });

    window.addEventListener("mouseup", ev => {
      const rect = canvas.getBoundingClientRect();
      const sx = ev.clientX - rect.left, sy = ev.clientY - rect.top;
      const moved = state.mouseDownPos ? Math.hypot(sx - state.mouseDownPos.x, sy - state.mouseDownPos.y) : 999;

      if (state.draggingNode && moved < 5) {
        const nd = state.draggingNode;
        if (nd.kind === "motif") openMotifDrawer(nd.id, true);
        else openDomainDrawer(nd.id);
      } else if (state.panning && moved < 5 && ev.target === canvas) {
        if (state.selectedNode) closeDrawer();
      }
      state.draggingNode = null;
      state.panning = false;
      state.panStart = null;
      canvas.classList.remove("dragging");
    });

    canvas.addEventListener("wheel", ev => {
      ev.preventDefault();
      const rect = canvas.getBoundingClientRect();
      const sx = ev.clientX - rect.left, sy = ev.clientY - rect.top;
      const factor = ev.deltaY < 0 ? 1.12 : 0.89;
      const nextK = Math.min(2.8, Math.max(0.42, state.cam.tk * factor));
      const wx = (sx - state.cam.tx) / state.cam.tk;
      const wy = (sy - state.cam.ty) / state.cam.tk;
      state.cam.tk = nextK;
      state.cam.tx = sx - wx * nextK;
      state.cam.ty = sy - wy * nextK;
    }, { passive: false });

    canvas.addEventListener("dblclick", () => fitCamera(false));

    // Legend & Table Filters
    function buildLegend() {
      const pal = PALETTES[theme];
      const bar = document.getElementById("legend-bar");
      bar.innerHTML = DATA.categories.map(c => `
        <div class="pill ${state.activeCategory === c.id ? "active" : (state.activeCategory ? "dim" : "")}" data-cat="${esc(c.id)}">
          <span class="dot" style="background:${pal.cats[c.id]}"></span>
          <span>${esc(c.name)}</span>
        </div>
      `).join("");
      bar.querySelectorAll(".pill").forEach(el => {
        el.addEventListener("click", () => {
          const cid = el.getAttribute("data-cat");
          state.activeCategory = (state.activeCategory === cid) ? null : cid;
          buildLegend();
          renderTable();
        });
      });
    }

    function renderTable() {
      const pal = PALETTES[theme];
      const tf = document.getElementById("table-filters");
      tf.innerHTML = `<div class="pill ${!state.activeCategory ? "active" : ""}" data-cat="">全部 (${DATA.entries.length})</div>` +
        DATA.categories.map(c => `
          <div class="pill ${state.activeCategory === c.id ? "active" : ""}" data-cat="${esc(c.id)}">
            <span class="dot" style="background:${pal.cats[c.id]}"></span><span>${esc(c.name)}</span>
          </div>
        `).join("");
      tf.querySelectorAll(".pill").forEach(el => {
        el.addEventListener("click", () => {
          const cid = el.getAttribute("data-cat") || null;
          state.activeCategory = cid;
          buildLegend();
          renderTable();
        });
      });

      const q = document.getElementById("search-input").value.trim().toLowerCase();
      const rows = DATA.entries.filter(e => {
        if (state.activeCategory && e.category_id !== state.activeCategory) return false;
        if (!q) return true;
        const hay = [e.id, e.title, e.title_en, e.domain_name, e.motif, e.why_beautiful, ...e.figures, ...e.concepts, ...e.keywords].join(" ").toLowerCase();
        return hay.includes(q);
      });

      const tbody = document.getElementById("table-body");
      tbody.innerHTML = rows.map(e => {
        const col = pal.cats[e.category_id];
        const unlocked = state.progress[e.id]?.status === "unlocked" ? " ★" : "";
        return `
          <tr data-eid="${esc(e.id)}">
            <td><span class="dot" style="background:${col};margin-right:6px"></span>${esc(e.domain_name)}<div class="td-sub">${esc(e.category_name)}</div></td>
            <td><strong>${esc(e.title)}${unlocked}</strong><div class="td-sub">${esc(e.motif)} · ${esc(e.title_en)}</div></td>
            <td class="td-why">${esc(e.why_beautiful)}</td>
            <td style="font-size:12px;color:var(--text-secondary)">${esc(e.figures.slice(0, 2).join("、"))}</td>
            <td style="font-size:12px;color:var(--text-muted)">${adj[e.id].size} 条</td>
          </tr>`;
      }).join("");
      tbody.querySelectorAll("tr").forEach(tr => {
        tr.addEventListener("click", () => openMotifDrawer(tr.getAttribute("data-eid"), false));
      });
    }

    // Search
    const searchInput = document.getElementById("search-input");
    const searchResults = document.getElementById("search-results");
    function updateSearch() {
      const q = searchInput.value.trim().toLowerCase();
      if (state.view === "table") renderTable();
      if (!q) { searchResults.classList.remove("open"); return; }
      const pal = PALETTES[theme];
      const hits = DATA.entries.filter(e => {
        const hay = [e.id, e.title, e.title_en, e.domain_name, e.motif, ...e.figures, ...e.concepts, ...e.keywords].join(" ").toLowerCase();
        return hay.includes(q);
      }).slice(0, 12);

      if (!hits.length) {
        searchResults.innerHTML = `<div class="sr-empty">未找到匹配条目</div>`;
      } else {
        searchResults.innerHTML = hits.map(e => `
          <div class="sr-item" data-eid="${esc(e.id)}">
            <span class="dot" style="background:${pal.cats[e.category_id]}"></span>
            <div>
              <div class="sr-title">${esc(e.title)}</div>
              <div class="sr-meta">${esc(e.domain_name)} · ${esc(e.motif)}</div>
            </div>
          </div>
        `).join("");
        searchResults.querySelectorAll(".sr-item").forEach(el => {
          el.addEventListener("click", () => {
            searchResults.classList.remove("open");
            openMotifDrawer(el.getAttribute("data-eid"), true);
          });
        });
      }
      searchResults.classList.add("open");
    }
    searchInput.addEventListener("input", updateSearch);
    searchInput.addEventListener("focus", updateSearch);
    document.addEventListener("click", ev => {
      if (!ev.target.closest(".search-wrap")) searchResults.classList.remove("open");
      if (!ev.target.closest("#gear-popover") && !ev.target.closest("#btn-gear")) {
        document.getElementById("gear-popover").classList.remove("open");
        document.getElementById("btn-gear").classList.remove("active");
      }
    });

    // View & Theme Switches
    function switchView(v) {
      state.view = v;
      document.body.classList.toggle("mode-table", v === "table");
      document.getElementById("btn-view-graph").classList.toggle("active", v === "graph");
      document.getElementById("btn-view-table").classList.toggle("active", v === "table");
      if (v === "table") renderTable();
      else fitCamera(false);
    }
    document.getElementById("btn-view-graph").addEventListener("click", () => switchView("graph"));
    document.getElementById("btn-view-table").addEventListener("click", () => switchView("table"));

    const btnTheme = document.getElementById("btn-theme");
    function applyTheme(next) {
      theme = next;
      document.documentElement.dataset.theme = theme;
      btnTheme.textContent = theme === "light" ? "☾ 暗色" : "☀ 浅色";
      try { localStorage.setItem("taste-atlas-theme", theme); } catch {}
      buildLegend();
      if (state.view === "table") renderTable();
      if (state.selectedNode) {
        if (state.selectedNode.kind === "motif") openMotifDrawer(state.selectedNode.id, false);
        else openDomainDrawer(state.selectedNode.id);
      }
    }
    btnTheme.addEventListener("click", () => applyTheme(theme === "light" ? "dark" : "light"));

    // Zoom & Gear Controls
    document.getElementById("btn-zoom-in").addEventListener("click", () => {
      const cx = vw / 2, cy = vh / 2;
      const nk = Math.min(2.8, state.cam.tk * 1.24);
      const wx = (cx - state.cam.tx) / state.cam.tk, wy = (cy - state.cam.ty) / state.cam.tk;
      state.cam.tk = nk; state.cam.tx = cx - wx * nk; state.cam.ty = cy - wy * nk;
    });
    document.getElementById("btn-zoom-out").addEventListener("click", () => {
      const cx = vw / 2, cy = vh / 2;
      const nk = Math.max(0.42, state.cam.tk * 0.80);
      const wx = (cx - state.cam.tx) / state.cam.tk, wy = (cy - state.cam.ty) / state.cam.tk;
      state.cam.tk = nk; state.cam.tx = cx - wx * nk; state.cam.ty = cy - wy * nk;
    });
    document.getElementById("btn-zoom-reset").addEventListener("click", () => {
      state.activeCategory = null;
      buildLegend();
      closeDrawer();
      fitCamera(false);
    });
    document.getElementById("btn-gear").addEventListener("click", () => {
      const pop = document.getElementById("gear-popover");
      const open = pop.classList.toggle("open");
      document.getElementById("btn-gear").classList.toggle("active", open);
    });
    document.getElementById("opt-bridges").addEventListener("change", e => { state.showBridges = e.target.checked; });
    document.getElementById("opt-domain-labels").addEventListener("change", e => { state.showDomainLabels = e.target.checked; });
    document.getElementById("opt-motif-labels").addEventListener("change", e => { state.showMotifLabels = e.target.checked; });
    document.getElementById("opt-edge-alpha").addEventListener("input", e => {
      state.edgeAlpha = Number(e.target.value) / 100;
      document.getElementById("val-edge-alpha").textContent = e.target.value + "%";
    });
    document.getElementById("opt-repel").addEventListener("input", e => {
      state.repelScale = Number(e.target.value) / 100;
      state.alpha = 0.6;
      const v = Number(e.target.value);
      document.getElementById("val-repel").textContent = v < 85 ? "紧凑" : (v > 125 ? "舒展" : "中");
    });
    document.getElementById("drawer-close").addEventListener("click", closeDrawer);

    // Optional Progress Import (File Picker or Drag & Drop)
    function loadProgressJson(text) {
      try {
        const parsed = JSON.parse(text);
        const map = parsed.entries || parsed;
        if (typeof map !== "object") return;
        state.progress = map;
        const unlocked = Object.values(map).filter(v => v && (v.status === "experienced" || v.status === "internalized" || v.status === "unlocked")).length;
        document.getElementById("progress-count").textContent = `${unlocked}/${DATA.entries.length}`;
        document.getElementById("progress-pill").classList.add("visible");
        if (state.view === "table") renderTable();
        if (state.selectedNode && state.selectedNode.kind === "motif") openMotifDrawer(state.selectedNode.id, false);
      } catch (err) {
        alert("无法解析 progress.json：" + err.message);
      }
    }
    const fileInput = document.getElementById("file-progress");
    document.getElementById("btn-import-progress").addEventListener("click", () => fileInput.click());
    fileInput.addEventListener("change", () => {
      const f = fileInput.files[0];
      if (!f) return;
      const r = new FileReader();
      r.onload = () => loadProgressJson(r.result);
      r.readAsText(f);
    });
    const dropOverlay = document.getElementById("drop-overlay");
    window.addEventListener("dragover", e => { e.preventDefault(); dropOverlay.classList.add("active"); });
    window.addEventListener("dragleave", e => { if (e.relatedTarget === null) dropOverlay.classList.remove("active"); });
    window.addEventListener("drop", e => {
      e.preventDefault();
      dropOverlay.classList.remove("active");
      const f = e.dataTransfer?.files?.[0];
      if (f && f.name.endsWith(".json")) {
        const r = new FileReader();
        r.onload = () => loadProgressJson(r.result);
        r.readAsText(f);
      }
    });

    // Keyboard shortcuts
    window.addEventListener("keydown", e => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault(); searchInput.focus(); searchInput.select();
      } else if (e.key === "/" && document.activeElement !== searchInput) {
        e.preventDefault(); searchInput.focus();
      } else if (e.key === "Escape") {
        searchResults.classList.remove("open");
        if (state.selectedNode) closeDrawer();
      }
    });

    // URL query support for deep-linking / automated inspection (?theme=dark&node=pol-02&view=table)
    const params = new URLSearchParams(location.search);
    if (params.get("theme") === "dark" || params.get("theme") === "light") {
      theme = params.get("theme");
    }

    // Boot
    if (params.has("static")) document.body.classList.add("no-anim");
    resize();
    window.addEventListener("resize", () => { resize(); fitCamera(false); });
    applyTheme(theme);
    fitCamera(true);
    if (params.get("view") === "table") switchView("table");
    if (params.get("node") && entryMap[params.get("node")]) {
      openMotifDrawer(params.get("node"), true);
      state.cam.x = state.cam.tx; state.cam.y = state.cam.ty; state.cam.k = state.cam.tk;
    }
    drawFrame();
    if (!params.has("static")) requestAnimationFrame(render);
  })();
  </script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build interactive Taste Atlas graph HTML")
    parser.add_argument("--output", default=str(REPO_ROOT / "index.html"), help="Output HTML path")
    args = parser.parse_args()

    bundle = load_atlas_bundle()
    # Escape </script> safely inside embedded JSON
    atlas_json = json.dumps(bundle, ensure_ascii=False).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__ATLAS_JSON__", atlas_json)

    out_path = Path(args.output)
    out_path.write_text(html, encoding="utf-8")
    size_kb = out_path.stat().st_size / 1024
    print(
        f"Built {out_path} ({size_kb:.1f} KB): "
        f"{len(bundle['categories'])} categories, {len(bundle['domains'])} domains, "
        f"{len(bundle['entries'])} entries, {len(bundle['edges'])} unique cross-links."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
