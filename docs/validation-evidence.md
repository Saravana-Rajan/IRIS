# Validation evidence: Iris VisionBench

One page for judges: what was tested, what the run cost, where it fails, and what we fixed by hand. Every number
below is copied from a committed file, linked next to it. Nothing here needs credentials or a paid call to check.

## At a glance

| Evidence | Result | Where |
|---|---|---|
| VisionBench + analysis tests | **201 passed, 14 skipped**, 0 failed (3.7 s) | [log](../bench/results/logs/visionbench-tests.txt) |
| Integrity checks on the frontier run | **5 PASS, 1 WARN** (`answer_balance`), overall OK | [log](../bench/results/logs/integrity-frontier.txt), [integrity.json](../bench/frontier-run/integrity.json) |
| CI on PR #1 | Server tests, Web tests and build, VisionBench tests: **all green** | [PR #1](https://github.com/Saravana-Rajan/IRIS/pull/1), [ci.yml](../.github/workflows/ci.yml) |
| Grader mutation testing | Deliberate bugs put in the grader; do the tests catch them? | [bench/results/mutation.md](../bench/results/mutation.md) |
| Paid frontier run | 6 Gemini models, 2,294 calls, **$30.43** in all | [bench/frontier-run/](../bench/frontier-run/README.md) |
| Failure cases | 10-item gallery; 27.5% to 53.7% of picture answers confidently wrong | [gallery](../bench/results/gallery/gallery.md), [leaderboard](../bench/results/leaderboard.md) |
| Guessability audit | J2, J4 (and marginally J9) partly answerable without the picture; disclosed | [guessability-frontier.md](../bench/analysis/guessability-frontier.md) |

## 1. Test suites and logs

Captured on 2026-12-06 at commit `407da2f` (Python 3.13.15, pytest 9.1.1), from the repo root:

```bash
server/.venv/bin/python -m pytest -q -p no:cacheprovider server/tests/bench bench/analysis
```

**201 passed, 14 skipped, exit code 0.** Full output with skip reasons:
[bench/results/logs/visionbench-tests.txt](../bench/results/logs/visionbench-tests.txt). The 14 skips are renderer
tests that need `node` and `bench/render`'s `node_modules`, which were not installed on the capturing machine; CI
installs the renderer and runs them. The tests use synthetic scenes and scripted model replies, so they need no
credentials and make no paid calls.

The wider server suite (1,393 tests, 212 of them VisionBench) and the web suite are described in the README's
[Tests](../README.md#tests) section.

## 2. Continuous integration

[.github/workflows/ci.yml](../.github/workflows/ci.yml) runs three jobs on every push and pull request:

| Job | What it runs |
|---|---|
| Server tests (Python 3.13) | `uv run pytest -q -n auto --dist loadfile --ignore=tests/bench`, with the PDF system libraries |
| Web tests and build | `npm ci`, `npm test`, `npm run build` |
| VisionBench tests | installs the three.js renderer (headless Chromium), then `uv run pytest -q tests/bench` |

All three are green on [PR #1](https://github.com/Saravana-Rajan/IRIS/pull/1) (the frontier results, guessability
audit and failure gallery).

## 3. Integrity checks

`iris-bench verify` checks the run itself, not the code. Log:
[bench/results/logs/integrity-frontier.txt](../bench/results/logs/integrity-frontier.txt) (run on
`runs/frontier-all`, the merged run published as [bench/frontier-run/](../bench/frontier-run/README.md)).

| Check | Result | What it proves |
|---|---|---|
| `truth_frozen` | PASS | All 1,183 items and 7 scenes match the build manifest of 2026-11-22; every result was written after it, so the answer key was fixed before any model was called |
| `truth_isolated` | PASS | The 5 truth modules (checker, geom, scenes, spec, truth) import no runner, model client or scorer: truth cannot read a model reply |
| `prompts_clean` | PASS | 885 pictures-mode prompts name no element kind, id or measurement: the answer must come from the picture |
| `truth_rederived` | PASS | 100 of 100 sampled reference answers re-derived from `scene.json` geometry match the key |
| `letters_shown` | PASS | Every answer letter is labelled in the item's own pictures. The frontier folder does not hold the pictures, so this run checks 0 items; the [sample run](../bench/sample-run/README.md), with the same items, checks all 298 pictures items and passes |
| `answer_balance` | **WARN** | Majority-answer baselines vs chance per job. J2 (who moves: "A" in 12 of 14) and J4 (opening: "P" in 5 of 7) are lopsided. A warning, not an error: it does not fail the run, and we disclose it rather than hide it (see section 7) |

## 4. Execution metrics

From [bench/frontier-run/README.md](../bench/frontier-run/README.md) (calls and spend per model, from the raw reply
caches) and [bench/results/leaderboard.md](../bench/results/leaderboard.md) (per-call cost and median latency, picture
mode). All runs on Vertex AI, JSON schema output, media resolution HIGH.

| Model | Status | Calls | Spend | $ / question | $ / correct | Median latency |
|---|---|--:|--:|--:|--:|--:|
| `gemini-4-argon` | complete | 686 | $5.16 | $0.0117 | $0.0162 | 12.3 s |
| `gemini-3.8-flash` | complete | 696 | $8.14 | $0.0150 | $0.0245 | 19.2 s |
| `gemini-3.5-flash-lite` (thinking LOW) | complete | 686 | $0.62 | $0.0014 | $0.0031 | 6.2 s |
| `gemini-4-carbon` (`us` + `eu`) | partial | 124 | $4.33 | – | – | – |
| `gemini-4-hydrogen` | partial | 79 | $9.78 | – | – | – |
| `gemini-4-neon` | partial | 23 | $2.40 | – | – | – |
| **Total** | | **2,294** | **$30.43** | | | |

`gemini-3.8-flash` calls and spend include 10 extra cached calls beyond its 686 graded items and 170 calls ($2.33)
reused from the sample run at no new cost; the leaderboard's all-modes figure for its 686 graded calls is $7.98.
Per-question cost and latency are not published for the partial runs. Every paid run was capped with `--max-usd`.

## 5. Failure cases

- **Gallery:** [bench/results/gallery/gallery.md](../bench/results/gallery/gallery.md) shows 10 instructive items, one
  or two per job, next to the pictures the models saw: 9 confidently wrong, 8 where Gemini 4 is right and older
  models wrong, 7 plausible but wrong (tags overlap). On the J3 (fix) and J4 (opening) items shown, all 5 models that
  answered were wrong, each at confidence 0.8 or higher.
- **Confidently wrong** (confidence at least 0.8 and wrong, pictures mode, from the
  [leaderboard](../bench/results/leaderboard.md)): `gemini-4-argon` 82 of 298 (27.5%), `gemini-3.8-flash` 114 of 298
  (38.3%), `gemini-3.5-flash-lite` 160 of 298 (53.7%). All three are significantly overconfident (+23.5 to +52.0
  points of stated confidence over accuracy).
- **Hardest category:** opening selection, mean 38.1% on pictures (n=7 per model, so indicative only).
- Each graded row keeps the model's reply, the checker's `detail` and an error type: see `item_scores.jsonl` in
  [bench/frontier-run/](../bench/frontier-run/README.md).

## 6. Guessability audit

[bench/analysis/guessability-frontier.md](../bench/analysis/guessability-frontier.md) asks every question again with
**no picture** and compares against chance and majority-answer baselines per job.

- **Flagged blind-guessable:** J2 who moves (pooled no-image 76% vs chance 50%; majority 86%), J4 opening (majority
  71%), and J9 relation marginally (no-image 23% vs chance 18%).
- **Vision still matters:** on the 6 jobs that are not flagged, pictures beat no picture for every model
  (`gemini-4-argon` 73% vs 29%, `gemini-3.8-flash` 62% vs 31%, `gemini-3.5-flash-lite` 48% vs 31%).
- Swapping in another scene's pictures lowers accuracy by 31.9 points on average, so answers depend on the image.

## 7. Mutation testing

Does the test suite notice when the grader is wrong? Grader mutation testing deliberately breaks the grading code
and records whether the tests catch each change: [bench/results/mutation.md](../bench/results/mutation.md).

## 8. Documented manual fixes

The standing list is the README's [Transparency: manual steps and corrections](../README.md#transparency-manual-steps-and-corrections)
(including the J3/J4 letter-labelling bug that was fixed, guarded by the new `letters_shown` check, and re-run from
scratch). Added on 2026-12-06 for the frontier run:

- **Three Gemini 4 runs cut short.** Vertex AI's per-project token quota for Gemini 4 ran out, so
  `gemini-4-carbon` (124 items), `gemini-4-hydrogen` (79) and `gemini-4-neon` (23) are partial. Nothing was
  extrapolated.
- **Carbon moved endpoints.** To get more of it answered, `gemini-4-carbon` ran on the Vertex AI `us` and `eu`
  multi-region endpoints, with its id list split in two (`ids-carbon-us.txt`, `ids-carbon-eu.txt`).
- **Partial runs reported only paired.** They are not ranked on the leaderboard; each is compared with
  `gemini-4-argon` on exactly the questions both answered:
  [bench/results/partial-gemini4.md](../bench/results/partial-gemini4.md). None of the three differences is
  significant.
- **J2 / J4 lopsided answer keys: disclosed, not fixed.** Re-balancing would change the frozen items and invalidate
  the paid replies, so we flag them (integrity WARN, guessability audit, README
  [Limitations](../README.md#limitations)) and report the vision-required subset separately. Balancing answer letters
  in the generator is first on our next-steps list.
- **Packaging only.** The published run folder had local paths made relative, duplicate items and pictures left out
  (they are the sample run's), and report picture links pointed at the sample run; no result was edited
  ([what changed](../bench/frontier-run/README.md#what-was-changed-from-the-raw-run-folder)).

## 9. Reproducibility

- **Frozen answer key.** `manifest.json` stores a SHA-256 per item, the `items_sha256`, the 7 `scene.json` hashes and
  the truth-code hashes, written at build time (2026-11-22T09:16:41+00:00) before any model call.
- **Same items as the sample run.** The frontier run's manifest records the same build, the same 1,183 per-item
  digests and the same scene hashes as [bench/sample-run/](../bench/sample-run/README.md); `items.jsonl` differs only
  in absolute picture paths.
- **Regrade and re-verify offline, free:** the steps are in
  [Check it yourself](../bench/frontier-run/README.md#check-it-yourself-free-and-offline). `score` regrades every
  saved reply with the geometry checker; `verify` re-derives reference answers from `scene.json`.
- **Replies are cached**, so re-running the same items costs nothing. Full commands:
  [Reproduce it](../bench/frontier-run/README.md#reproduce-it).
- **Docker:** a standardized container for the tests and the offline benchmark is described in
  [bench/README.md](../bench/README.md#run-in-docker) ([Dockerfile](../bench/Dockerfile),
  [docker-run.sh](../bench/docker-run.sh)).
