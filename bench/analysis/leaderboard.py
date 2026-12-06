"""Iris VisionBench multi-model leaderboard: Markdown table, findings and slide-size charts.

Usage (from the repo root, with the server venv so `iris_bench` and matplotlib import):

    server/.venv/bin/python bench/analysis/leaderboard.py RUN_DIR [RUN_DIR ...] --out OUT_DIR

Each RUN_DIR is a scored run (item_scores.jsonl, or items.jsonl + graded.jsonl / results.jsonl). A run dir with
none of those at its top level is searched one level down (e.g. runs/m-<model>/), so per-model run dirs work too.
Per-call cost and latency come from RUN_DIR/cache/*.jsonl (cost_usd, latency_s), falling back to the result row.

Writes OUT_DIR/leaderboard.md, leaderboard.json, accuracy_by_model.{png,svg}, category_heatmap.{png,svg},
calibration.{png,svg}. No network, no model calls. Deterministic (seeded bootstrap).
"""
from __future__ import annotations

import argparse
import json
import math
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "server"))

from iris_bench.score import (CONFIDENT, base_id, bootstrap_ci, calibration_rows,  # noqa: E402
                              confidently_wrong_rows, item_rows, read_items, read_results)
from iris_bench.spec import CATEGORIES  # noqa: E402

MODES = ("pictures", "no_image", "swapped", "pictures_text")
MODE_LABEL = {"pictures": "Pictures", "no_image": "No image", "swapped": "Swapped picture",
              "pictures_text": "Pictures + measured facts"}
CAT_SHORT = {"clash_identification": "Clash ID", "relationship_understanding": "Relationship",
             "element_selection": "Element select", "spatial_reasoning": "Spatial",
             "opening_selection": "Opening select", "movement_estimation": "Movement est.",
             "resolution_validity": "Resolution valid", "new_clash_detection": "New clash"}
CAT_LONG = {"clash_identification": "Clash identification", "relationship_understanding": "Relationship understanding",
            "element_selection": "Element selection", "spatial_reasoning": "Spatial reasoning",
            "opening_selection": "Opening selection", "movement_estimation": "Movement estimation",
            "resolution_validity": "Resolution validity", "new_clash_detection": "New clash detection"}
ALPHA = 0.05
N_BOOT = 2000
SEED = 0

# Light theme, reference categorical palette (fixed slot order) and blue sequential ramp.
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
SEQ_BLUE = ["#f4f8fd", "#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
INK, INK2, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
MODE_COLOR = {m: SERIES[i] for i, m in enumerate(MODES)}


# ---------------------------------------------------------------- loading

def _jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def _rows_from_dir(d: Path) -> list[dict] | None:
    if (d / "item_scores.jsonl").exists():
        return _jsonl(d / "item_scores.jsonl")
    if (d / "items.jsonl").exists():
        for name in ("graded.jsonl", "results.jsonl"):
            if (d / name).exists():
                return item_rows(read_items(d / "items.jsonl"), read_results(d / name))
    return None


def _cache_map(d: Path) -> dict[tuple[str, str], tuple]:
    out = {}
    for p in sorted((d / "cache").glob("*.jsonl")) if (d / "cache").is_dir() else []:
        for l in p.read_text().splitlines():
            if not l.strip():
                continue
            try:
                c = json.loads(l)
            except json.JSONDecodeError:
                continue
            if c.get("model") and c.get("item_id"):
                out[(c["model"], c["item_id"])] = (c.get("cost_usd"), c.get("latency_s"))
    return out


def load(run_dirs: list[Path]) -> list[dict]:
    rows: dict[tuple[str, str], dict] = {}
    for rd in run_dirs:
        dirs = [rd] if _rows_from_dir(rd) is not None else sorted(p for p in rd.iterdir() if p.is_dir())
        for d in dirs:
            rs = _rows_from_dir(d)
            if rs is None:
                continue
            cache = {**_cache_map(rd), **_cache_map(d)}
            for r in rs:
                cost, lat = cache.get((r["model"], r["item_id"]), (None, None))
                r["cost_usd"] = cost if cost is not None else r.get("cost_usd")
                r["latency_s"] = lat if lat is not None else r.get("latency_s")
                r.setdefault("base_id", base_id(r["item_id"]))
                rows[(r["model"], r["item_id"])] = r
    if not rows:
        sys.exit(f"no scored rows found under {', '.join(map(str, run_dirs))}")
    return list(rows.values())


# ---------------------------------------------------------------- statistics

def mean(xs) -> float:
    xs = list(xs)
    return sum(xs) / len(xs) if xs else math.nan


def ci(vals: list[float]) -> tuple[float, float]:
    return bootstrap_ci(vals, n_boot=N_BOOT, seed=SEED)


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar (binomial on the discordant pairs)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def wilson(p: float, n: int, z: float = 1.959964) -> tuple[float, float]:
    """Wilson score interval: unlike the bootstrap it does not collapse to zero width at 0% or 100%."""
    if not n:
        return (math.nan, math.nan)
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def holm(ps: list[float]) -> list[float]:
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


def paired(rows_a: list[dict], rows_b: list[dict], key: str = "base_id") -> list[tuple[float, float]]:
    a = {r[key]: r["correct"] for r in rows_a}
    b = {r[key]: r["correct"] for r in rows_b}
    return [(a[k], b[k]) for k in sorted(a) if k in b]


def delta_stats(pairs: list[tuple[float, float]]) -> dict:
    """b - a over paired items, with a bootstrap CI."""
    diffs = [y - x for x, y in pairs]
    lo, hi = ci(diffs) if diffs else (math.nan, math.nan)
    return {"n": len(diffs), "delta": mean(diffs), "lo": lo, "hi": hi,
            "sig": bool(diffs) and (lo > 0 or hi < 0)}


# ---------------------------------------------------------------- aggregation

def summarize(rows: list[dict]) -> dict:
    by_model: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_model[r["model"]].append(r)

    cal = {(c["model"], c["mode"]): c for c in calibration_rows(rows) if c["table"] == "calibration_summary"}
    buckets = defaultdict(list)
    for c in calibration_rows(rows):
        if c["table"] == "calibration":
            buckets[(c["model"], c["mode"])].append(c)
    cw = {(c["model"], c["mode"]): c for c in confidently_wrong_rows(rows) if c["category"] == "ALL"}

    models = {}
    for m, rs in by_model.items():
        mode_rows = {md: [r for r in rs if r["mode"] == md] for md in MODES}
        pics = mode_rows["pictures"]
        acc = {}
        for md, mr in mode_rows.items():
            vals = [r["correct"] for r in mr]
            lo, hi = ci(vals) if vals else (math.nan, math.nan)
            acc[md] = {"n": len(vals), "acc": mean(vals), "lo": lo, "hi": hi}
        costs = [r["cost_usd"] for r in pics if isinstance(r.get("cost_usd"), (int, float))]
        lats = [r["latency_s"] for r in pics if isinstance(r.get("latency_s"), (int, float))]
        n_correct = sum(r["correct"] for r in pics)
        all_costs = [r["cost_usd"] for r in rs if isinstance(r.get("cost_usd"), (int, float))]
        conf_rows = [r for r in pics if r.get("confidence") is not None and r.get("error") != "ungraded"]
        over = [r["confidence"] - r["correct"] for r in conf_rows]
        olo, ohi = ci(over) if over else (math.nan, math.nan)
        cats = {}
        for cat in CATEGORIES:
            cr = [r["correct"] for r in pics if cat in (r.get("categories") or [r.get("category")])]
            if cr:
                lo, hi = ci(cr)
                cats[cat] = {"n": len(cr), "acc": mean(cr), "lo": lo, "hi": hi}
        c_sum, c_cw = cal.get((m, "pictures"), {}), cw.get((m, "pictures"), {})
        models[m] = {
            "acc": acc,
            "lift": delta_stats(paired(mode_rows["no_image"], pics)),           # pictures - no_image
            "swap_drop": delta_stats(paired(mode_rows["swapped"], pics)),       # pictures - swapped
            "text_gap": delta_stats(paired(pics, mode_rows["pictures_text"])),  # pictures_text - pictures
            "ece": c_sum.get("ece", math.nan), "mean_conf": c_sum.get("mean_conf", math.nan),
            "overconf": {"delta": mean(over), "lo": olo, "hi": ohi, "n": len(over)},
            "cw_rate": c_cw.get("rate", math.nan), "cw_n": c_cw.get("n_cw", 0), "conf_n": c_cw.get("n_conf", 0),
            "cost_per_q": mean(costs), "cost_per_correct": (sum(costs) / n_correct) if n_correct and costs else math.nan,
            "cost_total_all_modes": sum(all_costs), "n_calls": len(rs),
            "latency_med": statistics.median(lats) if lats else math.nan,
            "cats": cats, "calibration": sorted(buckets.get((m, "pictures"), []), key=lambda b: b["lo"]),
            "_pics": pics,
        }

    order = sorted(models, key=lambda m: (-_nz(models[m]["acc"]["pictures"]["acc"]), m))
    # Colour follows the model (alphabetical slot), never its rank.
    colors = {m: SERIES[i % len(SERIES)] for i, m in enumerate(sorted(models))}

    sig = []
    if len(order) > 1:
        top = order[0]
        for m in order[1:]:
            pr = paired(models[top]["_pics"], models[m]["_pics"], key="item_id")
            b = sum(1 for x, y in pr if x == 1.0 and y != 1.0)
            c = sum(1 for x, y in pr if x != 1.0 and y == 1.0)
            d = delta_stats([(y, x) for x, y in pr])  # top - other
            sig.append({"model": m, "n": len(pr), "top_only": b, "other_only": c, "delta": d["delta"],
                        "lo": d["lo"], "hi": d["hi"], "p": mcnemar_exact(b, c)})
        for s, pa in zip(sig, holm([s["p"] for s in sig])):
            s["p_holm"] = pa
    return {"models": models, "order": order, "colors": colors, "sig": sig}


def _nz(v: float) -> float:
    return -1.0 if v is None or (isinstance(v, float) and math.isnan(v)) else v


# ---------------------------------------------------------------- formatting

def pct(v, signed=False) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "–"
    return f"{100 * v:+.1f}" if signed else f"{100 * v:.1f}%"


def pts(v) -> str:
    return "–" if v is None or math.isnan(v) else f"{100 * v:+.1f} pts"


def acc_ci(a: dict) -> str:
    if not a["n"]:
        return "–"
    return f"{pct(a['acc'])} [{100 * a['lo']:.0f}–{100 * a['hi']:.0f}]"


def money(v, digits=4) -> str:
    return "–" if v is None or math.isnan(v) else f"${v:.{digits}f}"


def pval(p) -> str:
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def md_table(head: list[str], rows: list[list], align: list[str] | None = None) -> list[str]:
    align = align or ["---"] + ["--:"] * (len(head) - 1)
    return ["| " + " | ".join(head) + " |", "| " + " | ".join(align) + " |"] + \
           ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]


# ---------------------------------------------------------------- findings

def findings(S: dict) -> list[str]:
    M, order, sig = S["models"], S["order"], S["sig"]
    out = []
    top = order[0]
    ta = M[top]["acc"]["pictures"]

    # 1. Best model, with significance against each other model.
    if len(order) == 1:
        out.append(f"**{top}** answers {pct(ta['acc'])} of picture questions correctly "
                   f"(95% CI {100 * ta['lo']:.0f}–{100 * ta['hi']:.0f}%, n={ta['n']}).")
    else:
        beaten = [s["model"] for s in sig if s["p_holm"] < ALPHA]
        tied = [s["model"] for s in sig if s["p_holm"] >= ALPHA]
        s = f"**{top}** has the highest picture accuracy, {pct(ta['acc'])} (95% CI {100 * ta['lo']:.0f}–{100 * ta['hi']:.0f}%)."
        if not tied:
            s += f" Its lead over every other model is significant (exact McNemar on paired items, Holm-adjusted p<{ALPHA})."
        elif not beaten:
            s += (f" Its lead is not statistically significant against any other model at this sample size "
                  f"(Holm-adjusted McNemar p≥{ALPHA}), so the top of the table is a statistical tie.")
        else:
            s += (f" It is significantly ahead of {', '.join(beaten)} (Holm-adjusted McNemar p<{ALPHA}), "
                  f"but not statistically separable from {', '.join(tied)}.")
        out.append(s)

    # 2. Hardest category.
    cat_means = {}
    for cat in CATEGORIES:
        vals = [M[m]["cats"][cat]["acc"] for m in order if cat in M[m]["cats"]]
        if len(vals) == len(order):
            cat_means[cat] = mean(vals)
    if cat_means:
        hard = min(cat_means, key=cat_means.get)
        easy = max(cat_means, key=cat_means.get)
        lowest_for = [m for m in order if M[m]["cats"][hard]["acc"] <= min(c["acc"] for c in M[m]["cats"].values())]
        who = ("every model" if len(lowest_for) == len(order) else
               f"{len(lowest_for)} of {len(order)} models") if len(order) > 1 else "this model"
        hard_hi = max(wilson(M[m]["cats"][hard]["acc"], M[m]["cats"][hard]["n"])[1] for m in order)
        easy_lo = min(wilson(M[m]["cats"][easy]["acc"], M[m]["cats"][easy]["n"])[0] for m in order)
        whose = ("Every model's 95% Wilson CI for it lies below every model's CI" if len(order) > 1 else
                 "Its 95% Wilson CI lies entirely below the CI")
        sep = (f" {whose} for the easiest category, "
               f"{CAT_LONG[easy]} ({pct(cat_means[easy])})." if hard_hi < easy_lo else
               f" The easiest is {CAT_LONG[easy]} ({pct(cat_means[easy])}); per-category n is small, "
               "so read the ordering as indicative, not ranked.")
        avg = "mean picture accuracy" if len(order) > 1 else "picture accuracy"
        out.append(f"**{CAT_LONG[hard]}** is the hardest category ({avg} {pct(cat_means[hard])}; lowest for {who})."
                   + sep)

    # 3. Seeing vs reasoning gap (pictures_text - pictures).
    tg = [(m, M[m]["text_gap"]) for m in order if M[m]["text_gap"]["n"]]
    if tg:
        up = [m for m, d in tg if d["sig"] and d["delta"] > 0]
        avg = mean(d["delta"] for _, d in tg)
        n = tg[0][1]["n"]
        if up:
            out.append(f"**Seeing vs reasoning gap:** adding the measured facts as text changes accuracy by "
                       f"{pts(avg)} on average over paired questions; the gain is significant (95% CI excludes 0) for "
                       f"{', '.join(up)}. Given the geometry in words, {'these models mostly answer' if len(up) > 1 else up[0] + ' mostly answers'} "
                       f"correctly, so much of the error is in reading the picture, not in reasoning.")
        else:
            ex = ", ".join(f"{m} {pts(d['delta'])} [{100 * d['lo']:+.0f}, {100 * d['hi']:+.0f}]" for m, d in tg[:3])
            out.append(f"**Seeing vs reasoning gap:** adding the measured facts as text moves accuracy by {pts(avg)} "
                       f"on average ({ex}; ~{n} paired questions per model), but "
                       f"{'no model' + chr(39) + 's 95% CI excludes' if len(tg) > 1 else 'its 95% CI includes'} zero, so "
                       "this run cannot yet separate a perception gap from noise.")

    # 4. Vision lift and swapped-picture control.
    lf = [(m, M[m]["lift"]) for m in order if M[m]["lift"]["n"]]
    if lf:
        pos = [m for m, d in lf if d["sig"] and d["delta"] > 0]
        rng = f"{pts(min(d['delta'] for _, d in lf))} to {pts(max(d['delta'] for _, d in lf))}" if len(lf) > 1 \
            else f"{pts(lf[0][1]['delta'])} [{100 * lf[0][1]['lo']:+.0f}, {100 * lf[0][1]['hi']:+.0f}]"
        sw = [M[m]["swap_drop"] for m in order if M[m]["swap_drop"]["n"]]
        sw_txt = ""
        if sw:
            sw_sig = sum(1 for d in sw if d["sig"] and d["delta"] > 0)
            sw_txt = (f" Swapping in the wrong scene's picture lowers accuracy by {100 * mean(d['delta'] for d in sw):.1f} pts on average "
                      f"(significant for {sw_sig} of {len(sw)}), confirming the answers depend on the image.")
        if len(pos) == len(lf):
            lead = (f"**Pictures matter:** vision lift (pictures − no image, paired) is {rng}, significant for "
                    f"{'every model' if len(lf) > 1 else 'this model'}.")
        elif pos:
            lead = (f"**Vision lift** (pictures − no image, paired) is {rng}; significant only for {', '.join(pos)}.")
        else:
            lead = (f"**Vision lift** (pictures − no image, paired) is {rng}, "
                    f"{'with no model' + chr(39) + 's CI excluding zero' if len(lf) > 1 else 'a CI that includes zero'}: "
                    "on these paired items picture accuracy is not yet distinguishable from answering blind.")
        out.append(lead + sw_txt)

    # 5. Overconfidence.
    oc = [(m, M[m]) for m in order if M[m]["overconf"]["n"]]
    if oc:
        over = [m for m, d in oc if d["overconf"]["lo"] > 0]
        cwr = [d["cw_rate"] for _, d in oc if not math.isnan(d["cw_rate"])]
        cw_txt = (f"{pct(min(cwr))}–{pct(max(cwr))}" if len(cwr) > 1 else pct(cwr[0])) if cwr else "–"
        gaps = [d["overconf"]["delta"] for _, d in oc]
        gap_txt = f"{pts(min(gaps))} to {pts(max(gaps))}" if len(gaps) > 1 else pts(gaps[0])
        if over:
            who = ("All models are" if len(over) == len(oc) and len(oc) > 1 else
                   f"{oc[0][0]} is" if len(oc) == 1 else f"{', '.join(over)} {'is' if len(over) == 1 else 'are'}")
            out.append(f"**Overconfidence:** {who} significantly overconfident on pictures — mean stated confidence "
                       f"exceeds accuracy by {gap_txt} (bootstrap CI above 0); {cw_txt} of answers are confidently "
                       f"wrong (confidence ≥ {CONFIDENT:g} and incorrect).")
        else:
            out.append(f"**Calibration:** confidence minus accuracy is {gap_txt}, not significantly above zero; "
                       f"{cw_txt} of picture answers are confidently wrong (confidence ≥ {CONFIDENT:g}).")

    # 6. Cost-effectiveness.
    priced = [m for m in order if not math.isnan(M[m]["cost_per_correct"])]
    if len(priced) > 1 and top in priced:
        cheap = min(priced, key=lambda m: M[m]["cost_per_correct"])
        if cheap != top:
            s = next(x for x in sig if x["model"] == cheap)
            ratio = M[top]["cost_per_correct"] / M[cheap]["cost_per_correct"]
            peq = "p<0.001" if s["p_holm"] < 0.001 else f"p={s['p_holm']:.3f}"
            verdict = (f"{100 * s['delta']:.1f} pts behind {top}, a significant gap (Holm {peq})"
                       if s["p_holm"] < ALPHA else
                       f"{100 * s['delta']:.1f} pts behind {top}, a gap this run cannot call significant "
                       f"(Holm {peq})")
            out.append(f"**Cost:** {cheap} is the cheapest per correct picture answer at "
                       f"{money(M[cheap]['cost_per_correct'])} vs {money(M[top]['cost_per_correct'])} for {top} "
                       f"({ratio:.1f}× cheaper); its accuracy is {verdict}.")
        else:
            out.append(f"**Cost:** {top} is both the most accurate and the cheapest per correct picture answer "
                       f"({money(M[top]['cost_per_correct'])}).")
    elif priced:
        m = priced[0]
        out.append(f"**Cost:** {money(M[m]['cost_per_q'])} per picture question, {money(M[m]['cost_per_correct'])} per "
                   f"correct answer; median latency {M[m]['latency_med']:.1f} s.")
    return out


# ---------------------------------------------------------------- markdown

def render_md(S: dict, run_dirs: list[Path]) -> str:
    M, order, sig = S["models"], S["order"], S["sig"]
    L = ["# Iris VisionBench leaderboard", "",
         f"Source: {', '.join(f'`{p}`' for p in run_dirs)} · {len(order)} model(s) · "
         f"accuracy in % with 95% bootstrap CI (seeded, {N_BOOT} resamples).", "",
         "## Findings", ""]
    L += [f"- {f}" for f in findings(S)]
    L += ["", "## Leaderboard (sorted by pictures accuracy)", ""]
    head = ["Model", "Pictures [95% CI]", "No image", "Swapped", "Pictures + text", "Vision lift",
            "ECE", "Conf. wrong", "$ / question", "$ / correct", "Median latency", "n"]
    rows = []
    for m in order:
        d = M[m]
        a = d["acc"]
        lift = d["lift"]
        lift_s = "–" if not lift["n"] else f"{pct(lift['delta'], True)}{'*' if lift['sig'] else ''}"
        rows.append([f"**{m}**", acc_ci(a["pictures"]), pct(a["no_image"]["acc"]), pct(a["swapped"]["acc"]),
                     pct(a["pictures_text"]["acc"]), lift_s,
                     "–" if math.isnan(d["ece"]) else f"{d['ece']:.3f}",
                     pct(d["cw_rate"]), money(d["cost_per_q"]), money(d["cost_per_correct"]),
                     "–" if math.isnan(d["latency_med"]) else f"{d['latency_med']:.1f} s",
                     f"{a['pictures']['n']}"])
    L += md_table(head, rows)
    n_ctl = {md: sorted({M[m]["acc"][md]["n"] for m in order}) for md in MODES}
    L += ["",
          "*Pictures / No image / Swapped / Pictures + text* = accuracy of the same base questions asked with the "
          "rendered views, with no image, with another scene's views, and with views plus measured facts. "
          f"Control-mode n per model: no image {n_ctl['no_image']}, swapped {n_ctl['swapped']}, pictures + text "
          f"{n_ctl['pictures_text']}. *Vision lift* = pictures − no image in points, paired on the questions asked "
          "in both modes (* = 95% CI excludes 0). *ECE* = expected calibration error on pictures (5 equal-width "
          f"buckets; 0 is perfect). *Conf. wrong* = share of picture answers with confidence ≥ {CONFIDENT:g} that are "
          "wrong. Cost and latency are per picture-mode call (from the run cache); *$ / correct* = total picture "
          "cost ÷ correct picture answers. *n* = picture questions."]

    L += ["", "## Accuracy by category (pictures mode)", ""]
    cats = [c for c in CATEGORIES if any(c in M[m]["cats"] for m in order)]
    head = ["Model"] + [CAT_LONG[c] for c in cats]
    rows = [[f"**{m}**"] + [f"{pct(M[m]['cats'][c]['acc'])} ({M[m]['cats'][c]['n']})" if c in M[m]["cats"] else "–"
                            for c in cats] for m in order]
    if len(order) > 1:
        rows.append(["*Mean of models*"] + [pct(mean(M[m]["cats"][c]["acc"] for m in order if c in M[m]["cats"]))
                                           for c in cats])
    L += md_table(head, rows)
    L += ["", "Cells: accuracy (n questions). An item scored under two categories counts in both."]

    L += ["", "## Pairwise significance vs the top model (pictures, paired items)", ""]
    if sig:
        top = order[0]
        head = ["Model", "Paired n", f"Only {top} right", "Only model right", f"Δ ({top} − model) [95% CI]",
                "McNemar p (exact)", "Holm-adjusted p"]
        rows = [[s["model"], s["n"], s["top_only"], s["other_only"],
                 f"{pts(s['delta'])} [{100 * s['lo']:+.1f}, {100 * s['hi']:+.1f}]", pval(s["p"]),
                 pval(s["p_holm"]) + (" *" if s["p_holm"] < ALPHA else "")] for s in sig]
        L += md_table(head, rows)
        L += ["", f"Exact two-sided McNemar test on discordant pairs of the same picture items; * = significant at "
                  f"α={ALPHA} after Holm correction across the {len(sig)} comparisons."]
    else:
        L += ["Only one model in this run; pairwise tests need at least two."]

    L += ["", "## Cost and calibration detail", ""]
    head = ["Model", "Mean confidence", "Accuracy", "Overconfidence [95% CI]", "Confidently wrong",
            "Calls (all modes)", "Total $ (all modes)"]
    rows = []
    for m in order:
        d = M[m]
        o = d["overconf"]
        rows.append([m, pct(d["mean_conf"]), pct(d["acc"]["pictures"]["acc"]),
                     "–" if not o["n"] else f"{pts(o['delta'])} [{100 * o['lo']:+.1f}, {100 * o['hi']:+.1f}]",
                     f"{d['cw_n']} / {d['conf_n']}", d["n_calls"], money(d["cost_total_all_modes"], 2)])
    L += md_table(head, rows)
    L += ["", "Charts: `accuracy_by_model.png`, `category_heatmap.png`, `calibration.png` (SVG alongside).", ""]
    return "\n".join(L)


# ---------------------------------------------------------------- charts

def _style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "font.family": "sans-serif", "font.sans-serif": ["Inter", "Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 17, "axes.titlesize": 26, "axes.titleweight": "bold", "axes.titlelocation": "left",
        "axes.titlepad": 18, "axes.labelsize": 18, "axes.labelcolor": INK2, "axes.edgecolor": GRID,
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "xtick.color": INK, "ytick.color": INK2, "xtick.labelsize": 17, "ytick.labelsize": 16,
        "xtick.major.size": 0, "ytick.major.size": 0, "axes.grid": True, "axes.grid.axis": "y",
        "grid.color": GRID, "grid.linewidth": 1.0, "legend.frameon": False, "legend.fontsize": 17,
        "text.color": INK, "svg.fonttype": "none",
    })
    return plt


def _save(fig, out: Path, name: str):
    fig.savefig(out / f"{name}.png", dpi=100)
    fig.savefig(out / f"{name}.svg")


def chart_accuracy(S: dict, out: Path, plt):
    import numpy as np
    from matplotlib.patches import FancyBboxPatch  # noqa: F401
    M, order = S["models"], S["order"]
    modes = [md for md in MODES if any(M[m]["acc"][md]["n"] for m in order)]
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.subplots_adjust(left=0.07, right=0.98, top=0.80, bottom=0.09)
    x = np.arange(len(order))
    group_w = 0.8
    w = group_w / len(modes)
    for i, md in enumerate(modes):
        accs = [M[m]["acc"][md]["acc"] if M[m]["acc"][md]["n"] else np.nan for m in order]
        lo = [M[m]["acc"][md]["lo"] for m in order]
        hi = [M[m]["acc"][md]["hi"] for m in order]
        xs = x - group_w / 2 + w * (i + 0.5)
        ax.bar(xs, [100 * a for a in accs], width=w * 0.9, color=MODE_COLOR[md], label=MODE_LABEL[md],
               edgecolor=SURFACE, linewidth=2, zorder=2)
        err = [[100 * (a - l) if not np.isnan(a) else 0 for a, l in zip(accs, lo)],
               [100 * (h - a) if not np.isnan(a) else 0 for a, h in zip(accs, hi)]]
        ax.errorbar(xs, [100 * a for a in accs], yerr=err, fmt="none", ecolor=INK, elinewidth=1.6, capsize=5,
                    capthick=1.6, zorder=3)
        if md == "pictures":  # selective direct labels: the headline mode only
            for xx, a, h in zip(xs, accs, hi):
                if not np.isnan(a):
                    ax.text(xx, 100 * h + 1.5, f"{100 * a:.0f}%", ha="center", va="bottom", fontsize=16,
                            fontweight="bold", color=INK)
    ax.set_xticks(x)
    ax.set_xticklabels(order)
    ax.set_ylim(0, 108)
    ax.set_yticks(range(0, 101, 20))
    ax.set_yticklabels([f"{t}%" for t in range(0, 101, 20)])
    ax.set_ylabel("Accuracy vs geometry-derived truth")
    fig.suptitle("Iris VisionBench — accuracy by model and input mode", x=0.07, y=0.965, ha="left",
                 fontsize=28, fontweight="bold", color=INK)
    fig.text(0.07, 0.885, "Same base questions; error bars = 95% bootstrap CI. Models sorted by pictures accuracy.",
             fontsize=17, color=INK2)
    ax.legend(loc="upper left", bbox_to_anchor=(0, 1.06), ncol=len(modes), handlelength=1.2, columnspacing=1.6)
    _save(fig, out, "accuracy_by_model")
    plt.close(fig)


def chart_heatmap(S: dict, out: Path, plt):
    import numpy as np
    from matplotlib.colors import LinearSegmentedColormap
    M, order = S["models"], S["order"]
    cats = [c for c in CATEGORIES if any(c in M[m]["cats"] for m in order)]
    data = np.array([[M[m]["cats"][c]["acc"] if c in M[m]["cats"] else np.nan for c in cats] for m in order])
    cmap = LinearSegmentedColormap.from_list("seqblue", SEQ_BLUE)
    cmap.set_bad("#f2f2f2")
    h = min(9, 3.2 + 0.85 * len(order))
    fig, ax = plt.subplots(figsize=(16, max(h, 9)))
    fig.subplots_adjust(left=0.17, right=0.94, top=0.76, bottom=0.05)
    im = ax.imshow(data * 100, cmap=cmap, vmin=0, vmax=100, aspect="auto")
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks(range(len(cats)))
    ax.set_xticklabels([CAT_LONG[c].replace(" ", "\n", 1) for c in cats], fontsize=16)
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels(order, fontsize=17, color=INK)
    ax.set_xticks(np.arange(-.5, len(cats)), minor=True)
    ax.set_yticks(np.arange(-.5, len(order)), minor=True)
    ax.grid(which="minor", color=SURFACE, linewidth=3)
    ax.tick_params(which="minor", length=0)
    for i, m in enumerate(order):
        for j, c in enumerate(cats):
            v = data[i, j]
            if np.isnan(v):
                ax.text(j, i, "–", ha="center", va="center", color=INK2, fontsize=18)
                continue
            n = M[m]["cats"][c]["n"]
            col = SURFACE if v >= 0.55 else INK
            ax.text(j, i - 0.08, f"{100 * v:.0f}%", ha="center", va="center", color=col, fontsize=21,
                    fontweight="bold")
            ax.text(j, i + 0.22, f"n={n}", ha="center", va="center", color=col, fontsize=12, alpha=0.85)
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.015)
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=14, colors=INK2)
    cb.set_ticks([0, 25, 50, 75, 100])
    cb.set_ticklabels(["0%", "25%", "50%", "75%", "100%"])
    fig.suptitle("Accuracy by task category (pictures mode)", x=0.03, y=0.965, ha="left", fontsize=28,
                 fontweight="bold", color=INK)
    fig.text(0.03, 0.875, "Rows sorted by overall pictures accuracy; darker = more accurate; n = questions per cell.",
             fontsize=17, color=INK2)
    _save(fig, out, "category_heatmap")
    plt.close(fig)


def chart_calibration(S: dict, out: Path, plt):
    M, order, colors = S["models"], S["order"], S["colors"]
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.subplots_adjust(left=0.08, right=0.72, top=0.82, bottom=0.12)
    ax.plot([0, 100], [0, 100], color=INK2, linestyle=(0, (4, 4)), linewidth=1.5, zorder=1)
    ax.text(54, 49, "perfect calibration", color=INK2, fontsize=14, ha="left", va="top")
    ax.axvspan(100 * CONFIDENT, 100, color="#f5f5f5", zorder=0)
    for m in order:
        bs = [b for b in M[m]["calibration"] if b["n"] > 0]
        if not bs:
            continue
        xs = [100 * b["mean_conf"] for b in bs]
        ys = [100 * b["accuracy"] for b in bs]
        ax.plot(xs, ys, color=colors[m], linewidth=2.5, zorder=2)
        ax.scatter(xs, ys, s=[60 + 6 * b["n"] for b in bs], color=colors[m], edgecolor=SURFACE, linewidth=2,
                   zorder=3, label=f"{m}  (ECE {M[m]['ece']:.2f})")
    ax.set_xlim(0, 102)
    ax.set_ylim(0, 105)
    ax.set_xlabel("Stated confidence (bucket mean)")
    ax.set_ylabel("Actual accuracy")
    ax.set_xticks(range(0, 101, 20))
    ax.set_xticklabels([f"{t}%" for t in range(0, 101, 20)])
    ax.set_yticks(range(0, 101, 20))
    ax.set_yticklabels([f"{t}%" for t in range(0, 101, 20)])
    ax.grid(True, axis="both")
    ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1.0), fontsize=16, markerscale=0.8, labelspacing=1.0)
    fig.text(0.735, 0.14, "Below the diagonal = overconfident.\nDot size grows with answers in bucket.\n"
                          f"Shaded: confidence ≥ {CONFIDENT:g}.", fontsize=14, color=INK2, va="bottom")
    fig.suptitle("Calibration — stated confidence vs accuracy (pictures mode)", x=0.08, y=0.965, ha="left",
                 fontsize=28, fontweight="bold", color=INK)
    fig.text(0.08, 0.89, "Five equal-width confidence buckets; buckets with few answers are noisy.",
             fontsize=17, color=INK2)
    _save(fig, out, "calibration")
    plt.close(fig)


# ---------------------------------------------------------------- main

def _jsonable(S: dict) -> dict:
    models = {m: {k: v for k, v in d.items() if not k.startswith("_")} for m, d in S["models"].items()}
    return {"order": S["order"], "models": models, "pairwise_vs_top": S["sig"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run_dirs", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--no-charts", action="store_true")
    a = ap.parse_args(argv)
    rows = load(a.run_dirs)
    S = summarize(rows)
    a.out.mkdir(parents=True, exist_ok=True)
    md = render_md(S, a.run_dirs)
    (a.out / "leaderboard.md").write_text(md)
    (a.out / "leaderboard.json").write_text(json.dumps(_jsonable(S), indent=1, default=str,
                                                       allow_nan=True))
    if not a.no_charts:
        plt = _style()
        chart_accuracy(S, a.out, plt)
        chart_heatmap(S, a.out, plt)
        chart_calibration(S, a.out, plt)
    print(f"wrote {a.out}/leaderboard.md ({len(S['order'])} models, {len(rows)} rows)")


if __name__ == "__main__":
    main()
