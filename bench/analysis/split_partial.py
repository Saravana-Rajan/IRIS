"""Split a merged run into complete vs partial models, and compare each partial model with a reference model
on exactly the same picture questions (paired).

Usage: split_partial.py RUN_DIR COMPLETE_DIR OUT_MD [--ref gemini-4-argon] [--min-pictures 298]

COMPLETE_DIR gets a copy of RUN_DIR's json/jsonl files with only the complete models' rows (scenes are symlinked),
so bench/analysis/leaderboard.py can rank only like-for-like runs. OUT_MD gets the paired table for partial models.
No model calls.
"""
import argparse, json, math, random, shutil
from collections import defaultdict
from pathlib import Path


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 2
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def boot_diff(pairs, iters=2000, seed=0):
    rng = random.Random(seed)
    n = len(pairs)
    ds = sorted(sum(a - b for a, b in (pairs[rng.randrange(n)] for _ in range(n))) / n for _ in range(iters))
    return ds[int(0.025 * iters)], ds[int(0.975 * iters) - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", type=Path)
    ap.add_argument("complete_dir", type=Path)
    ap.add_argument("out_md", type=Path)
    ap.add_argument("--ref", default="gemini-4-argon")
    ap.add_argument("--min-pictures", type=int, default=298)
    a = ap.parse_args()

    rows = [json.loads(l) for l in open(a.run_dir / "item_scores.jsonl")]
    pics = defaultdict(dict)  # model -> base item id -> correct
    for r in rows:
        if r.get("mode") == "pictures":
            pics[r["model"]][r["item_id"]] = bool(r.get("correct"))
    complete = sorted(m for m, d in pics.items() if len(d) >= a.min_pictures)
    partial = sorted(m for m, d in pics.items() if len(d) < a.min_pictures)

    # complete-only copy
    if a.complete_dir.exists():
        shutil.rmtree(a.complete_dir)
    a.complete_dir.mkdir(parents=True)
    for f in a.run_dir.iterdir():
        if f.name == "scenes":
            (a.complete_dir / "scenes").symlink_to(f.resolve())
        elif f.suffix == ".jsonl" and f.name != "items.jsonl":
            with open(a.complete_dir / f.name, "w") as out:
                for l in open(f):
                    try:
                        m = json.loads(l).get("model")
                    except Exception:
                        continue
                    if m is None or m in complete:
                        out.write(l)
        elif f.is_file():
            shutil.copy2(f, a.complete_dir / f.name)
    (a.complete_dir / "cache").mkdir(exist_ok=True)
    for c in (a.run_dir / "cache").glob("*.jsonl"):
        if c.stem in complete:
            shutil.copy2(c, a.complete_dir / "cache" / c.name)

    # paired table: partial model vs ref on the same picture questions
    ref = pics.get(a.ref, {})
    by_cat = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))
    cats = {r["item_id"]: r.get("categories") or [r.get("category")] for r in rows if r.get("mode") == "pictures"}
    lines = [
        f"# Partial Gemini 4 runs, compared with {a.ref} on the same questions",
        "",
        f"These models answered only part of the {a.min_pictures} picture questions before Vertex AI's per-project "
        "token quota for them ran out. Their raw accuracy is not comparable with the complete runs (they answered a "
        f"different, smaller subset), so each one is compared with **{a.ref}** on exactly the questions both answered.",
        "",
        f"| Model | Shared picture questions | Model accuracy [95% Wilson CI] | {a.ref} on the same questions | "
        "Δ (model − ref) [95% bootstrap CI] | Only model right | Only ref right | McNemar p (exact) |",
        "| --- | --: | --: | --: | --: | --: | --: | --: |",
    ]
    for m in partial:
        shared = [i for i in pics[m] if i in ref]
        if not shared:
            continue
        pairs = [(int(pics[m][i]), int(ref[i])) for i in shared]
        n = len(pairs)
        km, kr = sum(p[0] for p in pairs), sum(p[1] for p in pairs)
        b = sum(1 for x, y in pairs if x and not y)
        c = sum(1 for x, y in pairs if y and not x)
        lo, hi = wilson(km, n)
        dlo, dhi = boot_diff(pairs)
        lines.append(f"| **{m}** | {n} | {100*km/n:.1f}% [{100*lo:.0f}–{100*hi:.0f}] | {100*kr/n:.1f}% | "
                     f"{100*(km-kr)/n:+.1f} pts [{100*dlo:+.1f}, {100*dhi:+.1f}] | {b} | {c} | {mcnemar(b, c):.3f} |")
    lines += ["", "A difference is only meaningful when its bootstrap CI excludes 0 and the McNemar p is below 0.05.",
              f"Complete models (ranked in leaderboard.md): {', '.join(complete)}.", ""]
    a.out_md.write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
