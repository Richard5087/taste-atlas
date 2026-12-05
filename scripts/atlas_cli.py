#!/usr/bin/env python3
"""
Taste Atlas CLI — Zero-dependency Python 3 helper for validating the atlas,
managing personal workspace state, picking weighted/serendipitous entries,
and rendering achievement progress.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import sys
import unicodedata
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
ATLAS_DIR = REPO_ROOT / "atlas"
TEMPLATES_DIR = REPO_ROOT / "templates"

VALID_STATUSES = ("unseen", "sent", "discussed", "unlocked")
REQUIRED_ENTRY_FIELDS = (
    "id",
    "title",
    "title_en",
    "motif",
    "why_beautiful",
    "figures",
    "concepts",
    "keywords",
    "entry_points",
    "discussion_prompt",
    "connections",
)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def get_workspace(override: str | None = None) -> Path:
    if override:
        return Path(override).expanduser().resolve()
    env_ws = os.environ.get("TASTE_ATLAS_WORKSPACE")
    if env_ws:
        return Path(env_ws).expanduser().resolve()
    return REPO_ROOT / "workspace"


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def load_atlas() -> dict[str, Any]:
    index = load_json(ATLAS_DIR / "index.json")
    categories = {c["id"]: c for c in index["categories"]}
    domains: dict[str, dict[str, Any]] = {}
    entries: dict[str, dict[str, Any]] = {}
    ordered_entries: list[dict[str, Any]] = []

    for d_meta in sorted(index["domains"], key=lambda x: x["order"]):
        d_path = ATLAS_DIR / d_meta["file"]
        d_data = load_json(d_path)
        domains[d_data["id"]] = d_data
        for entry in d_data["entries"]:
            enriched = dict(entry)
            enriched["domain_id"] = d_data["id"]
            enriched["domain_name"] = d_data["name"]
            enriched["domain_name_en"] = d_data["name_en"]
            enriched["category_id"] = d_data["category_id"]
            enriched["category_name"] = categories[d_data["category_id"]]["name"]
            entries[entry["id"]] = enriched
            ordered_entries.append(enriched)

    return {
        "index": index,
        "categories": categories,
        "domains": domains,
        "entries": entries,
        "ordered_entries": ordered_entries,
    }


def cmd_validate(_args: argparse.Namespace) -> int:
    errors: list[str] = []
    index_path = ATLAS_DIR / "index.json"
    if not index_path.exists():
        print("ERROR: atlas/index.json not found", file=sys.stderr)
        return 1

    index = load_json(index_path)
    cat_ids = {c["id"] for c in index.get("categories", [])}
    seen_domain_ids: set[str] = set()
    seen_entry_ids: set[str] = set()
    all_entries: list[tuple[str, dict[str, Any]]] = []

    for d_meta in index.get("domains", []):
        d_id = d_meta.get("id")
        if d_id in seen_domain_ids:
            errors.append(f"Duplicate domain id in index.json: {d_id}")
        seen_domain_ids.add(d_id)

        if d_meta.get("category_id") not in cat_ids:
            errors.append(f"Domain {d_id} references unknown category_id: {d_meta.get('category_id')}")

        d_file = ATLAS_DIR / d_meta["file"]
        if not d_file.exists():
            errors.append(f"Missing domain file: {d_file}")
            continue

        d_data = load_json(d_file)
        if d_data.get("id") != d_id:
            errors.append(f"{d_file.name}: id '{d_data.get('id')}' != index id '{d_id}'")
        if d_data.get("category_id") != d_meta.get("category_id"):
            errors.append(f"{d_file.name}: category_id mismatch with index.json")

        for entry in d_data.get("entries", []):
            eid = entry.get("id")
            if not eid:
                errors.append(f"{d_file.name}: entry missing 'id'")
                continue
            if eid in seen_entry_ids:
                errors.append(f"Duplicate entry id: {eid}")
            seen_entry_ids.add(eid)
            for field in REQUIRED_ENTRY_FIELDS:
                val = entry.get(field)
                if val is None or (isinstance(val, (str, list)) and len(val) == 0):
                    errors.append(f"Entry {eid} missing or empty required field '{field}'")
            for ep in entry.get("entry_points", []):
                if not all(k in ep and ep[k] for k in ("type", "title", "note")):
                    errors.append(f"Entry {eid} has incomplete entry_point: {ep}")
            all_entries.append((d_file.name, entry))

    # Validate cross-domain connections
    for fname, entry in all_entries:
        eid = entry["id"]
        for target in entry.get("connections", []):
            if target == eid:
                errors.append(f"{fname} ({eid}): self-referencing connection '{target}'")
            elif target not in seen_entry_ids:
                errors.append(f"{fname} ({eid}): broken connection '{target}'")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"OK: {len(cat_ids)} categories, {len(seen_domain_ids)} domains, "
        f"{len(seen_entry_ids)} entries validated with 0 broken links."
    )
    return 0


def ensure_workspace(ws: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    plan_path = ws / "plan.json"
    progress_path = ws / "progress.json"
    if not plan_path.exists() or not progress_path.exists():
        raise FileNotFoundError(
            f"Workspace not initialized at {ws}. Run: python3 scripts/atlas_cli.py init"
        )
    return load_json(plan_path), load_json(progress_path)


def cmd_init(args: argparse.Namespace) -> int:
    ws = get_workspace(args.workspace)
    ws.mkdir(parents=True, exist_ok=True)
    (ws / "notes").mkdir(parents=True, exist_ok=True)

    plan_dst = ws / "plan.json"
    prog_dst = ws / "progress.json"

    created: list[str] = []
    if not plan_dst.exists() or args.force:
        plan = load_json(TEMPLATES_DIR / "plan.json")
        save_json(plan_dst, plan)
        created.append("plan.json")
    if not prog_dst.exists() or args.force:
        prog = load_json(TEMPLATES_DIR / "progress.json")
        ts = now_iso()
        prog["created_at"] = ts
        prog["updated_at"] = ts
        save_json(prog_dst, prog)
        created.append("progress.json")

    if created:
        print(f"Initialized workspace at {ws} ({', '.join(created)})")
    else:
        print(f"Workspace already exists at {ws} (use --force to overwrite)")
    return 0


def cmd_plan(args: argparse.Namespace) -> int:
    ws = get_workspace(args.workspace)
    atlas = load_atlas()
    plan, _ = ensure_workspace(ws)
    changed = False

    if args.focus is not None:
        domains = [d.strip() for d in args.focus.split(",") if d.strip()]
        invalid = [d for d in domains if d not in atlas["domains"]]
        if invalid:
            print(f"ERROR: Unknown domain id(s): {', '.join(invalid)}", file=sys.stderr)
            print(f"Valid domains: {', '.join(atlas['domains'].keys())}", file=sys.stderr)
            return 1
        plan["focus_domains"] = domains
        changed = True

    if args.serendipity is not None:
        if not 0.0 <= args.serendipity <= 1.0:
            print("ERROR: --serendipity must be between 0.0 and 1.0", file=sys.stderr)
            return 1
        plan["serendipity_ratio"] = round(args.serendipity, 3)
        changed = True

    if args.bridge is not None:
        if not 0.0 <= args.bridge <= 1.0:
            print("ERROR: --bridge must be between 0.0 and 1.0", file=sys.stderr)
            return 1
        plan["bridge_ratio"] = round(args.bridge, 3)
        changed = True

    if plan.get("serendipity_ratio", 0.3) + plan.get("bridge_ratio", 0.2) > 1.0:
        print("ERROR: serendipity_ratio + bridge_ratio cannot exceed 1.0", file=sys.stderr)
        return 1

    if args.cadence is not None:
        plan["cadence"] = args.cadence
        changed = True
    if args.time is not None:
        plan["preferred_time"] = args.time
        changed = True
    if args.depth is not None:
        plan["depth"] = args.depth
        changed = True

    if changed:
        save_json(ws / "plan.json", plan)

    print(json.dumps(plan, ensure_ascii=False, indent=2))
    return 0


def cmd_pick(args: argparse.Namespace) -> int:
    ws = get_workspace(args.workspace)
    atlas = load_atlas()
    plan, progress = ensure_workspace(ws)
    rng = random.Random(args.seed) if args.seed is not None else random.Random()

    entry_states = progress.get("entries", {})
    unseen = [
        e for e in atlas["ordered_entries"]
        if entry_states.get(e["id"], {}).get("status", "unseen") == "unseen"
    ]

    if not unseen:
        print("Congratulations! All entries in the atlas have been sent or unlocked.", file=sys.stderr)
        return 2

    if args.domain:
        if args.domain not in atlas["domains"]:
            print(f"ERROR: Unknown domain '{args.domain}'", file=sys.stderr)
            return 1
        pool = [e for e in unseen if e["domain_id"] == args.domain]
        if not pool:
            print(f"No unseen entries remaining in domain '{args.domain}'.", file=sys.stderr)
            return 2
        chosen = rng.choice(pool)
        reason = f"domain:{args.domain}"
        bridge_from = None
    else:
        focus_set = set(plan.get("focus_domains", []))
        focus_pool = [e for e in unseen if e["domain_id"] in focus_set]
        non_focus_pool = [e for e in unseen if e["domain_id"] not in focus_set]

        # Build bridge candidates from recently unlocked or sent entries
        recent_ids = [
            h["entry_id"]
            for h in reversed(progress.get("history", []))
            if h.get("status") in ("unlocked", "discussed", "sent")
        ]
        bridge_candidates: list[tuple[dict[str, Any], str]] = []
        seen_bridge_targets: set[str] = set()
        for src_id in recent_ids[:10]:
            src_entry = atlas["entries"].get(src_id)
            if not src_entry:
                continue
            for conn_id in src_entry.get("connections", []):
                if conn_id in seen_bridge_targets:
                    continue
                if entry_states.get(conn_id, {}).get("status", "unseen") == "unseen":
                    bridge_candidates.append((atlas["entries"][conn_id], src_id))
                    seen_bridge_targets.add(conn_id)

        mode = args.mode
        if mode == "auto":
            r = rng.random()
            bridge_p = float(plan.get("bridge_ratio", 0.2))
            seren_p = float(plan.get("serendipity_ratio", 0.3))
            if r < bridge_p and bridge_candidates:
                mode = "bridge"
            elif r < bridge_p + seren_p and non_focus_pool:
                mode = "serendipity"
            elif focus_pool:
                mode = "focus"
            elif bridge_candidates:
                mode = "bridge"
            else:
                mode = "serendipity"

        bridge_from = None
        if mode == "bridge" and bridge_candidates:
            chosen, bridge_from = rng.choice(bridge_candidates)
            reason = f"bridge_from:{bridge_from}"
        elif mode == "focus" and focus_pool:
            chosen = rng.choice(focus_pool)
            reason = "focus"
        elif mode == "serendipity" and non_focus_pool:
            chosen = rng.choice(non_focus_pool)
            reason = "serendipity"
        else:
            chosen = rng.choice(unseen)
            reason = "fallback_random"

    result = {
        "pick_reason": reason,
        "bridge_from": atlas["entries"][bridge_from]["title"] if bridge_from else None,
        "bridge_from_id": bridge_from,
        "entry": chosen,
        "connected_entries": [
            {
                "id": cid,
                "title": atlas["entries"][cid]["title"],
                "domain_name": atlas["entries"][cid]["domain_name"],
                "motif": atlas["entries"][cid]["motif"],
                "status": entry_states.get(cid, {}).get("status", "unseen"),
            }
            for cid in chosen["connections"]
        ],
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        e = chosen
        print(f"[{e['id']}] {e['title']} ({e['title_en']})")
        print(f"领域: {e['domain_name']} ({e['category_name']}) ｜ 母题: {e['motif']} ｜ 抽题方式: {reason}")
        if bridge_from:
            print(f"跨界来源: {atlas['entries'][bridge_from]['title']} ({bridge_from})")
        print(f"\n为什么美:\n  {e['why_beautiful']}")
        print(f"\n代表人物: {', '.join(e['figures'])}")
        print(f"核心概念: {', '.join(e['concepts'])}")
        print("\n推荐入口:")
        for ep in e["entry_points"]:
            print(f"  - [{ep['type']}] {ep['title']} — {ep['note']}")
        print(f"\n讨论引子:\n  {e['discussion_prompt']}")
        print("\n跨界连线:")
        for ce in result["connected_entries"]:
            print(f"  - {ce['id']} {ce['title']} ({ce['domain_name']} · {ce['motif']}) [{ce['status']}]")
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    atlas = load_atlas()
    e = atlas["entries"].get(args.entry_id)
    if not e:
        print(f"ERROR: Unknown entry id '{args.entry_id}'", file=sys.stderr)
        return 1

    ws = get_workspace(args.workspace)
    status_info = {}
    if (ws / "progress.json").exists():
        prog = load_json(ws / "progress.json")
        status_info = prog.get("entries", {}).get(e["id"], {})

    payload = {
        "entry": e,
        "progress": status_info or {"status": "unseen"},
        "connected_entries": [
            {
                "id": cid,
                "title": atlas["entries"][cid]["title"],
                "domain_name": atlas["entries"][cid]["domain_name"],
                "motif": atlas["entries"][cid]["motif"],
            }
            for cid in e["connections"]
        ],
    }

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        st = payload["progress"].get("status", "unseen")
        print(f"[{e['id']}] {e['title']} ({e['title_en']})  [状态: {st}]")
        print(f"板块: {e['category_name']} ｜ 领域: {e['domain_name']} ｜ 母题: {e['motif']}")
        print(f"\n为什么美:\n  {e['why_beautiful']}")
        print(f"\n代表人物: {', '.join(e['figures'])}")
        print(f"核心概念: {', '.join(e['concepts'])}")
        print(f"关键词: {', '.join(e['keywords'])}")
        print("\n推荐入口:")
        for ep in e["entry_points"]:
            print(f"  - [{ep['type']}] {ep['title']} — {ep['note']}")
        print(f"\n讨论引子:\n  {e['discussion_prompt']}")
        print("\n跨界连线:")
        for ce in payload["connected_entries"]:
            print(f"  - {ce['id']} {ce['title']} ({ce['domain_name']} · {ce['motif']})")
        if payload["progress"].get("note"):
            print(f"\n个人笔记:\n  {payload['progress']['note']}")
    return 0


def write_note(ws: Path, atlas: dict[str, Any], entry: dict[str, Any], rec: dict[str, Any]) -> Path:
    tmpl = (TEMPLATES_DIR / "note-template.md").read_text(encoding="utf-8")
    conn_lines = []
    for cid in entry["connections"]:
        ce = atlas["entries"][cid]
        conn_lines.append(f"- `{cid}` {ce['title']}（{ce['domain_name']} · {ce['motif']}）")
    rendered = (
        tmpl.replace("{{title}}", entry["title"])
        .replace("{{title_en}}", entry["title_en"])
        .replace("{{id}}", entry["id"])
        .replace("{{domain_name}}", entry["domain_name"])
        .replace("{{motif}}", entry["motif"])
        .replace("{{status}}", rec.get("status", "unseen"))
        .replace("{{sent_at}}", rec.get("sent_at") or "-")
        .replace("{{unlocked_at}}", rec.get("unlocked_at") or "-")
        .replace("{{why_beautiful}}", entry["why_beautiful"])
        .replace("{{user_note}}", rec.get("note") or "（待补充）")
        .replace("{{connections}}", "\n".join(conn_lines))
    )
    note_path = ws / "notes" / f"{entry['id']}.md"
    note_path.parent.mkdir(parents=True, exist_ok=True)
    note_path.write_text(rendered, encoding="utf-8")
    return note_path


def cmd_status(args: argparse.Namespace) -> int:
    ws = get_workspace(args.workspace)
    atlas = load_atlas()
    _, progress = ensure_workspace(ws)

    entry = atlas["entries"].get(args.entry_id)
    if not entry:
        print(f"ERROR: Unknown entry id '{args.entry_id}'", file=sys.stderr)
        return 1

    ts = now_iso()
    entries_map = progress.setdefault("entries", {})
    rec = entries_map.get(entry["id"], {"status": "unseen"})
    old_status = rec.get("status", "unseen")
    new_status = args.set

    rec["status"] = new_status
    rec["updated_at"] = ts
    if new_status == "sent" and not rec.get("sent_at"):
        rec["sent_at"] = ts
    if new_status == "discussed" and not rec.get("discussed_at"):
        rec["discussed_at"] = ts
    if new_status == "unlocked":
        if not rec.get("sent_at"):
            rec["sent_at"] = ts
        if not rec.get("unlocked_at"):
            rec["unlocked_at"] = ts
    if new_status == "unseen":
        rec.pop("sent_at", None)
        rec.pop("discussed_at", None)
        rec.pop("unlocked_at", None)

    if args.note:
        rec["note"] = args.note

    entries_map[entry["id"]] = rec
    progress["updated_at"] = ts
    progress.setdefault("history", []).append(
        {
            "timestamp": ts,
            "entry_id": entry["id"],
            "from": old_status,
            "status": new_status,
            "note": args.note or "",
        }
    )
    save_json(ws / "progress.json", progress)

    note_path = None
    if new_status in ("discussed", "unlocked") or args.note:
        note_path = write_note(ws, atlas, entry, rec)

    print(f"Updated [{entry['id']}] {entry['title']}: {old_status} -> {new_status}")
    if note_path:
        print(f"Saved note: {note_path}")
    return 0


def compute_stats(atlas: dict[str, Any], progress: dict[str, Any]) -> dict[str, Any]:
    entry_states = progress.get("entries", {})
    total = len(atlas["ordered_entries"])
    counts = {s: 0 for s in VALID_STATUSES}
    domain_stats: list[dict[str, Any]] = []
    categories_touched: set[str] = set()
    domains_completed = 0

    for d_meta in sorted(atlas["index"]["domains"], key=lambda x: x["order"]):
        d_data = atlas["domains"][d_meta["id"]]
        d_total = len(d_data["entries"])
        d_unlocked = 0
        d_active = 0
        for e in d_data["entries"]:
            st = entry_states.get(e["id"], {}).get("status", "unseen")
            counts[st] = counts.get(st, 0) + 1
            if st == "unlocked":
                d_unlocked += 1
                categories_touched.add(d_data["category_id"])
            elif st in ("sent", "discussed"):
                d_active += 1
        if d_unlocked == d_total and d_total > 0:
            domains_completed += 1
        domain_stats.append(
            {
                "id": d_data["id"],
                "order": d_data["order"],
                "name": d_data["name"],
                "category_id": d_data["category_id"],
                "unlocked": d_unlocked,
                "active": d_active,
                "total": d_total,
            }
        )

    unlocked_count = counts["unlocked"]
    metrics = {
        "unlocked": unlocked_count,
        "categories_touched": len(categories_touched),
        "domains_completed": domains_completed,
    }

    earned_badges: list[dict[str, Any]] = []
    for ach in atlas["index"].get("achievements", []):
        rule = ach["rule"]
        # Safe minimal parser for "<metric> >= <int>"
        parts = rule.split(">=")
        if len(parts) == 2:
            key = parts[0].strip()
            threshold = int(parts[1].strip())
            if metrics.get(key, 0) >= threshold:
                earned_badges.append(ach)

    return {
        "total": total,
        "counts": counts,
        "completion_pct": round((unlocked_count / total) * 100, 1) if total else 0.0,
        "categories_touched": len(categories_touched),
        "domains_completed": domains_completed,
        "domains": domain_stats,
        "badges": earned_badges,
    }


def bar(done: int, total: int, width: int = 10) -> str:
    filled = round((done / total) * width) if total else 0
    return "█" * filled + "░" * (width - filled)


def pad_cjk(text: str, target_width: int) -> str:
    width = sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in text)
    return text + " " * max(0, target_width - width)


def cmd_stats(args: argparse.Namespace) -> int:
    ws = get_workspace(args.workspace)
    atlas = load_atlas()
    plan, progress = ensure_workspace(ws)
    st = compute_stats(atlas, progress)

    if args.json:
        print(json.dumps(st, ensure_ascii=False, indent=2))
        return 0

    c = st["counts"]
    focus_names = [atlas["domains"][d]["name"] for d in plan.get("focus_domains", []) if d in atlas["domains"]]
    print("# Taste Atlas 成就进度")
    print(
        f"\n总进度: `{bar(c['unlocked'], st['total'], 20)}` "
        f"**{c['unlocked']}/{st['total']}** ({st['completion_pct']}%)"
    )
    print(
        f"已点亮: {c['unlocked']} ｜ 讨论中: {c['discussed']} ｜ "
        f"已推送: {c['sent']} ｜ 未解锁: {c['unseen']}"
    )
    print(
        f"当前主攻: {', '.join(focus_names) or '未指定'} ｜ "
        f"跨界连线: {int(plan.get('bridge_ratio', 0.2) * 100)}% ｜ "
        f"随机惊喜: {int(plan.get('serendipity_ratio', 0.3) * 100)}%"
    )

    if st["badges"]:
        print("\n## 已解锁徽章")
        for b in st["badges"]:
            print(f"- ★ **{b['name']}** ({b['name_en']}) — {b['description']}")
    else:
        print("\n## 已解锁徽章\n- 尚未解锁（点亮第 1 个母题即可获得「初见微光」）")

    print("\n## 各领域进度")
    if args.markdown:
        print("\n| 编号 | 领域 | 进度 | 完成度 | 备注 |")
        print("| :--- | :--- | :--- | :--- | :--- |")
        for d in st["domains"]:
            notes = []
            if d["id"] in plan.get("focus_domains", []):
                notes.append("主攻")
            if d["active"]:
                notes.append(f"{d['active']} 项进行中")
            print(
                f"| {d['order']:02d} | {d['name']} | `{bar(d['unlocked'], d['total'], 5)}` "
                f"| {d['unlocked']}/{d['total']} | {' / '.join(notes) or '-'} |"
            )
    else:
        for d in st["domains"]:
            mark = " *" if d["id"] in plan.get("focus_domains", []) else ""
            extra = f" (+{d['active']}进行中)" if d["active"] else ""
            print(
                f"  {d['order']:02d}. {pad_cjk(d['name'], 20)} "
                f"{bar(d['unlocked'], d['total'], 5)} {d['unlocked']}/{d['total']}{extra}{mark}"
            )
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    atlas = load_atlas()
    q = args.query.lower().strip()
    hits = []
    for e in atlas["ordered_entries"]:
        haystack = " ".join(
            [
                e["id"],
                e["title"],
                e["title_en"],
                e["domain_name"],
                e["domain_name_en"],
                e["motif"],
                e["why_beautiful"],
                *e["figures"],
                *e["concepts"],
                *e["keywords"],
            ]
        ).lower()
        if q in haystack:
            hits.append(e)

    if not hits:
        print(f"No entries matching '{args.query}'.")
        return 0

    print(f"Found {len(hits)} entry(ies) for '{args.query}':")
    for e in hits:
        print(f"  - [{e['id']}] {e['title']} ({e['domain_name']} · {e['motif']})")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Taste Atlas zero-dependency CLI")
    p.add_argument("--workspace", help="Override workspace directory (or set TASTE_ATLAS_WORKSPACE)")
    sub = p.add_subparsers(dest="command", required=True)

    sp = sub.add_parser("validate", help="Validate all atlas JSON files and cross-links")
    sp.set_defaults(func=cmd_validate)

    sp = sub.add_parser("init", help="Initialize personal workspace from templates")
    sp.add_argument("--force", action="store_true", help="Overwrite existing plan/progress files")
    sp.set_defaults(func=cmd_init)

    sp = sub.add_parser("plan", help="View or update learning plan")
    sp.add_argument("--focus", help="Comma-separated focus domain IDs")
    sp.add_argument("--serendipity", type=float, help="Random cross-domain ratio (0.0-1.0)")
    sp.add_argument("--bridge", type=float, help="Cross-domain bridge walk ratio (0.0-1.0)")
    sp.add_argument("--cadence", help="Delivery cadence (e.g., daily, 3x-week)")
    sp.add_argument("--time", help="Preferred delivery time (e.g., 09:00)")
    sp.add_argument("--depth", choices=["3min", "5min", "15min"], help="Reading depth")
    sp.set_defaults(func=cmd_plan)

    sp = sub.add_parser("pick", help="Pick the next unseen entry based on learning plan")
    sp.add_argument("--mode", choices=["auto", "focus", "serendipity", "bridge"], default="auto")
    sp.add_argument("--domain", help="Force picking from a specific domain ID")
    sp.add_argument("--seed", type=int, help="Optional random seed for reproducibility")
    sp.add_argument("--json", action="store_true", help="Output raw JSON")
    sp.set_defaults(func=cmd_pick)

    sp = sub.add_parser("show", help="Show full details of an entry")
    sp.add_argument("entry_id", help="Entry ID (e.g., pol-02)")
    sp.add_argument("--json", action="store_true", help="Output raw JSON")
    sp.set_defaults(func=cmd_show)

    sp = sub.add_parser("status", help="Update entry status and optional reflection note")
    sp.add_argument("entry_id", help="Entry ID")
    sp.add_argument("--set", required=True, choices=VALID_STATUSES, help="New status")
    sp.add_argument("--note", help="Short personal reflection to store in progress & notes/")
    sp.set_defaults(func=cmd_status)

    sp = sub.add_parser("stats", help="Show achievement progress and badges")
    sp.add_argument("--json", action="store_true", help="Output raw JSON")
    sp.add_argument("--markdown", action="store_true", help="Markdown friendly output (default format)")
    sp.set_defaults(func=cmd_stats)

    sp = sub.add_parser("search", help="Search atlas entries by keyword, figure, or concept")
    sp.add_argument("query", help="Search string")
    sp.set_defaults(func=cmd_search)

    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
