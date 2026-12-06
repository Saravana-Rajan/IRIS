"""Fast tests for mutation_check.py on a handful of frozen items: server/.venv/bin/python -m pytest
bench/analysis/test_mutation_check.py"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mutation_check as mc  # noqa: E402

RUN = next((p for p in mc.DEFAULT_RUNS if (p / "items.jsonl").exists()), None)
pytestmark = pytest.mark.skipif(RUN is None or not (RUN / "scenes").exists(), reason="no frozen run on disk")


@pytest.fixture(scope="module")
def items():
    """One pictures item per job (plus a second J3), from the frozen run."""
    allp = mc.load_items(RUN)
    picked, seen = [], set()
    for it in allp:
        if it.job not in seen:
            picked.append(it)
            seen.add(it.job)
    picked += [it for it in allp if it.job == "J3_fix" and it not in picked][:1]
    return picked


def test_oracle_and_mutants(items):
    m = mc.mutation_run(items, RUN)
    assert not m["oracle_fail"]
    assert sum(v for (j, ok), v in m["oracle"].items() if ok) == len(items)
    assert not m["survivors"], m["survivors"]
    jobs = set(m["per_job"])
    assert jobs == set(mc.JOBS)
    for c in m["per_job"].values():
        assert c["mutants"] > 0 and c["killed"] + c["equivalent"] == c["mutants"]


def test_j3_mutants_cover_the_fix_operators(items):
    it = next(i for i in items if i.job == "J3_fix")
    scene = mc.Scenes(RUN)(it.seed)
    ops = {op for op, _ in mc.j3_mutants(it, scene)}
    assert {"too_small_half", "no_move", "wrong_direction_opposite", "into_neighbour", "wrong_element"} <= ops
    # the reference fix is valid for the independent judge too, and "no move" is not
    good = mc.reply_to_fix(it, it.truth["expected"])
    assert mc.independent_fix_ok(scene, good)[0]
    assert not mc.independent_fix_ok(scene, mc.reply_to_fix(it, {**it.truth["expected"], "distance_mm": 0}))[0]


def test_categorical_mutants_are_all_wrong(items):
    for it in items:
        if it.job == "J3_fix":
            continue
        muts = mc.categorical_mutants(it)
        assert muts, it.id
        for _, reply in muts:
            core = {k: v for k, v in reply.items() if k not in mc.META}
            assert core != it.truth["expected"]


def test_tampering_is_caught():
    rows = {r["tamper"]: r for r in mc.tamper_run(RUN)}
    assert rows["none (untampered copy)"]["got"] == "pass"
    for key in ("(a)", "(b)", "(c)", "(d2)", "(e)"):
        r = next(v for k, v in rows.items() if k.startswith(key))
        assert r["got"] == "fail", r


def test_fake_model_bounds(items):
    hi, lo = mc.fake_run(items, RUN)
    assert hi["acc"] == 1.0
    assert lo["acc"] < 0.8
