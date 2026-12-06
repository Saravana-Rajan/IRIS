"""Mutation testing for Iris VisionBench: prove the grader and the integrity checks catch deliberately broken answers
and deliberately broken answer keys. No model calls; geometry and the frozen run only.

    python bench/analysis/mutation_check.py [RUN_DIR] [--out bench/results/mutation.md] [--limit N]

RUN_DIR defaults to server/runs/frontier-7 (else bench/sample-run/gemini-3.8-flash-7). For every pictures item:

1. Oracle     the reference reply (runner.expected_reply) is graded by the real pipeline grader
              (runner.grade with score.make_check, which runs checker.check_fix for J3) and must be correct.
2. Mutants    deliberately wrong replies per job (wrong letter / option, flipped yes-no, a set with one answer added
              or removed, an order with two entries swapped, an off-schema value; for J3 fix moves: too small to clear
              the clash, no move, a wrong direction, a move into a neighbouring element, the wrong element, the
              wrong opening). Each must be graded wrong ("killed"). A J3 mutant the grader accepts is checked again
              by an independent re-implementation of the fix rules on raw geometry (geom.distance / moved /
              passes_through): if that also says the move is a valid fix it is an "equivalent mutant" (a different
              fix that genuinely works, correctly accepted), else a "survivor" (a grader bug).
3. Key tamper a copy of the run (items.jsonl, manifest.json, scene.json and views.json files) is tampered with one
              change at a time and integrity.check_run must fail; the untampered copy must pass.
4. FakeModel  p=1.0 must score ~100%, p=0.0 near the chance level of the schemas.
"""
from __future__ import annotations

import argparse
import itertools
import json
import shutil
import sys
import tempfile
import time
from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "server"))

from iris_bench import geom, integrity, runner, score  # noqa: E402
from iris_bench.jobs import reply_to_fix  # noqa: E402
from iris_bench.spec import Fix, Item, Scene  # noqa: E402

JOBS = ("J1_sort", "J2_who_moves", "J3_fix", "J4_opening", "J5_review", "J6_new_clash", "J7_pick_valid",
        "J8_spatial", "J9_relation")
META = ("confidence", "reason")
DIRS = ("up", "down", "north", "south", "east", "west")
OPPOSITE = {"up": "down", "down": "up", "north": "south", "south": "north", "east": "west", "west": "east"}
DEFAULT_RUNS = (ROOT / "server/runs/frontier-7", ROOT / "bench/sample-run/gemini-3.8-flash-7")


# ---------------------------------------------------------------- loading

def load_items(run_dir: Path, mode: str = "pictures") -> list[Item]:
    items = score.read_items(Path(run_dir) / "items.jsonl")
    return [it for it in items if mode is None or it.mode == mode]


class Scenes:
    def __init__(self, run_dir: Path):
        self.dir = Path(run_dir) / "scenes"
        self.cache: dict = {}

    def __call__(self, seed) -> Scene | None:
        if seed not in self.cache:
            p = self.dir / str(seed) / "scene.json"
            self.cache[seed] = Scene.load(p) if p.exists() else None
        return self.cache[seed]


# ---------------------------------------------------------------- answer mutants

def _with_meta(item: Item, core: dict) -> dict:
    props = item.schema.get("properties", {})
    out = dict(core)
    if "confidence" in props:
        out["confidence"] = 1.0
    if "reason" in props:
        out["reason"] = "mutant"
    return out


def _enum_of(item: Item, field: str) -> list:
    s = item.schema.get("properties", {}).get(field, {})
    if "enum" in s:
        return [v for v in s["enum"] if v is not None]
    it = s.get("items", {})
    if "enum" in it:
        return list(it["enum"])
    if it.get("type") == "integer" and "minimum" in it and "maximum" in it:
        return list(range(it["minimum"], it["maximum"] + 1))
    return []


def categorical_mutants(item: Item) -> list[tuple[str, dict]]:
    """(operator, reply) mutants of a non-J3 item's reference answer; each is wrong by construction."""
    exp = item.truth["expected"]
    out: list[tuple[str, dict]] = []
    for field, want in exp.items():
        if isinstance(want, bool):
            out.append(("flip_bool", {**exp, field: not want}))
        elif isinstance(want, str):
            for v in _enum_of(item, field):
                if str(v).upper() != want.upper():
                    out.append(("wrong_option", {**exp, field: v}))
            out.append(("off_schema", {**exp, field: "ZZ"}))
        elif isinstance(want, list) and field in runner.SET_FIELDS:
            pool = _enum_of(item, field)
            have = {str(x).upper() for x in want}
            for v in pool:
                if str(v).upper() not in have:
                    out.append(("subset_add_one", {**exp, field: sorted(want + [v], key=str)}))
            for v in want:
                out.append(("subset_remove_one", {**exp, field: [x for x in want if x != v]}))
        elif isinstance(want, list):
            for i, j in itertools.combinations(range(len(want)), 2):
                w = list(want)
                w[i], w[j] = w[j], w[i]
                out.append(("order_swap_two", {**exp, field: w}))
    return [(op, _with_meta(item, r)) for op, r in out]


# ---------------------------------------------------------------- J3: fix-move mutants and the independent judge

def _ignored(scene: Scene, mover) -> set[str]:
    ign = {mover.id} | {e.id for e in scene.elements if e.kind == "bracket" and e.supports == mover.id}
    if mover.kind == "bracket" and mover.supports:
        ign.add(mover.supports)
    return ign


def independent_fix_ok(scene: Scene, fix: Fix) -> tuple[bool, str]:
    """The fix rules re-implemented on raw geometry (not via checker.check_fix): the mover is a non-structure,
    unlocked element moving only in allowed directions; after the move it is at least clearance_m from every other
    element (its own brackets excepted), which also means its planted clash is gone; a named opening is passed."""
    try:
        mover = scene.element(fix.element)
    except StopIteration:
        return False, "unknown element"
    if mover.role == "structure" or mover.locked:
        return False, "mover is structure or locked"
    dirs = [d for v, p, n in ((fix.dx, "east", "west"), (fix.dy, "north", "south"), (fix.dz, "up", "down"))
            for d in ([p] if v > 1e-9 else [n] if v < -1e-9 else [])]
    if mover.allowed_moves and any(d not in mover.allowed_moves for d in dirs):
        return False, "direction not allowed"
    if not any(p.kind == "real" and mover.id in (p.a, p.b) for p in scene.planted):
        return False, "mover has no planted clash"
    after = geom.moved(mover, fix)
    ign = _ignored(scene, mover)
    worst = min((geom.distance(after, e), e.id) for e in scene.elements if e.id not in ign)
    if worst[0] < scene.clearance_m - 1e-9:
        return False, f"{worst[1]} at {worst[0] * 1000:.0f} mm"
    if fix.via_opening:
        hit = any(o.id == fix.via_opening and geom.passes_through(after, e, o)
                  for e in scene.elements if e.id != mover.id for o in e.openings)
        if not hit:
            return False, "not through the named opening"
    return True, f"clear by {worst[0] * 1000:.0f} mm"


def _min_pass_mm(scene: Scene, item: Item) -> float | None:
    g = score.good_fix(item)
    mp = score.min_passing_distance(scene, g) if g is not None else None
    return None if mp is None else mp * 1000


def _into_neighbour(scene: Scene, item: Item, exp: dict) -> dict | None:
    """A reply moving the mover straight into a neighbouring element (overlap after the move), found by trying
    each other element and axis direction with the move that centres the mover on it."""
    letters = item.truth["letters"]
    rev = {v: k for k, v in letters.items()}
    mover = scene.element(letters[exp["element"]])
    ign = _ignored(scene, mover)
    partners = {p.b if p.a == mover.id else p.a for p in scene.planted if mover.id in (p.a, p.b)}
    lo, hi = geom.bbox(mover)
    c = [(lo[k] + hi[k]) / 2 for k in range(3)]
    best = None
    for e in scene.elements:
        if e.id in ign or e.id in partners or e.id not in rev:
            continue
        elo, ehi = geom.bbox(e)
        ec = [(elo[k] + ehi[k]) / 2 for k in range(3)]
        for k, (pos, neg) in enumerate((("east", "west"), ("north", "south"), ("up", "down"))):
            d_mm = round(abs(ec[k] - c[k]) * 1000)
            if d_mm < 1 or d_mm > 5000:
                continue
            direction = pos if ec[k] > c[k] else neg
            reply = {"element": exp["element"], "direction": direction, "distance_mm": d_mm, "via_opening": None}
            fix = reply_to_fix(item, reply)
            if geom.distance(geom.moved(mover, fix), e) < 0 and (best is None or d_mm < best[0]):
                best = (d_mm, reply, e.id)
    if best is None:
        return None
    return {**best[1], "_into": f"{best[2]} [{rev[best[2]]}]"}


def j3_mutants(item: Item, scene: Scene) -> list[tuple[str, dict]]:
    exp = dict(item.truth["expected"])
    out: list[tuple[str, dict]] = []
    mp = _min_pass_mm(scene, item)
    if mp is not None and mp >= 2:
        out.append(("too_small_half", {**exp, "distance_mm": int(mp // 2)}))
        out.append(("too_small_just_short", {**exp, "distance_mm": max(0, int(mp) - 2)}))
    else:
        out.append(("too_small_half", {**exp, "distance_mm": int(exp["distance_mm"]) // 2}))
    out.append(("no_move", {**exp, "distance_mm": 0}))
    out.append(("wrong_direction_opposite", {**exp, "direction": OPPOSITE[exp["direction"]], "via_opening": None}))
    for d in DIRS:
        if d not in (exp["direction"], OPPOSITE[exp["direction"]]):
            out.append(("wrong_direction_sideways", {**exp, "direction": d, "via_opening": None}))
    nb = _into_neighbour(scene, item, exp)
    if nb is not None:
        out.append(("into_neighbour", nb))
    other = [v for v in _enum_of(item, "element") if v != exp["element"]]
    for v in other:
        out.append(("wrong_element", {**exp, "element": v}))
    if exp.get("via_opening"):
        for v in _enum_of(item, "via_opening"):
            if v != exp["via_opening"]:
                out.append(("wrong_opening", {**exp, "via_opening": v}))
    return [(op, _with_meta(item, {k: v for k, v in r.items() if not k.startswith("_")}) | (
        {"_into": r["_into"]} if "_into" in r else {})) for op, r in out]


# ---------------------------------------------------------------- 1 + 2: oracle and mutants

def mutation_run(items: list[Item], run_dir: Path) -> dict:
    scenes = Scenes(run_dir)
    check = score.make_check(Path(run_dir) / "scenes")
    oracle = Counter()
    oracle_fail: list[dict] = []
    per_job: dict[str, Counter] = defaultdict(Counter)
    per_op: dict[tuple, Counter] = defaultdict(Counter)
    survivors: list[dict] = []
    equivalents: list[dict] = []
    for it in items:
        good = runner.expected_reply(it)
        ok, d = runner.grade(it, good, check)
        oracle[(it.job, ok is True)] += 1
        if ok is not True:
            oracle_fail.append({"id": it.id, "job": it.job, "detail": str(d)[:300]})
        if it.job == "J3_fix":
            muts = j3_mutants(it, scenes(it.seed))
        else:
            muts = categorical_mutants(it)
        for op, reply in muts:
            into = reply.pop("_into", None)
            ok, d = runner.grade(it, reply, check)
            per_job[it.job]["mutants"] += 1
            per_op[(it.job, op)]["mutants"] += 1
            if ok is not True:
                per_job[it.job]["killed"] += 1
                per_op[(it.job, op)]["killed"] += 1
                continue
            core = {k: v for k, v in reply.items() if k not in META}
            row = {"id": it.id, "job": it.job, "op": op, "reply": core, "expected": it.truth.get("expected")}
            if into:
                row["into"] = into
            if it.job == "J3_fix":
                fix = reply_to_fix(it, reply)
                indep, why = independent_fix_ok(scenes(it.seed), fix)
                row["independent"] = why
                row["checker"] = score.letterize(str(d.get("reason", "")), it)
                if indep:
                    per_job[it.job]["equivalent"] += 1
                    per_op[(it.job, op)]["equivalent"] += 1
                    equivalents.append(row)
                    continue
            per_job[it.job]["survived"] += 1
            per_op[(it.job, op)]["survived"] += 1
            survivors.append(row)
    return {"oracle": oracle, "oracle_fail": oracle_fail, "per_job": per_job, "per_op": per_op,
            "survivors": survivors, "equivalents": equivalents}


# ---------------------------------------------------------------- 3: key / integrity tampering

def copy_run(src: Path, dst: Path) -> Path:
    """The parts of a run the integrity check reads (no PNGs): items.jsonl (image paths re-pointed at the copy, so
    letters_shown runs), manifest.json, scenes/*/scene.json and views.json."""
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src / "manifest.json", dst / "manifest.json")
    for sd in sorted((src / "scenes").iterdir()):
        if not sd.is_dir():
            continue
        (dst / "scenes" / sd.name / "render").mkdir(parents=True, exist_ok=True)
        for name in ("scene.json", "views.json", "render/views.json"):
            if (sd / name).exists():
                shutil.copy2(sd / name, dst / "scenes" / sd.name / name)
    lines = []
    for line in (src / "items.jsonl").read_text().splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        d["images"] = [str(dst / "scenes" / str(d["seed"]) / "render" / Path(p).name) for p in d.get("images", [])]
        lines.append(json.dumps(d))
    (dst / "items.jsonl").write_text("\n".join(lines) + "\n")
    return dst


def _rewrite_items(run: Path, fn) -> str:
    rows = [json.loads(x) for x in (run / "items.jsonl").read_text().splitlines() if x.strip()]
    what = fn(rows)
    (run / "items.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
    return what


def _tamper_truth(run: Path) -> str:
    def fn(rows):
        for r in rows:
            if r["mode"] == "pictures" and r["job"] == "J5_review":
                old = r["truth"]["expected"]["resolved"]
                for k in ("resolved", "answer", "resolves_original"):
                    if k in r["truth"]:
                        r["truth"][k] = not old
                r["truth"]["expected"]["resolved"] = not old
                return f"{r['id']}: expected resolved {old} -> {not old}"
    return _rewrite_items(run, fn)


def _tamper_scene(run: Path) -> str:
    p = sorted((run / "scenes").glob("*/scene.json"), key=lambda q: int(q.parent.name))[0]
    d = json.loads(p.read_text())
    el = next(e for e in d["elements"] if e.get("min"))
    old = el["min"][2]
    el["min"][2] = round(old + 0.05, 6)
    el["max"][2] = round(el["max"][2] + 0.05, 6)
    p.write_text(json.dumps(d, indent=1))
    return f"seed {p.parent.name} {el['id']}: z raised 50 mm ({old} -> {el['min'][2]})"


def _tamper_prompt(run: Path) -> str:
    def fn(rows):
        for r in rows:
            if r["mode"] == "pictures":
                r["prompt"] = r["prompt"].replace("Answer with JSON only.",
                                                  "The overlap is 265 mm. Answer with JSON only.")
                return f"{r['id']}: added 'The overlap is 265 mm.'"
    return _rewrite_items(run, fn)


def _label_files(run: Path) -> list[Path]:
    sd = sorted((d for d in (run / "scenes").iterdir() if d.is_dir()), key=lambda q: int(q.name))[0]
    return [p for p in (sd / "views.json", sd / "render" / "views.json") if p.exists()]


def _tamper_label_one(run: Path) -> str:
    """One picture of a pair relabelled; the pair's other pictures keep the right labels."""
    vp = _label_files(run)[0]
    views = json.loads(vp.read_text())
    lab = views[0]["labels"]
    a, b = list(lab)[:2]
    lab[a], lab[b] = lab[b], lab[a]
    vp.write_text(json.dumps(views, indent=1))
    return f"seed {vp.parent.name} {views[0]['image']}: labels of {a} and {b} swapped in this one picture"


def _tamper_label_all(run: Path) -> str:
    """The two pair letters swapped in every picture that shows both."""
    files = _label_files(run)
    a, b = list(json.loads(files[0].read_text())[0]["labels"])[:2]
    n = 0
    for vp in files:
        views = json.loads(vp.read_text())
        for v in views:
            lab = v.get("labels") or {}
            if a in lab and b in lab:
                lab[a], lab[b] = lab[b], lab[a]
                n += 1
        vp.write_text(json.dumps(views, indent=1))
    return f"seed {files[0].parent.name}: labels of {a} and {b} swapped in all {n} pictures showing both"


def _tamper_results(run: Path) -> str:
    rows = [json.loads(x) for x in (run / "items.jsonl").read_text().splitlines() if x.strip()]
    r = rows[0]
    (run / "results.jsonl").write_text(json.dumps({"item_id": r["id"], "reply": {"answer": "a"},
                                                   "truth": r["truth"]}) + "\n")
    return f"results.jsonl row for {r['id']} carries a 'truth' key"


TAMPERS = (("none (untampered copy)", None, "pass"),
           ("(a) flip one truth answer in items.jsonl", _tamper_truth, "fail"),
           ("(b) move one scene.json coordinate", _tamper_scene, "fail"),
           ("(c) insert a measurement into a pictures prompt", _tamper_prompt, "fail"),
           ("(d1) swap two labels in ONE picture of a pair", _tamper_label_one, "fail"),
           ("(d2) swap two labels in EVERY picture of a pair", _tamper_label_all, "fail"),
           ("(e) results row carrying the answer key", _tamper_results, "fail"))


def _rederive_hits(run: Path, what: str) -> str:
    """Defence in depth: re-derive every pictures item of the tampered seed / item from geometry."""
    items = load_items(run)
    scenes = Scenes(run)
    target = what.split(":")[0]
    if target.startswith("seed "):
        seed = target.split()[1]
        pool = [it for it in items if str(it.seed) == seed]
    else:
        pool = [it for it in items if it.id == target]
    res = Counter(integrity.rederive(it, scenes(it.seed))["status"] for it in pool)
    return f"{res['mismatch']} mismatch / {sum(res.values())} re-derived"


def tamper_run(src: Path) -> list[dict]:
    rows = []
    for name, fn, want in TAMPERS:
        with tempfile.TemporaryDirectory(prefix="iris-mut-") as tmp:
            run = copy_run(src, Path(tmp) / "run")
            what = fn(run) if fn else "-"
            rep = integrity.check_run(run, write=False)
            failed = [c["name"] for c in rep["checks"] if not c["ok"] and c["severity"] == "error"]
            got = "pass" if rep["ok"] else "fail"
            extra = _rederive_hits(run, what) if fn in (_tamper_truth, _tamper_scene) else ""
            rows.append({"tamper": name, "what": what, "expected": want, "got": got, "failed_checks": failed,
                         "caught": got == want, "rederive": extra,
                         "summaries": {c["name"]: c["summary"] for c in rep["checks"]
                                       if c["name"] in failed}})
    return rows


# ---------------------------------------------------------------- 4: FakeModel sanity

def fake_run(items: list[Item], run_dir: Path) -> list[dict]:
    check = score.make_check(Path(run_dir) / "scenes")
    chance = [c for c in (integrity._chance(it.schema) for it in items if it.job != "J3_fix") if c is not None]
    out = []
    for p in (1.0, 0.0):
        fm = runner.FakeModel(p=p)
        ok = Counter()
        for it in items:
            c, _ = runner.grade(it, fm.answer(it), check)
            ok[c is True] += 1
        out.append({"p": p, "n": len(items), "correct": ok[True], "acc": ok[True] / max(1, len(items)),
                    "chance": sum(chance) / max(1, len(chance))})
    return out


# ---------------------------------------------------------------- report

def _pct(a, b) -> str:
    return f"{100 * a / b:.1f}%" if b else "n/a"


def report(run_dir: Path, items: list[Item], mut: dict, tam: list[dict], fake: list[dict], secs: float) -> str:
    L = ["# Mutation testing: Iris VisionBench grader and integrity checks", "",
         f"Run: `{run_dir.relative_to(ROOT) if run_dir.is_relative_to(ROOT) else run_dir}`, "
         f"{len(items)} pictures items. Generated by `bench/analysis/mutation_check.py` in {secs:.1f} s, no model "
         "calls. The grader under test is the production one: `runner.grade` with `score.make_check` "
         "(J3 graded by `checker.check_fix` on the scene geometry, every other job against the frozen reference).", ""]
    # 1. oracle
    o = mut["oracle"]
    n_ok = sum(v for (j, ok), v in o.items() if ok)
    L += ["## 1. Oracle: the reference answer grades correct", "",
          f"**{n_ok}/{len(items)} ({_pct(n_ok, len(items))})** reference replies graded correct.", "",
          "| Job | Items | Oracle correct |", "|---|---:|---:|"]
    for j in JOBS:
        t, c = o[(j, True)] + o[(j, False)], o[(j, True)]
        if t:
            L.append(f"| {j} | {t} | {c} ({_pct(c, t)}) |")
    if mut["oracle_fail"]:
        L += ["", "Oracle failures (findings):", ""] + [f"- `{f['id']}`: {f['detail']}" for f in mut["oracle_fail"]]
    # 2. mutants
    pj = mut["per_job"]
    tot = Counter()
    for c in pj.values():
        tot.update(c)
    L += ["", "## 2. Answer mutants: deliberately wrong replies must grade wrong", "",
          "Kill rate = killed / (mutants - equivalent). An equivalent mutant is a J3 move that differs from the "
          "reference fix but is independently re-verified on raw geometry as a valid fix (clears every element by "
          "the scene clearance, not structure/locked, direction allowed): the grader is right to accept it.", "",
          "| Job | Mutants | Killed | Equivalent | Survived | Kill rate |", "|---|---:|---:|---:|---:|---:|"]
    for j in JOBS:
        c = pj.get(j)
        if c:
            L.append(f"| {j} | {c['mutants']} | {c['killed']} | {c['equivalent']} | {c['survived']} | "
                     f"{_pct(c['killed'], c['mutants'] - c['equivalent'])} |")
    L.append(f"| **All** | **{tot['mutants']}** | **{tot['killed']}** | **{tot['equivalent']}** | "
             f"**{tot['survived']}** | **{_pct(tot['killed'], tot['mutants'] - tot['equivalent'])}** |")
    L += ["", "By mutation operator:", "", "| Job | Operator | Mutants | Killed | Equivalent | Survived |",
          "|---|---|---:|---:|---:|---:|"]
    for (j, op), c in sorted(mut["per_op"].items()):
        L.append(f"| {j} | {op} | {c['mutants']} | {c['killed']} | {c['equivalent']} | {c['survived']} |")
    L += ["", "### Surviving mutants", ""]
    if mut["survivors"]:
        for s in mut["survivors"]:
            L.append(f"- `{s['id']}` {s['op']}: reply {json.dumps(s['reply'])} vs reference "
                     f"{json.dumps(s['expected'])}" + (f"; independent check: {s['independent']}"
                                                       if "independent" in s else ""))
    else:
        L.append("None: every non-equivalent mutant was graded wrong.")
    L += ["", "### Equivalent mutants (a different fix that also works)", ""]
    if mut["equivalents"]:
        by = Counter(e["op"] for e in mut["equivalents"])
        L.append("These J3 replies differ from the reference move yet pass both the checker and the independent "
                 "geometry re-check, so accepting them is correct behaviour (J3 asks for *a* working fix, not *the* "
                 f"reference fix). By operator: {', '.join(f'{k} {v}' for k, v in by.most_common())}. Direction "
                 "mutants drop the reference's opening (a move the other way cannot pass through it), so geometry "
                 "alone decides them: going under the beam by the same distance can clear everything too.")
        L.append("")
        for e in mut["equivalents"][:25]:
            L.append(f"- `{e['id']}` {e['op']}: {e['reply']['element']} {e['reply']['direction']} "
                     f"{e['reply']['distance_mm']} mm (reference {e['expected']['element']} "
                     f"{e['expected']['direction']} {e['expected']['distance_mm']} mm"
                     f"{' via ' + e['expected']['via_opening'] if e['expected'].get('via_opening') else ''}); "
                     f"independent: {e['independent']}")
        if len(mut["equivalents"]) > 25:
            L.append(f"- ... {len(mut['equivalents']) - 25} more")
    else:
        L.append("None.")
    # 3. integrity
    L += ["", "## 3. Key / integrity mutants: a tampered answer key must fail `iris-bench verify`", "",
          "Each row tampers a fresh copy of the run once and runs `integrity.check_run` (the code behind "
          "`iris-bench verify`).", "",
          "| Tamper | What changed | Expected | Verify result | Failed checks | Caught | Geometry re-derivation |",
          "|---|---|---|---|---|---|---|"]
    for r in tam:
        L.append(f"| {r['tamper']} | {r['what']} | {r['expected'].upper()} | {r['got'].upper()} | "
                 f"{', '.join(r['failed_checks']) or '-'} | {'yes' if r['caught'] else '**NO**'} | "
                 f"{r['rederive'] or '-'} |")
    L += [""] + [f"- {r['tamper']}: " + "; ".join(f"`{k}`: {v}" for k, v in r["summaries"].items())
                 for r in tam if r["summaries"]]
    # 4. fake
    L += ["", "## 4. FakeModel sanity", "", "| FakeModel | Items | Correct | Accuracy | Mean chance (non-J3 schemas) |",
          "|---|---:|---:|---:|---:|"]
    for f in fake:
        L.append(f"| p={f['p']:.1f} | {f['n']} | {f['correct']} | {_pct(f['correct'], f['n'])} | "
                 f"{100 * f['chance']:.1f}% |")
    # findings
    missed = [r for r in tam if not r["caught"]]
    prompt_row = next((r for r in tam if r["tamper"].startswith("(c)")), None)
    L += ["", "## Findings", ""]
    n_find = 0
    for r in mut["oracle_fail"]:
        n_find += 1
        L.append(f"{n_find}. Oracle failure `{r['id']}`: the reference reply is graded wrong ({r['detail']}).")
    for s in mut["survivors"]:
        n_find += 1
        L.append(f"{n_find}. Surviving mutant `{s['id']}` ({s['op']}): a wrong reply is graded correct.")
    for r in missed:
        n_find += 1
        why = ""
        if r["tamper"].startswith("(d1)"):
            why = (" `letters_shown` takes the union of the labels over all of an item's pictures, so a letter that "
                   "is right in at least one picture passes even when another picture of the same item labels it "
                   "with the other element's id. A renderer bug that mislabels one view out of five would not be "
                   "caught; relabelling every view of the pair (d2) is. Fix: require each letter to map to the same "
                   "id in every picture that shows it.")
        L.append(f"{n_find}. Integrity gap, {r['tamper']}: {r['what']} -> verify {r['got'].upper()}.{why}")
    if prompt_row and prompt_row["caught"] and prompt_row["failed_checks"] == ["prompts_clean"]:
        n_find += 1
        L.append(f"{n_find}. The prompt tamper is caught only by `prompts_clean` (the measurement pattern), not by "
                 "`truth_frozen`: the manifest hashes id, seed, job, mode, truth, evidence and categories, not the "
                 "prompt or the images. A reworded prompt that changes the question without leaking a number, kind "
                 "or id would pass verify. Fix: add `prompt` (and image names) to `integrity.item_digest`.")
    if not n_find:
        L.append("None.")
    # conclusion
    caught = sum(r["caught"] for r in tam)
    eff = tot["mutants"] - tot["equivalent"]
    L += ["", "## Conclusion", "",
          f"The grader accepts all {n_ok}/{len(items)} reference answers and rejects "
          f"{tot['killed']}/{eff} non-equivalent wrong answers ({_pct(tot['killed'], eff)} kill rate, "
          f"{tot['survived']} survivors) across all nine jobs, including J3 moves that stop short of clearing the "
          "clash, go the wrong way, drive into a neighbouring element, move the wrong element or name the wrong "
          f"opening. The {tot['equivalent']} accepted J3 mutants are genuinely valid alternative fixes, confirmed by "
          "an independent re-implementation of the fix rules on raw geometry, so they are equivalent mutants, not "
          f"grader gaps. The integrity verifier behaved as expected on {caught}/{len(tam)} cases: it passes the "
          "untampered copy and fails a flipped truth answer, a moved scene coordinate, a measurement leaked into a "
          "prompt, a pair relabelled in all its pictures and a results row carrying the key; geometry "
          "re-derivation independently flags the flipped truth and the moved coordinate"
          + (f". It misses {', '.join(r['tamper'] for r in missed)} (see Findings)" if missed else "") +
          ". FakeModel p=1.0 scores "
          f"{_pct(fake[0]['correct'], fake[0]['n'])} and p=0.0 scores {_pct(fake[1]['correct'], fake[1]['n'])}, "
          "close to chance, so scores move with answer quality and nothing else.", ""]
    return "\n".join(L)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run_dir", nargs="?", default=None)
    ap.add_argument("--out", default=str(ROOT / "bench/results/mutation.md"))
    ap.add_argument("--limit", type=int, default=0, help="only the first N pictures items (quick runs)")
    a = ap.parse_args(argv)
    run_dir = Path(a.run_dir).resolve() if a.run_dir else next(p for p in DEFAULT_RUNS if (p / "items.jsonl").exists())
    t0 = time.perf_counter()
    items = load_items(run_dir)
    if a.limit:
        items = items[: a.limit]
    mut = mutation_run(items, run_dir)
    tam = tamper_run(run_dir)
    fake = fake_run(items, run_dir)
    secs = time.perf_counter() - t0
    text = report(run_dir, items, mut, tam, fake, secs)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(text)
    tot = Counter()
    for c in mut["per_job"].values():
        tot.update(c)
    print(f"{len(items)} items; oracle {sum(v for (j, ok), v in mut['oracle'].items() if ok)}/{len(items)}; "
          f"mutants {tot['mutants']} killed {tot['killed']} equivalent {tot['equivalent']} survived {tot['survived']}; "
          f"tamper caught {sum(r['caught'] for r in tam)}/{len(tam)}; {secs:.1f}s -> {a.out}")
    # exit 1 only when the grader itself is broken; integrity gaps are reported as findings in the markdown
    ok = not mut["oracle_fail"] and not mut["survivors"] and all(r["caught"] for r in tam if r["expected"] == "pass")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
