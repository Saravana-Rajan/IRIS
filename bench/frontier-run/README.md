# VisionBench frontier run: 6 Gemini models, 7 seeds

This folder holds the outputs of a real, paid Iris VisionBench run that asked 6 Gemini models (Gemini 4 models and older Gemini) the same frozen 1,183 items as the [sample run](../sample-run/README.md): the same 7 seeds, the same scenes, the same answer key. It is committed so you can inspect it without running anything. No result was edited.

| | |
|---|---|
| Models | `gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-neon` |
| Complete | `gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-4-argon`: every item in the id lists answered |
| Partial | `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-neon`: see the table below |
| Items | **1,183** built (298 `no_image`, 298 `pictures`, 298 `pictures_text`, 289 `swapped`); 686 asked per model (`ids.txt` and `ids2.txt`) |
| Calls and spend | **2,294** Gemini calls, **$30.43** in all (sum of `cost_usd` in `cache/*.jsonl`) |
| Integrity | **PASS** (`integrity.json`); warnings: `answer_balance` |
| Settings | Vertex AI, JSON schema output, media resolution HIGH, Google's default thinking level (except `gemini-3.5-flash-lite` LOW) |
| Dates | Items built 2026-11-22T09:16:41+00:00; scored and verified 2026-12-06T13:51:57+00:00 |

## Models

| Model | Endpoint | Thinking | Media resolution | Calls | Items answered | Items graded | Pictures items answered | Spend | Status |
|---|---|---|---|---|---|---|---|---|---|
| `gemini-3.5-flash-lite` | global | LOW | HIGH | 686 | 686 | 686 | 298 | $0.62 | complete |
| `gemini-3.8-flash` | global | google-default | HIGH | 696 | 690 | 686 | 298 | $8.14 | complete |
| `gemini-4-argon` | global | google-default | HIGH | 686 | 686 | 686 | 298 | $5.16 | complete |
| `gemini-4-carbon` | `us` + `eu` | google-default | HIGH | 124 | 124 | 124 | 124 | $4.33 | partial |
| `gemini-4-hydrogen` | global | google-default | HIGH | 79 | 79 | 79 | 79 | $9.78 | partial |
| `gemini-4-neon` | global | google-default | HIGH | 23 | 23 | 23 | 23 | $2.40 | partial |

*Calls* and *Spend* count every reply in `cache/<model>.jsonl` (after removing duplicate keys). *Items answered* counts distinct items with a reply in the cache or `results.jsonl`; *Items graded* counts rows in `results.jsonl`, the rows the report and scores use. *Pictures items answered* is out of 298.

`gemini-3.8-flash`: 170 of its cached calls ($2.33) are the sample run's (same cache keys). They were paid for once, for the sample run, and reused here at no new cost; the spend above includes them.

**Partial runs.** `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-neon` stopped early: Vertex AI's per-project token quota for Gemini 4 models ran out, so they answered only part of the items (counts above). Their accuracies cover fewer items (see *Items graded*), so compare them with the complete models only on the same items.

`gemini-4-carbon` ran on the Vertex AI `us` and `eu` multi-region endpoints (`GOOGLE_CLOUD_LOCATION`), with the item list split in two: `ids-carbon-us.txt` 248 items, 97 answered; `ids-carbon-eu.txt` 185 items, 27 answered.

## Headline: accuracy by mode (95% CI)

| Model | Pictures | No picture | Swapped picture | Pictures + text | ECE (pictures) | Cost per correct |
|---|---|---|---|---|---|---|
| `gemini-4-argon` | 72% [67, 77] n=298 | 30% [24, 35] n=298 | 18% [7, 29] n=45 | 78% [64, 89] n=45 | 0.235 | $0.0162 |
| `gemini-3.8-flash` | 61% [56, 67] n=298 | 31% [25, 36] n=298 | 11% [2, 22] n=45 | 76% [62, 87] n=45 | 0.348 | $0.0245 |
| `gemini-3.5-flash-lite` | 46% [41, 52] n=298 | 32% [27, 37] n=298 | 40% [27, 53] n=45 | 58% [42, 71] n=45 | 0.520 | $0.0031 |

Numbers from [`../results/leaderboard.json`](../results/leaderboard.json) (written by `bench/analysis/leaderboard.py`). Cost per correct answer is over pictures items. *Pictures* is the main score. *No picture* and *swapped picture* are controls: a model that really uses the pictures should drop on them. *Pictures + text* adds the measurements as text.

## Integrity

`iris-bench verify` result: **PASS** over 1183 items, generated 2026-12-06T13:51:57+00:00.

| Check | Result | Severity | Summary |
|---|---|---|---|
| `truth_frozen` | pass | error | 1183 items and 7 scenes match the build manifest of 2026-11-22T09:16:41+00:00; results written after it |
| `truth_isolated` | pass | error | 5 truth modules (checker, geom, scenes, spec, truth) import no runner, model client or scorer |
| `prompts_clean` | pass | error | 885 prompts scanned, none names a kind, id or measurement |
| `truth_rederived` | pass | error | 100/100 sampled answers re-derived from geometry match |
| `letters_shown` | pass | error | 0 pictures items: every answer letter is labelled in their pictures (298 items' pictures not found in views.json, not checked) |
| `answer_balance` | **fail** | warn | J1_sort majority 50% vs chance 42%; J2_who_moves majority 86% vs chance 50%; J3_fix majority 50% vs chance 6%; J4_opening majority 71% vs chance 38%; J5_review majority 50% vs chance 50%; J6_new_clash majority 50% vs chance 50%; J7_pick_valid majority 29%; J8_spatial majority 20% vs chance 23%; J9_relation majority 19% vs chance 18% — imbalanced: J2_who_moves, J4_opening |

A failed check whose severity is not `error` does not fail the run; it is reported so you can weigh it.

## Open the report

- **`report.html`**: open it in a browser from a clone of the repo (GitHub shows HTML as source). Its sample items load their pictures from the sample run (`../sample-run/gemini-3.8-flash-7/scenes/`).
- **`report.md`**: the same report as Markdown, readable on GitHub, with pictures.

## What each file contains

| File | Contents |
|---|---|
| `results.jsonl` | One row per graded item and model: the model's `reply`, `correct`, the checker's `detail`, `latency_s` and `cost_usd` |
| `graded.jsonl` | The same rows after grading by the geometry checker |
| `item_scores.jsonl` | One flat row per graded item and model: answer and reference answer, confidence, reasons, error type, category and scene knobs |
| `scores.csv` | The same score rows as CSV |
| `scores.jsonl` | Tidy score rows for every model: accuracy per job, mode and category with 95% CIs, controls, calibration, confidently wrong, error taxonomy, cost and slices |
| `integrity.json` | The `iris-bench verify` result: the checks, their details and any offending items |
| `manifest.json` | The answer key frozen at build time (a SHA-256 per item, scene hashes, truth-code hashes) and `model_runs` |
| `report.md` | The report as Markdown |
| `report.html` | The report as self-contained HTML |
| `cache/gemini-3.5-flash-lite.jsonl` | The raw reply cache: 686 `gemini-3.5-flash-lite` replies, each with model version, finish reason, thinking level, media resolution, token counts and cost |
| `cache/gemini-3.8-flash.jsonl` | The raw reply cache: 696 `gemini-3.8-flash` replies, each with model version, finish reason, thinking level, media resolution, token counts and cost |
| `cache/gemini-4-argon.jsonl` | The raw reply cache: 686 `gemini-4-argon` replies, each with model version, finish reason, thinking level, media resolution, token counts and cost |
| `cache/gemini-4-carbon.jsonl` | The raw reply cache: 124 `gemini-4-carbon` replies, each with model version, finish reason, thinking level, media resolution, token counts and cost |
| `cache/gemini-4-hydrogen.jsonl` | The raw reply cache: 79 `gemini-4-hydrogen` replies, each with model version, finish reason, thinking level, media resolution, token counts and cost |
| `cache/gemini-4-neon.jsonl` | The raw reply cache: 23 `gemini-4-neon` replies, each with model version, finish reason, thinking level, media resolution, token counts and cost |
| `ids-carbon-eu.txt` | 185 item ids (118 `pictures`, 23 `swapped`, 22 `no_image`, 22 `pictures_text`), one per line, passed to `iris-bench run --ids` |
| `ids-carbon-us.txt` | 248 item ids (180 `pictures`, 23 `no_image`, 23 `pictures_text`, 22 `swapped`), one per line, passed to `iris-bench run --ids` |
| `ids.txt` | 433 item ids (298 `pictures`, 45 `no_image`, 45 `pictures_text`, 45 `swapped`), one per line, passed to `iris-bench run --ids` |
| `ids2.txt` | 686 item ids (298 `pictures`, 298 `no_image`, 45 `pictures_text`, 45 `swapped`), one per line, passed to `iris-bench run --ids` |

## What was changed from the raw run folder

Nothing in the results was edited. To publish the folder we made only these changes, all mechanical (by `bench/analysis/package_run.py`):

1. **Items and scenes left out, because they are the sample run's.** Checked: `manifest.json` here and in the sample run record the same build (2026-11-22T09:16:41+00:00), the same 1183 per-item SHA-256 digests, the same `items_sha256` and the same 7 `scene.json` hashes, and `items.jsonl` differs from the sample run's only in the absolute picture paths of this machine; with those cut to `scenes/<seed>/render/<name>.png` every line is equal. So the items and scenes are the sample run's, and `items.jsonl` and `scenes/` are not repeated here. Use [`../sample-run/gemini-3.8-flash-7/items.jsonl`](../sample-run/gemini-3.8-flash-7/items.jsonl) and [`../sample-run/gemini-3.8-flash-7/scenes/`](../sample-run/gemini-3.8-flash-7/scenes/).
2. **`render_stats.json` left out**: it is byte-identical to the sample run's.
3. **Pictures not copied.** The report picture links now point to the sample run's WebP pictures (`../sample-run/gemini-3.8-flash-7/scenes/<seed>/render/<name>.webp`): 817 links rewritten. 114 pictures that the sample run does not hold were removed, keeping their names as text. `iris-bench render` makes every picture again from the scenes.
4. **Local paths removed.** Absolute paths on the machine that made the run became repo-relative (the module paths in `integrity.json`, now `server/iris_bench/<module>.py`). The manifest digests do not cover these paths.
5. **Caches deduplicated** by cache key (the last reply wins). No duplicates were found, so they are byte for byte as written. Files over 5 MB are left out: none were.

Every other file is byte for byte as the run wrote it.

## Check it yourself, free and offline

From the repo root, after the [setup](../../README.md#run-locally). Put the sample run's items and scenes next to these results in a scratch copy (the commands rewrite files in the folder they are given):

```bash
REPO=$(pwd)
cp -R bench/sample-run/gemini-3.8-flash-7 /tmp/frontier-run
cp bench/frontier-run/*.jsonl bench/frontier-run/*.json /tmp/frontier-run/
cp bench/frontier-run/cache/*.jsonl /tmp/frontier-run/cache/ && cd /tmp/frontier-run
uv run --project "$REPO/server" iris-bench score  --out .                # regrades every model's saved replies
uv run --project "$REPO/server" iris-bench verify --out . --sample 400   # integrity checks
```

No model is called: `score` regrades the saved replies with the geometry checker and `verify` re-derives reference answers from `scene.json`.

## Reproduce it

All commands run from `server/`, with Vertex AI set up in the root `.env`. Every model ran in its own copy of one frozen build (`runs/frontier-7`, the sample run's items and scenes) and the folders were merged into one for scoring. The id lists are in this folder; copy them to `runs/frontier-7/`.

```bash
# one copy of the frozen build per model, then the pictures, pictures + text and swapped items
cp -R runs/frontier-7 runs/m-gemini-4-argon
uv run iris-bench run --out runs/m-gemini-4-argon --model gemini-4-argon --ids runs/frontier-7/ids.txt  --max-usd 10 --concurrency 8
# then the remaining no-picture controls (ids2.txt includes ids.txt; cached replies are free)
uv run iris-bench run --out runs/m-gemini-4-argon --model gemini-4-argon --ids runs/frontier-7/ids2.txt --max-usd 4  --concurrency 8
# gemini-4-carbon, split across two endpoints
GOOGLE_CLOUD_LOCATION=us uv run iris-bench run --out runs/m-gemini-4-carbon    --model gemini-4-carbon --ids runs/frontier-7/ids-carbon-us.txt --max-usd 4
GOOGLE_CLOUD_LOCATION=eu uv run iris-bench run --out runs/m-gemini-4-carbon-eu --model gemini-4-carbon --ids runs/frontier-7/ids-carbon-eu.txt --max-usd 4
# merge results.jsonl rows and cache/*.jsonl of the m-* folders into runs/frontier-all, then
uv run iris-bench score  --out runs/frontier-all
uv run iris-bench verify --out runs/frontier-all --sample 100
uv run iris-bench report --out runs/frontier-all
cd .. && server/.venv/bin/python bench/analysis/package_run.py server/runs/frontier-all bench/frontier-run
```

Swap the model name for the others (`--thinking default` is the default; Flash-Lite runs at LOW). `--max-usd` stops new calls once the run's new spend reaches it. Replies are cached, so a rerun of the same items is free. Every stage and flag: [bench/README.md](../README.md).
