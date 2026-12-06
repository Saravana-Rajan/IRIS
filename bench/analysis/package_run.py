"""Package a merged VisionBench run folder for the repo (no model calls, no network).

    server/.venv/bin/python bench/analysis/package_run.py SRC [DEST]

SRC is a run folder such as server/runs/frontier-all. DEST defaults to bench/frontier-run. The script copies the
result files, dedupes the reply caches, leaves out the renders (scenes/) and, when they match the committed sample
run, items.jsonl and render_stats.json. It rewrites report picture links to the sample run's WebP pictures, removes
local paths, and writes DEST/README.md from the data. Every number in the README is computed from the files.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import hashlib
import json
import math
import os
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SAMPLE = REPO / "bench" / "sample-run" / "gemini-3.8-flash-7"
LEADERBOARD = REPO / "bench" / "results" / "leaderboard.json"
MAX_BYTES = 5 * 1024 * 1024
TOP_FILES = ["results.jsonl", "graded.jsonl", "item_scores.jsonl", "scores.csv", "scores.jsonl",
             "integrity.json", "manifest.json", "report.md", "report.html"]
MODES = ["pictures", "no_image", "swapped", "pictures_text"]
QUOTA_NOTE_MODELS = ("gemini-4-neon", "gemini-4-hydrogen", "gemini-4-carbon")
ABS_PATH = re.compile(r"(?:/Users|/home|/private|/tmp|[A-Z]:\\\\)[^\"'\s)<>]*?/(server/[^\"'\s)<>]+)")
PIC = re.compile(r"[^\"'()\s<>]*?scenes/(\d+)/render/([^\"'()\s<>/]+)\.png")


# ---------------------------------------------------------------- helpers

def jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]


def human(n: int) -> str:
    return f"{n / 1024 / 1024:.1f} MB" if n >= 1024 * 1024 else f"{n / 1024:.0f} KB"


def pct(v) -> str:
    return "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{100 * v:.0f}%"


def acc_ci(a: dict | None) -> str:
    if not a or not a.get("n"):
        return "n/a"
    return f"{pct(a['acc'])} [{100 * a['lo']:.0f}, {100 * a['hi']:.0f}] n={a['n']}"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def table(head: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(head) + " |", "|" + "|".join("---" for _ in head) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out


# ---------------------------------------------------------------- checks

def items_identical(src: Path) -> tuple[bool, str]:
    """True when SRC's frozen items/scenes are the sample run's. Returns (identical, plain-English result)."""
    a_items, b_items = src / "items.jsonl", SAMPLE / "items.jsonl"
    a_man, b_man = src / "manifest.json", SAMPLE / "manifest.json"
    if not (a_items.exists() and b_items.exists() and a_man.exists() and b_man.exists()):
        return False, "sample run or source items/manifest missing; items.jsonl copied"
    ma, mb = json.loads(a_man.read_text()), json.loads(b_man.read_text())
    same_hashes = (ma.get("items") == mb.get("items") and ma.get("items_sha256") == mb.get("items_sha256")
                   and ma.get("scenes") == mb.get("scenes") and ma.get("built_at") == mb.get("built_at"))
    n_items = len(ma.get("items") or {})
    n_scenes = len(ma.get("scenes") or {})
    if a_items.read_bytes() == b_items.read_bytes():
        how = "`items.jsonl` is byte-identical to the sample run's"
        ok = same_hashes
    else:
        # The sample run made image paths relative; compare with paths cut to scenes/<seed>/render/<name>.
        def norm(rows):
            for r in rows:
                r["images"] = [re.sub(r"^.*?(scenes/\d+/render/)", r"\1", x) for x in r.get("images") or []]
            return rows
        ra, rb = norm(jsonl(a_items)), norm(jsonl(b_items))
        ok = same_hashes and ra == rb
        how = ("`items.jsonl` differs from the sample run's only in the absolute picture paths of this machine; "
               "with those cut to `scenes/<seed>/render/<name>.png` every line is equal")
    if ok:
        return True, (f"Checked: `manifest.json` here and in the sample run record the same build "
                      f"({ma.get('built_at_iso')}), the same {n_items} per-item SHA-256 digests, the same "
                      f"`items_sha256` and the same {n_scenes} `scene.json` hashes, and {how}. "
                      "So the items and scenes are the sample run's, and `items.jsonl` and `scenes/` are not "
                      "repeated here.")
    return False, "Checked: the manifest item hashes differ from the sample run's, so `items.jsonl` is included."


def model_settings(src: Path) -> dict[str, dict]:
    """model_runs records from SRC and from sibling per-model run folders (runs/m-<model>)."""
    found: dict[str, dict] = {}
    cands = [src / "manifest.json"] + sorted(src.parent.glob("*/manifest.json"))
    for p in cands:
        try:
            runs = json.loads(p.read_text()).get("model_runs") or {}
        except (OSError, ValueError):
            continue
        for label, rec in runs.items():
            old = found.get(label)
            if old is None or (rec.get("run_at") or "") > (old.get("run_at") or ""):
                found[label] = rec
    return found


# ---------------------------------------------------------------- copy

def copy_caches(src: Path, dest: Path, log: list[str]) -> dict[str, list[dict]]:
    caches: dict[str, list[dict]] = {}
    (dest / "cache").mkdir(parents=True, exist_ok=True)
    for p in sorted((src / "cache").glob("*.jsonl")):
        lines = [ln for ln in p.read_text().splitlines() if ln.strip()]
        by_key: dict[str, str] = {}
        for ln in lines:
            r = json.loads(ln)
            by_key[r.get("key") or ln] = ln  # last reply wins
        body = "\n".join(by_key.values()) + "\n"
        if len(body.encode()) > MAX_BYTES:
            log.append(f"skipped cache/{p.name}: {human(len(body.encode()))} is over 5 MB")
            continue
        if len(by_key) == len(lines):
            shutil.copyfile(p, dest / "cache" / p.name)
        else:
            (dest / "cache" / p.name).write_text(body)
            log.append(f"cache/{p.name}: {len(lines) - len(by_key)} duplicate keys removed")
        caches[p.stem] = [json.loads(x) for x in by_key.values()]
    return caches


def rewrite_pics(text: str, dest: Path, stats: collections.Counter, html: bool) -> str:
    rel = Path(os.path.relpath(SAMPLE, dest)).as_posix()

    def target(m: re.Match) -> str | None:
        seed, name = m.group(1), m.group(2)
        return f"{rel}/scenes/{seed}/render/{name}.webp" if (SAMPLE / "scenes" / seed / "render" /
                                                              f"{name}.webp").exists() else None

    if html:
        def img(m: re.Match) -> str:
            tag = m.group(0)
            pm = PIC.search(tag)
            if not pm:
                return tag
            t = target(pm)
            if t:
                stats["linked"] += 1
                return tag.replace(pm.group(0), t)
            stats["dropped"] += 1
            alt = re.search(r'alt="([^"]*)"', tag)
            return f'<span class="missing-pic">{alt.group(1) if alt else pm.group(2) + ".png"}</span>'
        text = re.sub(r"<img\b[^>]*>", img, text)

        def href(m: re.Match) -> str:
            t = target(m)
            stats["linked" if t else "dropped"] += 1
            return t or "#"
        return re.sub(r'(?<=href=")' + PIC.pattern, href, text)

    def md_img(m: re.Match) -> str:
        alt, url = m.group(1), m.group(2)
        pm = PIC.fullmatch(url)
        if not pm:
            return m.group(0)
        t = target(pm)
        if t:
            stats["linked"] += 1
            return f"![{alt}]({t})"
        stats["dropped"] += 1
        return alt
    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", md_img, text)

    def md_link(m: re.Match) -> str:
        label, url = m.group(1), m.group(2)
        pm = PIC.fullmatch(url)
        if not pm:
            return m.group(0)
        t = target(pm)
        stats["linked" if t else "dropped"] += 1
        return f"[{label}]({t})" if t else label
    return re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s]+)\)", md_link, text)


# ---------------------------------------------------------------- README

def headline(models: list[str], dest: Path) -> tuple[list[str], str]:
    rows, src_note = [], ""
    if LEADERBOARD.exists():
        lb = json.loads(LEADERBOARD.read_text())
        M = lb.get("models") or {}
        order = [m for m in lb.get("order") or M if m in M]
        for m in order:
            d = M[m]
            a = d.get("acc") or {}
            rows.append([f"`{m}`"] + [acc_ci(a.get(md)) for md in MODES]
                        + [f"{d.get('ece'):.3f}" if isinstance(d.get("ece"), (int, float)) and not math.isnan(d["ece"]) else "n/a",
                           f"${d['cost_per_correct']:.4f}" if isinstance(d.get("cost_per_correct"), (int, float))
                           and not math.isnan(d["cost_per_correct"]) else "n/a"])
        rel = Path(os.path.relpath(LEADERBOARD, dest)).as_posix()
        src_note = (f"Numbers from [`{rel}`]({rel}) (written by `bench/analysis/leaderboard.py`). "
                    "Cost per correct answer is over pictures items.")
        head = ["Model", "Pictures", "No picture", "Swapped picture", "Pictures + text", "ECE (pictures)",
                "Cost per correct"]
        return table(head, rows), src_note
    sc = jsonl(dest / "scores.jsonl")
    acc = {(r["model"], r["mode"]): r for r in sc if r.get("table") == "accuracy" and r.get("job") == "ALL"}
    cal = {(r["model"], r["mode"]): r for r in sc if r.get("table") == "calibration_summary"}
    sc_models = sorted({m for m, _ in acc}, key=lambda m: -(acc.get((m, "pictures"), {}).get("accuracy") or -1))
    for m in sc_models:
        cells = []
        for md in MODES:
            r = acc.get((m, md))
            cells.append(acc_ci({"n": r["n"], "acc": r["accuracy"], "lo": r["ci_lo"], "hi": r["ci_hi"]}) if r else "n/a")
        c = cal.get((m, "pictures"))
        rows.append([f"`{m}`"] + cells + [f"{c['ece']:.3f}" if c else "n/a"])
    src_note = ("Numbers from `scores.jsonl` (`accuracy` rows with `job: ALL`, `calibration_summary` for ECE); "
                "`bench/results/leaderboard.json` did not exist when this folder was packaged.")
    return table(["Model", "Pictures", "No picture", "Swapped picture", "Pictures + text", "ECE (pictures)"], rows), src_note


def write_readme(src: Path, dest: Path, caches: dict[str, list[dict]], copied: list[str], log: list[str],
                 identical: tuple[bool, str], render_same: bool, pic_stats: dict, ids_files: list[str]) -> None:
    results = jsonl(dest / "results.jsonl")
    manifest = json.loads((dest / "manifest.json").read_text())
    integ = json.loads((dest / "integrity.json").read_text()) if (dest / "integrity.json").exists() else None
    settings = model_settings(src)
    n_items = manifest.get("n_items") or len(manifest.get("items") or {})
    mode_of = {}
    for iid in manifest.get("items") or {}:
        mode_of[iid] = iid.rsplit("-", 1)[-1]
    built_modes = collections.Counter(mode_of.values())

    res_by = collections.defaultdict(list)
    for r in results:
        res_by[r["model"]].append(r)
    models = sorted(set(res_by) | set(caches))
    ids_sets = {f: set((src / f).read_text().split()) for f in ids_files}
    target_ids = set().union(*[ids_sets[f] for f in ids_files if f in ("ids.txt", "ids2.txt")]) if ids_sets else set()

    sample_keys: dict[str, set] = {}
    for p in (SAMPLE / "cache").glob("*.jsonl"):
        sample_keys[p.stem] = {r.get("key") for r in jsonl(p)}

    info = {}
    for m in models:
        cache = caches.get(m, [])
        answered = {r["item_id"] for r in res_by[m]} | {c.get("item_id") for c in cache if c.get("reply") is not None}
        answered.discard(None)
        pics_answered = sum(1 for i in answered if mode_of.get(i) == "pictures")
        metas = collections.Counter((c.get("meta") or {}).get("thinking_level") for c in cache)
        media = collections.Counter((c.get("meta") or {}).get("media_resolution") for c in cache)
        spend = sum(c.get("cost_usd") or 0 for c in cache)
        info[m] = {
            "calls": len(cache), "spend": spend, "graded": len(res_by[m]), "answered": len(answered),
            "pics": pics_answered, "pics_graded": sum(1 for r in res_by[m] if mode_of.get(r["item_id"]) == "pictures"),
            "thinking": ", ".join(str(k) for k in metas) or (settings.get(m) or {}).get("thinking", "n/a"),
            "media": ", ".join(str(k).replace("MEDIA_RESOLUTION_", "") for k in media) or "n/a",
            "location": (settings.get(m) or {}).get("location") or "not recorded",
            "from_sample": len({c.get("key") for c in cache} & sample_keys.get(m, set())),
            "answered_ids": answered,
        }
    full = max((v["answered"] for v in info.values()), default=0)
    for m, v in info.items():
        v["partial"] = (len(v["answered_ids"] & target_ids) < len(target_ids)) if target_ids else v["answered"] < full

    carbon_split = []
    if "gemini-4-carbon" in info:
        for f in ("ids-carbon-us.txt", "ids-carbon-eu.txt"):
            if f in ids_sets:
                region = f.split("-")[-1].split(".")[0]
                carbon_split.append((region, len(ids_sets[f]), len(ids_sets[f] & info["gemini-4-carbon"]["answered_ids"])))
        if carbon_split:
            info["gemini-4-carbon"]["location"] = " + ".join(f"`{r}`" for r, _, _ in carbon_split)

    total_spend = sum(v["spend"] for v in info.values())
    total_calls = sum(v["calls"] for v in info.values())
    partial = [m for m in models if info[m]["partial"]]
    complete = [m for m in models if not info[m]["partial"]]
    sample_rel = Path(os.path.relpath(SAMPLE, dest)).as_posix()
    sample_readme = Path(os.path.relpath(SAMPLE.parent / "README.md", dest)).as_posix()

    L: list[str] = []
    L += [f"# VisionBench frontier run: {len(models)} Gemini models, 7 seeds", ""]
    L += [f"This folder holds the outputs of a real, paid Iris VisionBench run that asked {len(models)} Gemini models "
          f"(Gemini 4 models and older Gemini) the same frozen {n_items:,} items as the "
          f"[sample run]({sample_readme}): the same 7 seeds, the same scenes, the same answer key. It is committed so "
          "you can inspect it without running anything. No result was edited.", ""]
    L += ["| | |", "|---|---|"]
    L += [f"| Models | {', '.join(f'`{m}`' for m in models)} |"]
    L += [f"| Complete | {', '.join(f'`{m}`' for m in complete) or 'none'}: every item in the id lists answered |"]
    if partial:
        L += [f"| Partial | {', '.join(f'`{m}`' for m in partial)}: see the table below |"]
    L += [f"| Items | **{n_items:,}** built ({', '.join(f'{n} `{k}`' for k, n in built_modes.most_common())}); "
          f"{len(target_ids)} asked per model (`ids.txt` and `ids2.txt`) |"]
    L += [f"| Calls and spend | **{total_calls:,}** Gemini calls, **${total_spend:.2f}** in all (sum of `cost_usd` in "
          "`cache/*.jsonl`) |"]
    if integ:
        fails = [c["name"] for c in integ.get("checks", []) if not c.get("ok")]
        L += [f"| Integrity | **{'PASS' if integ.get('ok') else 'FAIL'}** (`integrity.json`)"
              + (f"; warnings: {', '.join(f'`{x}`' for x in fails)}" if fails else "") + " |"]
    odd = [f"`{m}` {v['thinking']}" for m, v in info.items() if v["thinking"] != "google-default"]
    medias = sorted({v["media"] for v in info.values()})
    L += [f"| Settings | Vertex AI, JSON schema output, media resolution {', '.join(medias)}, Google's default thinking "
          "level" + (f" (except {', '.join(odd)})" if odd else "") + " |"]
    L += [f"| Dates | Items built {manifest.get('built_at_iso')}; scored and verified "
          f"{(integ or {}).get('generated_at', 'n/a')} |", ""]

    L += ["## Models", ""]
    rows = []
    for m in models:
        v = info[m]
        rows.append([f"`{m}`", v["location"] or "n/a", v["thinking"], v["media"], f"{v['calls']:,}",
                     f"{v['answered']:,}", f"{v['graded']:,}", f"{v['pics']}", f"${v['spend']:.2f}",
                     "partial" if v["partial"] else "complete"])
    L += table(["Model", "Endpoint", "Thinking", "Media resolution", "Calls", "Items answered", "Items graded",
                "Pictures items answered", "Spend", "Status"], rows)
    L += ["", "*Calls* and *Spend* count every reply in `cache/<model>.jsonl` (after removing duplicate keys). "
          "*Items answered* counts distinct items with a reply in the cache or `results.jsonl`; *Items graded* "
          "counts rows in `results.jsonl`, the rows the report and scores use. *Pictures items answered* is out of "
          f"{built_modes.get('pictures', 0)}."]
    for m in models:
        if info[m]["from_sample"]:
            usd = sum(c.get("cost_usd") or 0 for c in caches.get(m, []) if c.get("key") in sample_keys.get(m, set()))
            L += ["", f"`{m}`: {info[m]['from_sample']} of its cached calls (${usd:.2f}) are the sample run's (same "
                  "cache keys). They were paid for once, for the sample run, and reused here at no new cost; the spend "
                  "above includes them."]
    notes = [m for m in partial if m.startswith(QUOTA_NOTE_MODELS)]
    if notes:
        L += ["", f"**Partial runs.** {', '.join(f'`{m}`' for m in notes)} stopped early: Vertex AI's per-project "
              "token quota for Gemini 4 models ran out, so they answered only part of the items (counts above). Their "
              "accuracies cover fewer items (see *Items graded*), so compare them with the complete models only on "
              "the same items."]
    if carbon_split:
        L += ["", "`gemini-4-carbon` ran on the Vertex AI `us` and `eu` multi-region endpoints (`GOOGLE_CLOUD_LOCATION`), "
              "with the item list split in two: " + "; ".join(
                  f"`ids-carbon-{r}.txt` {n} items, {a} answered" for r, n, a in carbon_split) + "."]
    L += [""]

    head_rows, head_src = headline(models, dest)
    L += ["## Headline: accuracy by mode (95% CI)", ""]
    L += head_rows
    L += ["", head_src + " *Pictures* is the main score. *No picture* and *swapped picture* are controls: a model "
          "that really uses the pictures should drop on them. *Pictures + text* adds the measurements as text.", ""]

    if integ:
        L += ["## Integrity", ""]
        L += [f"`iris-bench verify` result: **{'PASS' if integ.get('ok') else 'FAIL'}** over {integ.get('n_items')} "
              f"items, generated {integ.get('generated_at')}.", ""]
        L += table(["Check", "Result", "Severity", "Summary"],
                   [[f"`{c['name']}`", "pass" if c.get("ok") else "**fail**", c.get("severity", ""),
                     c.get("summary", "").replace("|", "/")] for c in integ.get("checks", [])])
        L += ["", "A failed check whose severity is not `error` does not fail the run; it is reported so you can weigh it.", ""]

    L += ["## Open the report", "",
          "- **`report.html`**: open it in a browser from a clone of the repo (GitHub shows HTML as source). Its "
          f"sample items load their pictures from the sample run (`{sample_rel}/scenes/`).",
          "- **`report.md`**: the same report as Markdown, readable on GitHub, with pictures.", ""]

    L += ["## What each file contains", ""]
    desc = {
        "results.jsonl": "One row per graded item and model: the model's `reply`, `correct`, the checker's `detail`, `latency_s` and `cost_usd`",
        "graded.jsonl": "The same rows after grading by the geometry checker",
        "item_scores.jsonl": "One flat row per graded item and model: answer and reference answer, confidence, reasons, error type, category and scene knobs",
        "scores.jsonl": "Tidy score rows for every model: accuracy per job, mode and category with 95% CIs, controls, calibration, confidently wrong, error taxonomy, cost and slices",
        "scores.csv": "The same score rows as CSV",
        "integrity.json": "The `iris-bench verify` result: the checks, their details and any offending items",
        "manifest.json": "The answer key frozen at build time (a SHA-256 per item, scene hashes, truth-code hashes) and `model_runs`",
        "report.md": "The report as Markdown",
        "report.html": "The report as self-contained HTML",
    }
    frows = [[f"`{f}`", desc.get(f, "")] for f in copied if not f.startswith("cache/") and not f.startswith("ids")]
    for f in copied:
        if f.startswith("cache/"):
            m = Path(f).stem
            frows.append([f"`{f}`", f"The raw reply cache: {info.get(m, {}).get('calls', 0)} `{m}` replies, each with model "
                                    "version, finish reason, thinking level, media resolution, token counts and cost"])
    for f in ids_files:
        modes = collections.Counter(mode_of.get(i, "?") for i in ids_sets[f])
        frows.append([f"`{f}`", f"{len(ids_sets[f])} item ids ({', '.join(f'{n} `{k}`' for k, n in modes.most_common())}), "
                                "one per line, passed to `iris-bench run --ids`"])
    L += table(["File", "Contents"], frows)
    L += [""]

    L += ["## What was changed from the raw run folder", "",
          "Nothing in the results was edited. To publish the folder we made only these changes, all mechanical "
          "(by `bench/analysis/package_run.py`):", ""]
    steps = []
    if identical[0]:
        steps.append("**Items and scenes left out, because they are the sample run's.** " + identical[1]
                     + f" Use [`{sample_rel}/items.jsonl`]({sample_rel}/items.jsonl) and "
                       f"[`{sample_rel}/scenes/`]({sample_rel}/scenes/).")
    else:
        steps.append(identical[1])
    if render_same:
        steps.append("**`render_stats.json` left out**: it is byte-identical to the sample run's.")
    steps.append(f"**Pictures not copied.** The report picture links now point to the sample run's WebP pictures "
                 f"(`{sample_rel}/scenes/<seed>/render/<name>.webp`): {pic_stats.get('linked', 0)} links rewritten. "
                 f"{pic_stats.get('dropped', 0)} pictures that the sample run does not hold were removed, keeping "
                 "their names as text. `iris-bench render` makes every picture again from the scenes.")
    steps.append("**Local paths removed.** Absolute paths on the machine that made the run became repo-relative "
                 "(the module paths in `integrity.json`, now `server/iris_bench/<module>.py`). The manifest digests "
                 "do not cover these paths.")
    steps.append("**Caches deduplicated** by cache key (the last reply wins). "
                 + ("; ".join(x for x in log if x.startswith("cache/")) or "No duplicates were found, so they are byte for byte as written.")
                 + " Files over 5 MB are left out: "
                 + ("; ".join(x for x in log if x.startswith("skipped")) or "none were.") )
    L += [f"{i}. {s}" for i, s in enumerate(steps, 1)]
    L += ["", "Every other file is byte for byte as the run wrote it.", ""]

    L += ["## Check it yourself, free and offline", "",
          "From the repo root, after the [setup](../../README.md#run-locally). Put the sample run's items and scenes "
          "next to these results in a scratch copy (the commands rewrite files in the folder they are given):", "",
          "```bash", "REPO=$(pwd)",
          f"cp -R bench/sample-run/gemini-3.8-flash-7 /tmp/frontier-run",
          f"cp bench/frontier-run/*.jsonl bench/frontier-run/*.json /tmp/frontier-run/",
          f"cp bench/frontier-run/cache/*.jsonl /tmp/frontier-run/cache/ && cd /tmp/frontier-run",
          "uv run --project \"$REPO/server\" iris-bench score  --out .                # regrades every model's saved replies",
          "uv run --project \"$REPO/server\" iris-bench verify --out . --sample 400   # integrity checks",
          "```", "",
          "No model is called: `score` regrades the saved replies with the geometry checker and `verify` re-derives "
          "reference answers from `scene.json`.", ""]

    L += ["## Reproduce it", "",
          "All commands run from `server/`, with Vertex AI set up in the root `.env`. Every model ran in its own copy "
          "of one frozen build (`runs/frontier-7`, the sample run's items and scenes) and the folders were merged "
          "into one for scoring. The id lists are in this folder; copy them to `runs/frontier-7/`.", "",
          "```bash",
          "# one copy of the frozen build per model, then the pictures, pictures + text and swapped items",
          "cp -R runs/frontier-7 runs/m-gemini-4-argon",
          "uv run iris-bench run --out runs/m-gemini-4-argon --model gemini-4-argon --ids runs/frontier-7/ids.txt  --max-usd 10 --concurrency 8",
          "# then the remaining no-picture controls (ids2.txt includes ids.txt; cached replies are free)",
          "uv run iris-bench run --out runs/m-gemini-4-argon --model gemini-4-argon --ids runs/frontier-7/ids2.txt --max-usd 4  --concurrency 8",
          "# gemini-4-carbon, split across two endpoints",
          "GOOGLE_CLOUD_LOCATION=us uv run iris-bench run --out runs/m-gemini-4-carbon    --model gemini-4-carbon --ids runs/frontier-7/ids-carbon-us.txt --max-usd 4",
          "GOOGLE_CLOUD_LOCATION=eu uv run iris-bench run --out runs/m-gemini-4-carbon-eu --model gemini-4-carbon --ids runs/frontier-7/ids-carbon-eu.txt --max-usd 4",
          "# merge results.jsonl rows and cache/*.jsonl of the m-* folders into runs/frontier-all, then",
          "uv run iris-bench score  --out runs/frontier-all",
          "uv run iris-bench verify --out runs/frontier-all --sample 100",
          "uv run iris-bench report --out runs/frontier-all",
          "cd .. && server/.venv/bin/python bench/analysis/package_run.py server/runs/frontier-all bench/frontier-run",
          "```", "",
          "Swap the model name for the others (`--thinking default` is the default; Flash-Lite runs at LOW). "
          "`--max-usd` stops new calls once the run's new spend reaches it. Replies are cached, so a rerun of the "
          "same items is free. Every stage and flag: [bench/README.md](../README.md).", ""]
    (dest / "README.md").write_text("\n".join(L))


# ---------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("src", type=Path)
    ap.add_argument("dest", type=Path, nargs="?", default=REPO / "bench" / "frontier-run")
    a = ap.parse_args(argv)
    src, dest = a.src.resolve(), a.dest.resolve()
    if not (src / "results.jsonl").exists():
        sys.exit(f"{src}: no results.jsonl")
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    log: list[str] = []
    copied: list[str] = []
    pic_stats: collections.Counter = collections.Counter()
    for f in TOP_FILES:
        p = src / f
        if not p.exists():
            log.append(f"missing {f}")
            continue
        if p.stat().st_size > MAX_BYTES:
            log.append(f"skipped {f}: {human(p.stat().st_size)} is over 5 MB")
            continue
        if f in ("report.md", "report.html"):
            (dest / f).write_text(rewrite_pics(p.read_text(), dest, pic_stats, html=f.endswith(".html")))
        elif f == "integrity.json":
            (dest / f).write_text(ABS_PATH.sub(r"\1", p.read_text()))
        else:
            shutil.copyfile(p, dest / f)
        copied.append(f)

    identical = items_identical(src)
    if not identical[0] and (src / "items.jsonl").exists():
        txt = re.sub(r'"[^"]*?(scenes/\d+/render/[^"]+)"', r'"\1"', (src / "items.jsonl").read_text())
        (dest / "items.jsonl").write_text(txt)
        copied.append("items.jsonl")
    render_same = (src / "render_stats.json").exists() and (SAMPLE / "render_stats.json").exists() and \
        sha(src / "render_stats.json") == sha(SAMPLE / "render_stats.json")
    if not render_same and (src / "render_stats.json").exists():
        shutil.copyfile(src / "render_stats.json", dest / "render_stats.json")
        copied.append("render_stats.json")

    caches = copy_caches(src, dest, log)
    copied += [f"cache/{m}.jsonl" for m in caches]
    ids_files = sorted(p.name for p in src.glob("ids*.txt"))
    for f in ids_files:
        shutil.copyfile(src / f, dest / f)

    write_readme(src, dest, caches, copied, log, identical, render_same, pic_stats, ids_files)

    leftovers = [str(p.relative_to(dest)) for p in dest.rglob("*") if p.is_file()
                 and re.search(r"/Users/|/home/", p.read_text(errors="ignore"))]
    sizes = sorted(((p.stat().st_size, str(p.relative_to(dest))) for p in dest.rglob("*") if p.is_file()), reverse=True)
    total = sum(s for s, _ in sizes)
    for s, f in sizes:
        print(f"{human(s):>9}  {f}")
    print(f"total {human(total)} in {len(sizes)} files -> {dest}")
    print(f"pictures: {pic_stats['linked']} links to sample-run WebP, {pic_stats['dropped']} dropped")
    print(f"items: {'identical to sample run, not copied' if identical[0] else 'copied'}")
    for x in log:
        print("note:", x)
    if leftovers:
        print("WARNING absolute paths remain in:", ", ".join(leftovers))
    if total > 12 * 1024 * 1024:
        print("WARNING total over 12 MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
