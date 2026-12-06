#!/usr/bin/env python3
"""Failure gallery for an Iris VisionBench run: a handful of instructive pictures-mode items, one or two per job.

    python bench/analysis/gallery.py <run_dir> <out_dir> [--n 10] [--per-job 2]

Reads <run_dir>/items.jsonl plus item_scores.jsonl (falls back to graded.jsonl / results.jsonl) and writes
<out_dir>/gallery.md with one contact-sheet WebP (<= 120 KB) per item. No model calls; pure local transform.

Selection prefers, in this order of weight:
  (a) items most models get wrong with confidence >= 0.8 ("confidently wrong"),
  (b) items the frontier Gemini 4 models get right and the older models get wrong,
  (c) "plausible but wrong": the reason names the right elements but the geometry verdict says otherwise.
"""
from __future__ import annotations

import argparse
import io
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CONF_HI = 0.8
MAX_SHEET_BYTES = 120 * 1024
MAX_DIR_BYTES = 2 * 1024 * 1024
MODEL_ORDER = ["gemini-4-argon", "gemini-4-carbon", "gemini-4-neon", "gemini-4-hydrogen",
               "gemini-3.8-flash", "gemini-3.5-flash-lite"]
IMG_EXTS = (".webp", ".png", ".jpg", ".jpeg")

JOB_NAMES = {
    "J1_sort": "J1 Sort the clash", "J2_who_moves": "J2 Who moves", "J3_fix": "J3 Propose a fix",
    "J4_opening": "J4 Pick an opening", "J5_review": "J5 Review a fix", "J6_new_clash": "J6 New clash?",
    "J7_pick_valid": "J7 Pick the valid fixes", "J8_spatial": "J8 Spatial reasoning",
    "J9_relation": "J9 Element relation",
}

WHY = {
    "clash_identification": "A by-design contact flagged as a clash wastes coordination hours and erodes trust in the "
                            "clash report; a real clash waved through is found by the installer, with rework and delay.",
    "element_selection": "Asking the wrong trade to move (or moving locked structure) turns a cheap reroute into a "
                         "structural change request or a fix that is rejected at review.",
    "movement_estimation": "A move that is right in direction but wrong in distance still clashes or eats ceiling void; "
                           "the crew finds out with the hangers already set.",
    "opening_selection": "Routing through an opening the service does not fit means field coring or a cut in a "
                         "structural member - or a valid opening ignored and a longer, costlier detour.",
    "resolution_validity": "An approved fix that still clashes (or a good fix rejected) means rework on site: the "
                           "clash is only found again when the material is already hung.",
    "new_clash_detection": "A fix that quietly creates a new clash just moves the problem to another trade, "
                           "surfacing later as a fresh RFI and rework.",
    "spatial_reasoning": "Misreading which element sits higher puts services in the wrong install sequence and at "
                         "the wrong hanger heights - errors that compound across a whole floor.",
    "relationship_understanding": "Confusing 'touches/supports' with 'clashes' (or the reverse) either buries real "
                                  "clashes in noise or tells a crew to cut a support that is there by design.",
}


def read_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    out = []
    for line in p.open(encoding="utf-8"):
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def is_frontier(model: str) -> bool:
    return model.startswith("gemini-4")


def model_key(m: str) -> tuple:
    return (MODEL_ORDER.index(m) if m in MODEL_ORDER else len(MODEL_ORDER), m)


# ----------------------------------------------------------------------------------------------- rows

def _answer_text(reply) -> str:
    if not isinstance(reply, dict):
        return "(no parse)" if reply is None else str(reply)
    parts = []
    for k, v in reply.items():
        if k in ("confidence", "reason"):
            continue
        if isinstance(v, list):
            v = "[" + ", ".join(map(str, v)) + "]"
        parts.append(f"{k}={v}")
    return ", ".join(parts)


def _truth_text(item: dict) -> str:
    t = item.get("truth") or {}
    exp = t.get("expected")
    if isinstance(exp, dict) and exp:
        return _answer_text(exp)
    return str(t.get("answer", ""))


def load_rows(run: Path, items: dict) -> list[dict]:
    """Per (item, model) rows; item_scores.jsonl when present, else a minimal rebuild from graded/results."""
    rows = read_jsonl(run / "item_scores.jsonl")
    if rows:
        return rows
    src = read_jsonl(run / "graded.jsonl") or read_jsonl(run / "results.jsonl")
    out = []
    for r in src:
        it = items.get(r.get("item_id"))
        if not it:
            continue
        rep = r.get("reply")
        det = r.get("detail") or {}
        out.append({
            "item_id": it["id"], "model": r.get("model", "?"), "job": it["job"], "mode": it["mode"],
            "correct": 1.0 if r.get("correct") is True else 0.0, "parsed": rep is not None,
            "category": (it.get("categories") or [None])[0],
            "confidence": rep.get("confidence") if isinstance(rep, dict) else None,
            "model_reason": rep.get("reason", "") if isinstance(rep, dict) else "",
            "answer": _answer_text(rep), "truth_answer": _truth_text(it),
            "checker_reason": det.get("reason", "") if det.get("reason") not in (None, "ok") else "",
            "plausible": False,
        })
    return out


# ------------------------------------------------------------------------------------------ selection

def item_stats(rows: list[dict]) -> dict:
    n = len(rows)
    wrong = [r for r in rows if not r.get("correct")]
    conf_wrong = [r for r in wrong if (r.get("confidence") or 0) >= CONF_HI]
    plaus = [r for r in wrong if r.get("plausible")]
    fr = [r for r in rows if is_frontier(r["model"])]
    old = [r for r in rows if not is_frontier(r["model"])]
    acc = lambda rs: sum(1 for r in rs if r.get("correct")) / len(rs) if rs else None
    fa, oa = acc(fr), acc(old)
    gap = (fa - oa) if (fa is not None and oa is not None) else 0.0
    tags = []
    if n and len(conf_wrong) / n >= 0.5:
        tags.append("confidently wrong")
    if gap >= 0.5 and fa is not None and fa >= 0.75:
        tags.append("frontier right, older wrong")
    if plaus:
        tags.append("plausible but wrong")
    score = (3.0 * (len(conf_wrong) / n if n else 0) + 2.5 * max(0.0, gap) + 1.5 * (len(plaus) / n if n else 0)
             + 0.5 * (len(wrong) / n if n else 0) + 0.1 * min(n, 6))
    return {"n": n, "n_wrong": len(wrong), "n_conf_wrong": len(conf_wrong), "n_plaus": len(plaus),
            "frontier_acc": fa, "older_acc": oa, "gap": gap, "tags": tags, "score": score}


def select(by_item: dict, n_total: int, per_job: int) -> list[str]:
    cands = {iid: st for iid, st in by_item.items() if st["stats"]["n_wrong"] > 0}
    picked: list[str] = []
    per = defaultdict(int)

    def take(iid):
        if iid in picked or per[by_item[iid]["job"]] >= per_job or len(picked) >= n_total:
            return False
        picked.append(iid)
        per[by_item[iid]["job"]] += 1
        return True

    rank = sorted(cands, key=lambda i: (-cands[i]["stats"]["score"], i))
    # 1) make sure each selection reason is represented by its strongest example
    for tag, key in (("frontier right, older wrong", "gap"), ("plausible but wrong", "n_plaus"),
                     ("confidently wrong", "n_conf_wrong")):
        for iid in sorted((i for i in rank if tag in cands[i]["stats"]["tags"]),
                          key=lambda i: (-cands[i]["stats"][key], -cands[i]["stats"]["score"], i)):
            if take(iid):
                break
    # 2) best item of every job not yet covered, 3) fill with the next best up to per_job
    for iid in rank:
        if per[by_item[iid]["job"]] == 0:
            take(iid)
    for iid in rank:
        take(iid)
    return sorted(picked, key=lambda i: (by_item[i]["job"], -by_item[i]["stats"]["score"]))


# --------------------------------------------------------------------------------------- contact sheet

def resolve_image(run: Path, rel: str) -> Path | None:
    p = run / rel
    if p.exists():
        return p
    stem = p.with_suffix("")
    for ext in IMG_EXTS:
        q = Path(str(stem) + ext)
        if q.exists():
            return q
    return None


def view_label(path: Path) -> str:
    s = path.stem
    for pat in (r"_(cand_\d+)$", r"_(before(?:_[A-Z])?)$", r"_(after(?:_[A-Z])?)$", r"_([A-Za-z]+)$"):
        m = re.search(pat, s)
        if m:
            return m.group(1).replace("_", " ")
    return s[-12:]


def _font(size: int):
    for name in ("DejaVuSans.ttf", "Arial.ttf", "/System/Library/Fonts/Supplemental/Arial.ttf",
                 "/System/Library/Fonts/Helvetica.ttc"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def contact_sheet(paths: list[Path], tile_w: int) -> Image.Image:
    n = len(paths)
    cols = n if n <= 3 else (3 if n in (5, 6, 9) else min(4, n))
    rows = math.ceil(n / cols)
    ims = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        im.thumbnail((tile_w, tile_w * 2), Image.LANCZOS)
        ims.append((im, view_label(p)))
    tile_h = max(im.height for im, _ in ims)
    cap = max(14, tile_w // 18)
    font = _font(cap)
    pad = 4
    W = cols * tile_w + (cols + 1) * pad
    H = rows * (tile_h + cap + 6) + (rows + 1) * pad
    sheet = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for k, (im, lab) in enumerate(ims):
        r, c = divmod(k, cols)
        x = pad + c * (tile_w + pad)
        y = pad + r * (tile_h + cap + 6 + pad)
        sheet.paste(im, (x + (tile_w - im.width) // 2, y))
        d.text((x + 2, y + tile_h + 2), lab, fill=(60, 60, 60), font=font)
    return sheet


def save_sheet(paths: list[Path], out: Path, budget: int = MAX_SHEET_BYTES) -> int:
    for tile_w in (420, 360, 300, 240, 200, 160):
        sheet = contact_sheet(paths, tile_w)
        for q in (80, 70, 60, 50, 40):
            buf = io.BytesIO()
            sheet.save(buf, "WEBP", quality=q, method=6)
            if buf.tell() <= budget:
                out.write_bytes(buf.getvalue())
                return buf.tell()
    out.write_bytes(buf.getvalue())
    return buf.tell()


# ------------------------------------------------------------------------------------------- markdown

def cell(s, n=170) -> str:
    s = " ".join(str(s or "").split()).replace("|", "\\|")
    return s if len(s) <= n else s[: n - 1] + "…"


def short_question(prompt: str) -> str:
    q = prompt.split("\n\n")[0].strip()
    q = re.sub(r"\s*Reply with .*$", "", q, flags=re.S).strip()
    return cell(q, 420)


def fmt_conf(c) -> str:
    try:
        return f"{float(c):.2f}"
    except (TypeError, ValueError):
        return "-"


def section(k: int, iid: str, info: dict, img_name: str | None) -> str:
    it, rows, st = info["item"], info["rows"], info["stats"]
    cat = rows[0].get("category") or (it.get("categories") or ["?"])[0]
    lines = [f"## {k}. {JOB_NAMES.get(it['job'], it['job'])} - {cat.replace('_', ' ')}", ""]
    lines.append(f"`{iid}` &middot; seed {it.get('seed')} &middot; "
                 f"{st['n'] - st['n_wrong']}/{st['n']} models right, {st['n_conf_wrong']} confidently wrong"
                 + (f" &middot; **{', '.join(st['tags'])}**" if st["tags"] else ""))
    lines += ["", f"> {short_question(it.get('prompt', ''))}", ""]
    if img_name:
        lines += [f"![{iid}]({img_name})", ""]
    truth = rows[0].get("truth_answer") or _truth_text(it)
    ref = next((r.get("checker_reason") for r in rows if str(r.get("checker_reason", "")).startswith("reference:")), "")
    ref = re.sub(r"^reference:\s*[^;]*;?\s*", "", ref or "")
    lines.append(f"**Geometry truth:** `{cell(truth, 120)}`" + (f" - {cell(ref, 200)}" if ref else ""))
    lines += ["", "| Model | Answer | Conf. | | Reason (model) | Geometry check |", "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: model_key(r["model"])):
        ok = "✓" if r.get("correct") else "✗"
        chk = r.get("checker_reason") or ""
        chk = "" if chk.startswith("reference:") else chk
        flag = " (plausible)" if r.get("plausible") else ""
        lines.append(f"| {r['model']} | `{cell(r.get('answer'), 70)}` | {fmt_conf(r.get('confidence'))} | {ok}{flag} "
                     f"| {cell(r.get('model_reason'))} | {cell(chk, 110)} |")
    lines += ["", f"**Why it matters on site:** {WHY.get(cat, WHY['clash_identification'])}", "", "---", ""]
    return "\n".join(lines)


# ----------------------------------------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--n", type=int, default=10, help="items in the gallery (default 10)")
    ap.add_argument("--per-job", type=int, default=2, help="max items per job (default 2)")
    ap.add_argument("--mode", default="pictures", help="item mode to draw from (default pictures)")
    a = ap.parse_args(argv)

    run, out = a.run_dir, a.out_dir
    items = {d["id"]: d for d in read_jsonl(run / "items.jsonl")}
    if not items:
        print(f"no items.jsonl in {run}", file=sys.stderr)
        return 2
    rows = load_rows(run, items)
    latest = {}
    for r in rows:   # one row per (item, model); the later row wins
        if r.get("mode", items.get(r.get("item_id"), {}).get("mode")) == a.mode and r.get("item_id") in items:
            latest[(r["item_id"], r["model"])] = r
    grouped = defaultdict(list)
    for (iid, _), r in latest.items():
        grouped[iid].append(r)
    if not grouped:
        print(f"no scored {a.mode} rows in {run}", file=sys.stderr)
        return 2
    models = sorted({m for _, m in latest}, key=model_key)
    by_item = {iid: {"item": items[iid], "rows": rs, "job": items[iid]["job"], "stats": item_stats(rs)}
               for iid, rs in grouped.items()}
    picked = select(by_item, a.n, a.per_job)

    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("*.webp"):
        old.unlink()
    budget = min(MAX_SHEET_BYTES, (MAX_DIR_BYTES - 64 * 1024) // max(1, len(picked)))
    body, total = [], 0
    for k, iid in enumerate(picked, 1):
        info = by_item[iid]
        paths = [p for p in (resolve_image(run, rel) for rel in info["item"].get("images", [])) if p]
        img_name = None
        if paths:
            img_name = f"{k:02d}-{re.sub(r'[^A-Za-z0-9_.-]', '_', iid)}.webp"
            total += save_sheet(paths, out / img_name, budget)
        body.append(section(k, iid, info, img_name))

    tag_n = defaultdict(int)
    for iid in picked:
        for t in by_item[iid]["stats"]["tags"]:
            tag_n[t] += 1
    head = [
        "# Iris VisionBench - failure gallery", "",
        f"Run `{run.name}` &middot; {len(models)} model(s): {', '.join(models)} &middot; "
        f"{len(grouped)} scored {a.mode}-mode items &middot; {len(picked)} shown.", "",
        "Truth comes from scene geometry (distances, bounding boxes, the fix checker), never from a model. Items were "
        "picked, at most "
        f"{a.per_job} per job, for being instructive: **confidently wrong** (most models wrong at confidence >= "
        f"{CONF_HI}), **frontier right, older wrong** (Gemini 4 models right where older ones fail), or **plausible "
        "but wrong** (the reason names the right elements, the geometry says otherwise).", "",
        "Picked: " + (", ".join(f"{v} {k}" for k, v in sorted(tag_n.items())) or "most-missed items") + ".", "",
        "| # | Job | Item | Right | Conf. wrong | Tags |", "|---|---|---|---|---|---|",
    ]
    for k, iid in enumerate(picked, 1):
        st = by_item[iid]["stats"]
        head.append(f"| {k} | {by_item[iid]['job']} | `{iid}` | {st['n'] - st['n_wrong']}/{st['n']} | "
                    f"{st['n_conf_wrong']} | {', '.join(st['tags']) or '-'} |")
    head += ["", "---", ""]
    md = "\n".join(head + body)
    (out / "gallery.md").write_text(md, encoding="utf-8")
    size = sum(p.stat().st_size for p in out.iterdir() if p.is_file())
    print(f"gallery: {len(picked)} items, images {total / 1024:.0f} KB, dir {size / 1024:.0f} KB -> {out / 'gallery.md'}")
    if size > MAX_DIR_BYTES:
        print("warning: output dir exceeds 2 MB", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
