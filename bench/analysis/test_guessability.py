"""Tiny synthetic-fixture tests for guessability.py: python -m pytest bench/analysis/test_guessability.py"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import guessability as g  # noqa: E402

META = {"confidence": {"type": "number"}, "reason": {"type": "string"}}


def _item(base, job, mode, props, expected, question="q"):
    return {"id": f"{base}-{mode}", "job": job, "mode": mode,
            "schema": {"type": "object", "properties": {**props, **META}},
            "truth": {"question": question, "expected": expected}}


def _fixture(tmp_path: Path) -> Path:
    items, scores = [], []
    yn = {"clash": {"type": "boolean"}}
    abc = {"answer": {"type": "string", "enum": ["a", "b", "c"]}}
    for i in range(20):
        # JA: yes/no, truth always True (majority 100%), blind model always right
        # JB: 3-way, truths balanced, blind model always wrong, pictures always right
        for mode in g.MODES:
            items.append(_item(f"{i}-JA", "J1_sort", mode, yn, {"clash": True}, "binary"))
            items.append(_item(f"{i}-JB", "J2_who_moves", mode, abc, {"answer": "abc"[i % 3]}, "sort"))
        for m in ("m1", "m2"):
            for job, b in (("J1_sort", f"{i}-JA"), ("J2_who_moves", f"{i}-JB")):
                for mode in ("pictures", "no_image"):
                    ok = 1.0 if (mode == "pictures" or job == "J1_sort") else 0.0
                    scores.append({"item_id": f"{b}-{mode}", "base_id": b, "model": m, "job": job, "mode": mode,
                                   "correct": ok, "parsed": True})
    (tmp_path / "items.jsonl").write_text("\n".join(json.dumps(x) for x in items))
    (tmp_path / "item_scores.jsonl").write_text("\n".join(json.dumps(x) for x in scores))
    return tmp_path


def test_field_chance():
    assert g.field_chance("answer", {"enum": ["a", "b", "c"]})[0] == 1 / 3
    assert g.field_chance("clash", {"type": "boolean"})[0] == 0.5
    order = {"type": "array", "items": {"enum": list("ABC")}, "minItems": 3, "maxItems": 3, "uniqueItems": True}
    assert g.field_chance("order", order)[0] == 1 / 6
    fit = {"type": "array", "items": {"enum": list("PQ")}, "uniqueItems": True}
    assert g.field_chance("fitting", fit)[0] == 1 / 4
    valid = {"type": "array", "items": {"type": "integer", "minimum": 1, "maximum": 4}, "maxItems": 4}
    assert g.field_chance("valid", valid)[0] == 1 / 16
    assert g.item_chance({"job": "J3_fix", "schema": {}, "truth": {}})[0] is None


def test_wilson():
    lo, hi = g.wilson(5, 10)
    assert math.isclose(lo, 0.2366, abs_tol=1e-3) and math.isclose(hi, 0.7634, abs_tol=1e-3)


def test_end_to_end(tmp_path, capsys):
    res = g.analyse(_fixture(tmp_path), n_boot=200)
    ja, jb = res["jobs"]["J1_sort"], res["jobs"]["J2_who_moves"]
    assert ja["chance"] == 0.5 and ja["majority"] == 1.0 and ja["flag"]
    assert math.isclose(jb["chance"], 1 / 3) and math.isclose(jb["majority"], 7 / 20) and not jb["flag"]
    cell = next(c for c in res["cells"] if c["model"] == "m1" and c["job"] == "J2_who_moves")
    assert cell["pictures"]["acc"] == 1.0 and cell["no_image"]["acc"] == 0.0
    assert cell["lift"]["delta"] == 1.0 and cell["lift"]["n"] == 20
    assert res["vision_subset"]["jobs"] == ["J2_who_moves"]
    assert res["vision_subset"]["models"]["m2"]["pictures"]["acc"] == 1.0
    assert g.main([str(tmp_path), "--boot", "50"]) == 0
    out = capsys.readouterr().out
    assert "Vision-required subset" in out and "**YES**" in out
