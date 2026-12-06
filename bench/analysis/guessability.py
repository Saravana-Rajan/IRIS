#!/usr/bin/env python3
"""Guessability audit for an Iris VisionBench run: which jobs can be answered without looking at the picture?

Usage:
    python bench/analysis/guessability.py RUN_DIR [--json OUT.json | --json -] [--boot 2000] [--seed 0]

RUN_DIR holds items.jsonl plus item_scores.jsonl (preferred) or graded.jsonl / results.jsonl. Markdown goes to
stdout; --json PATH also writes the numbers as JSON (--json - prints JSON instead of markdown).

What it reports
  1. Per job: chance accuracy of a uniform random answer, taken from each item's JSON-Schema answer space, and the
     majority-class baseline (always give the most common truth answer of that question format).
  2. Per model x job: accuracy in pictures / no_image / swapped / pictures_text with Wilson 95% CIs, and
     vision lift = pictures - no_image paired on the same base question (bootstrap 95% CI).
  3. A job is flagged "blind-guessable" when the pooled no_image accuracy (all models) has a Wilson lower bound
     above chance, or the majority baseline is >= 60%.
  4. The vision-required subset (unflagged jobs) and each model's pictures accuracy on it.

Standalone on purpose (stdlib only): it reads the run's JSONL files and never calls a model.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

MODES = ("pictures", "no_image", "swapped", "pictures_text")
META_FIELDS = ("confidence", "reason")
SET_FIELDS = ("fitting", "valid")      # list answers graded as sets (runner.SET_FIELDS); other lists are ordered
CHECK_JOBS = ("J3_fix",)               # graded by the geometry checker: any fix that works passes, so no closed set
MAJORITY_FLAG = 0.60
BLIND_FLOOR = 0.10                     # stands in for chance when chance is n/a (checker-graded jobs)
Z = 1.959963984540054


# ------------------------------------------------------------------------------------------------ stats

def wilson(k: float, n: int, z: float = Z) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, mid - half), min(1.0, mid + half))


def boot_mean_ci(xs: list[float], n_boot: int = 2000, seed: int = 0) -> tuple[float, float]:
    if not xs:
        return (float("nan"), float("nan"))
    rng = random.Random(seed)
    n = len(xs)
    means = sorted(sum(xs[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot))
    return (means[int(0.025 * (n_boot - 1))], means[int(math.ceil(0.975 * (n_boot - 1)))])


# ------------------------------------------------------------------------------------------------ loading

def read_jsonl(p: Path) -> list[dict]:
    with open(p) as f:
        return [json.loads(line) for line in f if line.strip()]


def base_id(item_id: str) -> str:
    for m in ("pictures_text", "no_image", "swapped", "pictures"):
        if item_id.endswith("-" + m):
            return item_id[: -len(m) - 1]
    return item_id


def load_rows(run: Path, items: dict[str, dict]) -> list[dict]:
    """One row per (model, item): model, job, mode, base_id, correct (0/1), parsed. Unparsed/failed = wrong."""
    if (run / "item_scores.jsonl").exists():
        return [{"model": r["model"], "job": r["job"], "mode": r["mode"], "base_id": r.get("base_id") or
                 base_id(r["item_id"]), "item_id": r["item_id"], "correct": float(r["correct"]),
                 "parsed": bool(r.get("parsed", True))} for r in read_jsonl(run / "item_scores.jsonl")]
    src = run / "graded.jsonl" if (run / "graded.jsonl").exists() else run / "results.jsonl"
    rows = []
    for r in read_jsonl(src):
        it = items.get(r["item_id"])
        if it is None:
            continue
        rows.append({"model": r["model"], "job": it["job"], "mode": it["mode"], "base_id": base_id(it["id"]),
                     "item_id": it["id"], "correct": 1.0 if r.get("correct") is True else 0.0,
                     "parsed": r.get("reply") is not None})
    return rows


# ------------------------------------------------------------------------------------------------ chance / majority

def core_props(schema: dict) -> dict:
    return {k: v for k, v in (schema.get("properties") or {}).items() if k not in META_FIELDS}


def field_chance(name: str, prop: dict) -> tuple[float | None, str]:
    """(P(uniform random valid answer is right), how) for one answer field; None = no closed answer set."""
    t = prop.get("type")
    if "enum" in prop:
        n = len(prop["enum"])
        return 1.0 / n, f"1/{n} options"
    if t == "boolean":
        return 0.5, "yes/no"
    if t == "array":
        sub = prop.get("items") or {}
        if "enum" in sub:
            opts = len(sub["enum"])
        elif sub.get("type") == "integer" and "minimum" in sub and "maximum" in sub:
            opts = int(sub["maximum"]) - int(sub["minimum"]) + 1
        else:
            return None, "open list"
        lo = int(prop.get("minItems", 0))
        hi = min(int(prop.get("maxItems", opts)), opts)
        if name in SET_FIELDS:      # any subset with size in [lo, hi]
            k = sum(math.comb(opts, s) for s in range(lo, hi + 1))
            return 1.0 / k, f"1/{k} subsets"
        k = sum(math.perm(opts, s) for s in range(lo, hi + 1))   # ordered answers
        return 1.0 / k, f"1/{k} orderings"
    return None, "open value"


def item_chance(it: dict) -> tuple[float | None, str]:
    if it["job"] in CHECK_JOBS:
        return None, "n/a: free-form move (element, direction, mm, opening) graded by geometry; many fixes pass"
    props = core_props(it.get("schema") or {})
    exp = (it.get("truth") or {}).get("expected")
    fields = list(exp) if isinstance(exp, dict) else list(props)
    p, how = 1.0, []
    for f in fields:
        c, h = field_chance(f, props.get(f, {}))
        if c is None:
            return None, f"n/a: {f} is {h}"
        p *= c
        how.append(h)
    return p, " x ".join(how)


def item_format(it: dict) -> str:
    t = it.get("truth") or {}
    return f"{t.get('question', '?')}:{','.join(sorted(core_props(it.get('schema') or {})))}"


def item_answer(it: dict) -> str | None:
    t = it.get("truth") or {}
    exp = t.get("expected")
    if not isinstance(exp, dict):
        exp = {"answer": t.get("answer")} if "answer" in t else None
    if exp is None:
        return None
    norm = {k: sorted(v, key=str) if isinstance(v, list) and k in SET_FIELDS else v for k, v in exp.items()}
    return json.dumps(norm, sort_keys=True)


def job_baselines(items: list[dict]) -> dict:
    """Chance and majority baseline over the given (base-question) items of one job."""
    chances = [item_chance(it) for it in items]
    vals = [c for c, _ in chances if c is not None]
    hows = Counter(h for _, h in chances)
    chance = sum(vals) / len(vals) if vals and len(vals) == len(items) else None
    out = {"n": len(items), "chance": chance, "chance_how": "; ".join(f"{h} ({c})" for h, c in hows.most_common(4)),
           "majority": None, "majority_answers": []}
    if items and items[0]["job"] in CHECK_JOBS:
        out["majority_note"] = "n/a: exact truth fix is one of many passing fixes"
        return out
    by_fmt: dict[str, Counter] = defaultdict(Counter)
    for it in items:
        a = item_answer(it)
        if a is not None:
            by_fmt[item_format(it)][a] += 1
    hit = 0
    for fmt, c in sorted(by_fmt.items(), key=lambda kv: -sum(kv[1].values())):
        ans, k = c.most_common(1)[0]
        hit += k
        out["majority_answers"].append({"format": fmt, "answer": ans, "count": k, "n": sum(c.values())})
    tot = sum(sum(c.values()) for c in by_fmt.values())
    out["majority"] = hit / tot if tot else None
    return out


# ------------------------------------------------------------------------------------------------ analysis

def job_key(job: str) -> tuple:
    m = re.match(r"J(\d+)", job)
    return (int(m.group(1)) if m else 999, job)


def acc_cell(rs: list[dict]) -> dict:
    n = len(rs)
    k = sum(r["correct"] for r in rs)
    lo, hi = wilson(k, n)
    return {"n": n, "acc": k / n if n else None, "lo": lo if n else None, "hi": hi if n else None}


def analyse(run: Path, n_boot: int = 2000, seed: int = 0) -> dict:
    items_list = read_jsonl(run / "items.jsonl")
    items = {it["id"]: it for it in items_list}
    rows = load_rows(run, items)
    models = list(dict.fromkeys(r["model"] for r in rows))
    jobs = sorted({r["job"] for r in rows}, key=job_key)

    # base questions actually run (any model, any mode) -> their pictures-mode item carries the truth
    pic_item = {base_id(it["id"]): it for it in items_list if it["mode"] == "pictures"}
    run_bases = {r["base_id"] for r in rows}
    base_items = defaultdict(list)
    for b in sorted(run_bases):
        it = pic_item.get(b)
        if it is not None:
            base_items[it["job"]].append(it)

    out = {"run": str(run), "models": models, "jobs": {}, "cells": [], "vision_subset": {}}
    by = defaultdict(list)
    for r in rows:
        by[(r["model"], r["job"], r["mode"])].append(r)

    for job in jobs:
        bl = job_baselines(base_items.get(job, []))
        pooled = acc_cell([r for r in rows if r["job"] == job and r["mode"] == "no_image"])
        ref = bl["chance"] if bl["chance"] is not None else BLIND_FLOOR
        reasons = []
        if pooled["n"] and pooled["lo"] > ref:
            reasons.append(f"no_image CI low {pooled['lo']:.0%} > {'chance' if bl['chance'] is not None else 'floor'}"
                           f" {ref:.0%}")
        if bl["majority"] is not None and bl["majority"] >= MAJORITY_FLAG:
            reasons.append(f"majority baseline {bl['majority']:.0%} >= {MAJORITY_FLAG:.0%}")
        out["jobs"][job] = {**bl, "no_image_pooled": pooled, "flag": bool(reasons), "flag_reasons": reasons}

    for model in models:
        for job in jobs:
            cell = {"model": model, "job": job}
            for mode in MODES:
                cell[mode] = acc_cell(by.get((model, job, mode), []))
            pics = {r["base_id"]: r["correct"] for r in by.get((model, job, "pictures"), [])}
            blind = {r["base_id"]: r["correct"] for r in by.get((model, job, "no_image"), [])}
            diffs = [pics[b] - blind[b] for b in pics if b in blind]
            lo, hi = boot_mean_ci(diffs, n_boot, seed)
            cell["lift"] = {"n": len(diffs), "delta": sum(diffs) / len(diffs) if diffs else None,
                            "lo": lo if diffs else None, "hi": hi if diffs else None}
            ch = out["jobs"][job]["chance"]
            ni = cell["no_image"]
            cell["blind_above_chance"] = bool(ni["n"] and ch is not None and ni["lo"] > ch)
            if any(cell[m]["n"] for m in MODES):
                out["cells"].append(cell)

    keep = [j for j in jobs if not out["jobs"][j]["flag"]]
    out["vision_subset"]["jobs"] = keep
    out["vision_subset"]["models"] = {}
    for model in models:
        out["vision_subset"]["models"][model] = {
            mode: acc_cell([r for r in rows if r["model"] == model and r["job"] in keep and r["mode"] == mode])
            for mode in ("pictures", "no_image")}
    out["unparsed"] = Counter(f"{r['model']}/{r['mode']}" for r in rows if not r["parsed"])
    return out


# ------------------------------------------------------------------------------------------------ markdown

def pct(x) -> str:
    return "–" if x is None else f"{x:.0%}"


def acc_md(c: dict) -> str:
    if not c["n"]:
        return "–"
    return f"{c['acc']:.0%} [{c['lo']:.0%}, {c['hi']:.0%}] n={c['n']}"


def lift_md(c: dict) -> str:
    if not c["n"]:
        return "–"
    return f"{c['delta']:+.0%} [{c['lo']:+.0%}, {c['hi']:+.0%}] n={c['n']}"


def render(res: dict) -> str:
    L = [f"# Guessability audit — `{res['run']}`", "",
         f"Models: {', '.join(res['models'])}. Unparsed / failed replies count as wrong (as in score.py).", "",
         "## 1. Chance and majority baselines per job", "",
         "Chance = mean over base questions of P(uniform random schema-valid answer is right). "
         "Majority = always giving the most common truth answer of each question format within the job.", "",
         "| Job | n questions | Chance | Majority baseline | Most common answer (per format) | Chance basis |",
         "|---|---|---|---|---|---|"]
    for job, j in res["jobs"].items():
        maj = "; ".join(f"`{m['format'].split(':')[0]}` {m['answer']} {m['count']}/{m['n']}"
                        for m in j["majority_answers"][:4]) or j.get("majority_note", "–")
        L.append(f"| {job} | {j['n']} | {pct(j['chance'])} | {pct(j['majority'])} | {maj} | {j['chance_how']} |")

    L += ["", "## 2. Accuracy by mode and vision lift (per model x job)", "",
          "Cells: accuracy [Wilson 95% CI] n. Lift = pictures − no_image, paired on the same base question "
          "[bootstrap 95% CI]. † = this model's no_image CI lower bound is above chance.", "",
          "| Model | Job | pictures | no_image | swapped | pictures_text | Vision lift |",
          "|---|---|---|---|---|---|---|"]
    for c in res["cells"]:
        mark = " †" if c["blind_above_chance"] else ""
        L.append(f"| {c['model']} | {c['job']} | {acc_md(c['pictures'])} | {acc_md(c['no_image'])}{mark} | "
                 f"{acc_md(c['swapped'])} | {acc_md(c['pictures_text'])} | {lift_md(c['lift'])} |")

    L += ["", "## 3. Blind-guessable flag", "",
          f"Flagged if pooled no_image accuracy (all models) has Wilson lower bound > chance, or majority "
          f"baseline ≥ {MAJORITY_FLAG:.0%}. For checker-graded jobs (chance n/a) a {BLIND_FLOOR:.0%} floor stands "
          "in for chance.", "",
          "| Job | Chance | Majority | no_image pooled | Blind-guessable | Why |", "|---|---|---|---|---|---|"]
    for job, j in res["jobs"].items():
        why = "; ".join(j["flag_reasons"]) or ("–" if j["no_image_pooled"]["n"] else "no no_image data: blind check untested")
        L.append(f"| {job} | {pct(j['chance'])} | {pct(j['majority'])} | {acc_md(j['no_image_pooled'])} | "
                 f"{'**YES**' if j['flag'] else 'no'} | {why} |")

    vs = res["vision_subset"]
    L += ["", "## 4. Vision-required subset", "",
          f"Jobs: {', '.join(vs['jobs']) if vs['jobs'] else '(none)'}", "",
          "| Model | pictures on subset | no_image on subset |", "|---|---|---|"]
    for m, d in vs["models"].items():
        L.append(f"| {m} | {acc_md(d['pictures'])} | {acc_md(d['no_image'])} |")
    if res["unparsed"]:
        L += ["", "Unparsed/failed replies: " + ", ".join(f"{k}: {v}" for k, v in sorted(res["unparsed"].items()))]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("--json", dest="json_out", help="write JSON to this path ('-' = print JSON instead of markdown)")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args(argv)
    res = analyse(a.run_dir, a.boot, a.seed)
    if a.json_out == "-":
        print(json.dumps(res, indent=1, default=str))
        return 0
    if a.json_out:
        Path(a.json_out).write_text(json.dumps(res, indent=1, default=str))
    sys.stdout.write(render(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
