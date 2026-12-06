# Iris Bench: frontier-all

Items: 1183. Results: 2284. Models: `gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-4-hydrogen`, `gemini-4-neon`.

Integrity: **PASS** (see *Benchmark integrity*).

## Headline: accuracy with pictures (95% bootstrap CI)

| Model | J1 sort | J2 who moves | J3 fix | J4 opening | J5 review | J6 new clash | J7 pick valid | J8 spatial | J9 relation | All jobs |
|---|---|---|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | 59% [46%, 71%] n=56 | 64% [36%, 86%] n=14 | 7% [0%, 21%] n=14 | 43% [14%, 86%] n=7 | 50% [32%, 68%] n=28 | 54% [36%, 71%] n=28 | 7% [0%, 21%] n=14 | 54% [43%, 66%] n=65 | 38% [26%, 49%] n=72 | 46% [41%, 52%] n=298 |
| gemini-3.8-flash | 77% [66%, 88%] n=56 | 100% [100%, 100%] n=14 | 71% [50%, 93%] n=14 | 29% [0%, 57%] n=7 | 50% [32%, 68%] n=28 | 71% [54%, 89%] n=28 | 14% [0%, 36%] n=14 | 58% [48%, 71%] n=65 | 56% [44%, 67%] n=72 | 61% [56%, 67%] n=298 |
| gemini-4-argon | 100% [100%, 100%] n=56 | 100% [100%, 100%] n=14 | 64% [43%, 86%] n=14 | 43% [14%, 71%] n=7 | 64% [46%, 82%] n=28 | 71% [54%, 86%] n=28 | 43% [14%, 71%] n=14 | 62% [49%, 74%] n=65 | 67% [56%, 78%] n=72 | 72% [67%, 77%] n=298 |
| gemini-4-carbon | 100% [100%, 100%] n=24 | 100% [100%, 100%] n=14 | 78% [44%, 100%] n=9 | 71% [43%, 100%] n=7 | 65% [41%, 88%] n=17 | 80% [60%, 100%] n=15 | 50% [12%, 88%] n=8 | 92% [77%, 100%] n=13 | 71% [47%, 94%] n=17 | 81% [74%, 88%] n=124 |
| gemini-4-hydrogen | 100% [100%, 100%] n=10 | 100% [100%, 100%] n=10 | 44% [11%, 78%] n=9 | 43% [14%, 86%] n=7 | 56% [22%, 89%] n=9 | 67% [33%, 89%] n=9 | 11% [0%, 33%] n=9 | 75% [38%, 100%] n=8 | 62% [25%, 88%] n=8 | 63% [53%, 73%] n=79 |
| gemini-4-neon | 100% [100%, 100%] n=5 | 100% [100%, 100%] n=5 | - | 100% [100%, 100%] n=5 | 60% [20%, 100%] n=5 | - | - | 100% [100%, 100%] n=2 | 100% [100%, 100%] n=1 | 91% [78%, 100%] n=23 |

## Scores by category (95% bootstrap CI)

Each item is scored under its task category (one job can feed several). Mode: pictures.

| Model | Clash identification | Relationship understanding | Element selection | Spatial reasoning | Opening selection | Movement estimation | Resolution validity | New clash detection |
|---|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | 59% [46%, 71%] n=56 | 38% [26%, 49%] n=72 | 64% [36%, 86%] n=14 | 54% [43%, 66%] n=65 | 43% [14%, 86%] n=7 | 7% [0%, 21%] n=14 | 36% [21%, 50%] n=42 | 54% [36%, 71%] n=28 |
| gemini-3.8-flash | 77% [66%, 88%] n=56 | 56% [44%, 67%] n=72 | 100% [100%, 100%] n=14 | 58% [48%, 71%] n=65 | 29% [0%, 57%] n=7 | 71% [50%, 93%] n=14 | 38% [24%, 52%] n=42 | 71% [54%, 89%] n=28 |
| gemini-4-argon | 100% [100%, 100%] n=56 | 67% [56%, 78%] n=72 | 100% [100%, 100%] n=14 | 62% [49%, 74%] n=65 | 43% [14%, 71%] n=7 | 64% [43%, 86%] n=14 | 57% [40%, 71%] n=42 | 71% [54%, 86%] n=28 |
| gemini-4-carbon | 100% [100%, 100%] n=24 | 71% [47%, 94%] n=17 | 100% [100%, 100%] n=14 | 92% [77%, 100%] n=13 | 71% [43%, 100%] n=7 | 78% [44%, 100%] n=9 | 60% [40%, 76%] n=25 | 80% [60%, 100%] n=15 |
| gemini-4-hydrogen | 100% [100%, 100%] n=10 | 62% [25%, 88%] n=8 | 100% [100%, 100%] n=10 | 75% [38%, 100%] n=8 | 43% [14%, 86%] n=7 | 44% [11%, 78%] n=9 | 33% [11%, 56%] n=18 | 67% [33%, 89%] n=9 |
| gemini-4-neon | 100% [100%, 100%] n=5 | 100% [100%, 100%] n=1 | 100% [100%, 100%] n=5 | 100% [100%, 100%] n=2 | 100% [100%, 100%] n=5 | - | 60% [20%, 100%] n=5 | - |

### Categories by mode

**gemini-3.5-flash-lite**

| Category | pictures | pictures_text | no_image | swapped |
|---|---|---|---|---|
| Clash identification | 59% [46%, 71%] n=56 | 100% [100%, 100%] n=5 | 36% [23%, 48%] n=56 | 40% [0%, 80%] n=5 |
| Relationship understanding | 38% [26%, 49%] n=72 | 80% [40%, 100%] n=5 | 26% [17%, 38%] n=72 | 20% [0%, 60%] n=5 |
| Element selection | 64% [36%, 86%] n=14 | 100% [100%, 100%] n=5 | 86% [64%, 100%] n=14 | 100% [100%, 100%] n=5 |
| Spatial reasoning | 54% [43%, 66%] n=65 | 80% [40%, 100%] n=5 | 23% [12%, 34%] n=65 | 20% [0%, 60%] n=5 |
| Opening selection | 43% [14%, 86%] n=7 | 20% [0%, 60%] n=5 | 0% [0%, 0%] n=7 | 40% [0%, 80%] n=5 |
| Movement estimation | 7% [0%, 21%] n=14 | 0% [0%, 0%] n=5 | 0% [0%, 0%] n=14 | 0% [0%, 0%] n=5 |
| Resolution validity | 36% [21%, 50%] n=42 | 40% [10%, 70%] n=10 | 33% [19%, 48%] n=42 | 40% [10%, 70%] n=10 |
| New clash detection | 54% [36%, 71%] n=28 | 60% [20%, 100%] n=5 | 50% [32%, 68%] n=28 | 60% [20%, 100%] n=5 |

**gemini-3.8-flash**

| Category | pictures | pictures_text | no_image | swapped |
|---|---|---|---|---|
| Clash identification | 77% [66%, 88%] n=56 | 100% [100%, 100%] n=5 | 34% [21%, 46%] n=56 | 0% [0%, 0%] n=5 |
| Relationship understanding | 56% [44%, 67%] n=72 | 80% [40%, 100%] n=5 | 22% [14%, 32%] n=72 | 0% [0%, 0%] n=5 |
| Element selection | 100% [100%, 100%] n=14 | 100% [100%, 100%] n=5 | 71% [50%, 93%] n=14 | 0% [0%, 0%] n=5 |
| Spatial reasoning | 58% [48%, 71%] n=65 | 100% [100%, 100%] n=5 | 22% [12%, 32%] n=65 | 20% [0%, 60%] n=5 |
| Opening selection | 29% [0%, 57%] n=7 | 80% [40%, 100%] n=5 | 14% [0%, 43%] n=7 | 0% [0%, 0%] n=5 |
| Movement estimation | 71% [50%, 93%] n=14 | 80% [40%, 100%] n=5 | 29% [7%, 57%] n=14 | 20% [0%, 60%] n=5 |
| Resolution validity | 38% [24%, 52%] n=42 | 40% [10%, 70%] n=10 | 31% [17%, 45%] n=42 | 20% [0%, 40%] n=10 |
| New clash detection | 71% [54%, 89%] n=28 | 60% [20%, 100%] n=5 | 50% [32%, 68%] n=28 | 20% [0%, 60%] n=5 |

**gemini-4-argon**

| Category | pictures | pictures_text | no_image | swapped |
|---|---|---|---|---|
| Clash identification | 100% [100%, 100%] n=56 | 100% [100%, 100%] n=5 | 38% [25%, 50%] n=56 | 0% [0%, 0%] n=5 |
| Relationship understanding | 67% [56%, 78%] n=72 | 80% [40%, 100%] n=5 | 21% [12%, 31%] n=72 | 0% [0%, 0%] n=5 |
| Element selection | 100% [100%, 100%] n=14 | 100% [100%, 100%] n=5 | 71% [50%, 93%] n=14 | 0% [0%, 0%] n=5 |
| Spatial reasoning | 62% [49%, 74%] n=65 | 100% [100%, 100%] n=5 | 17% [8%, 26%] n=65 | 40% [0%, 80%] n=5 |
| Opening selection | 43% [14%, 71%] n=7 | 100% [100%, 100%] n=5 | 57% [29%, 86%] n=7 | 0% [0%, 0%] n=5 |
| Movement estimation | 64% [43%, 86%] n=14 | 80% [40%, 100%] n=5 | 14% [0%, 36%] n=14 | 20% [0%, 60%] n=5 |
| Resolution validity | 57% [40%, 71%] n=42 | 40% [10%, 70%] n=10 | 33% [19%, 48%] n=42 | 30% [0%, 60%] n=10 |
| New clash detection | 71% [54%, 86%] n=28 | 60% [20%, 100%] n=5 | 43% [25%, 61%] n=28 | 40% [0%, 80%] n=5 |

**gemini-4-carbon**

| Category | pictures | pictures_text | no_image | swapped |
|---|---|---|---|---|
| Clash identification | 100% [100%, 100%] n=24 | - | - | - |
| Relationship understanding | 71% [47%, 94%] n=17 | - | - | - |
| Element selection | 100% [100%, 100%] n=14 | - | - | - |
| Spatial reasoning | 92% [77%, 100%] n=13 | - | - | - |
| Opening selection | 71% [43%, 100%] n=7 | - | - | - |
| Movement estimation | 78% [44%, 100%] n=9 | - | - | - |
| Resolution validity | 60% [40%, 76%] n=25 | - | - | - |
| New clash detection | 80% [60%, 100%] n=15 | - | - | - |

**gemini-4-hydrogen**

| Category | pictures | pictures_text | no_image | swapped |
|---|---|---|---|---|
| Clash identification | 100% [100%, 100%] n=10 | - | - | - |
| Relationship understanding | 62% [25%, 88%] n=8 | - | - | - |
| Element selection | 100% [100%, 100%] n=10 | - | - | - |
| Spatial reasoning | 75% [38%, 100%] n=8 | - | - | - |
| Opening selection | 43% [14%, 86%] n=7 | - | - | - |
| Movement estimation | 44% [11%, 78%] n=9 | - | - | - |
| Resolution validity | 33% [11%, 56%] n=18 | - | - | - |
| New clash detection | 67% [33%, 89%] n=9 | - | - | - |

**gemini-4-neon**

| Category | pictures | pictures_text | no_image | swapped |
|---|---|---|---|---|
| Clash identification | 100% [100%, 100%] n=5 | - | - | - |
| Relationship understanding | 100% [100%, 100%] n=1 | - | - | - |
| Element selection | 100% [100%, 100%] n=5 | - | - | - |
| Spatial reasoning | 100% [100%, 100%] n=2 | - | - | - |
| Opening selection | 100% [100%, 100%] n=5 | - | - | - |
| Resolution validity | 60% [20%, 100%] n=5 | - | - | - |

## Sounds reasonable vs geometrically correct

A model's stated confidence and its written reason are what its answer *sounds like*; the checker's geometry verdict, measured on the scene, is what is *true*. Calibration compares the two: in a well-calibrated model, answers given at 80% confidence are right about 80% of the time (ECE = expected calibration error, the n-weighted gap between confidence and accuracy over five equal-width buckets; 0 is perfect). *Confidently wrong* = confidence of at least 0.8 and an incorrect answer. *Plausible but wrong* = an incorrect answer whose reason names the right elements or opening: it talks about the right things and still gets the geometry wrong.

### Calibration

| Model | Mode | n | With confidence | Mean confidence | Accuracy | ECE | Brier | Overconfidence |
|---|---|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | pictures | 298 | 298 (100%) | 98% | 46% | 0.520 | 0.517 | +52 pts |
| gemini-3.5-flash-lite | pictures_text | 45 | 45 (100%) | 100% | 58% | 0.418 | 0.420 | +42 pts |
| gemini-3.5-flash-lite | no_image | 298 | 298 (100%) | 95% | 32% | 0.631 | 0.614 | +63 pts |
| gemini-3.5-flash-lite | swapped | 45 | 45 (100%) | 98% | 40% | 0.582 | 0.577 | +58 pts |
| gemini-3.8-flash | pictures | 298 | 298 (100%) | 96% | 61% | 0.348 | 0.352 | +35 pts |
| gemini-3.8-flash | pictures_text | 45 | 45 (100%) | 98% | 76% | 0.226 | 0.230 | +23 pts |
| gemini-3.8-flash | no_image | 298 | 298 (100%) | 96% | 31% | 0.650 | 0.634 | +65 pts |
| gemini-3.8-flash | swapped | 45 | 45 (100%) | 96% | 11% | 0.851 | 0.827 | +85 pts |
| gemini-4-argon | pictures | 298 | 298 (100%) | 95% | 72% | 0.235 | 0.246 | +23 pts |
| gemini-4-argon | pictures_text | 45 | 45 (100%) | 97% | 78% | 0.195 | 0.200 | +20 pts |
| gemini-4-argon | no_image | 298 | 298 (100%) | 84% | 30% | 0.560 | 0.547 | +54 pts |
| gemini-4-argon | swapped | 45 | 45 (100%) | 95% | 18% | 0.774 | 0.748 | +77 pts |
| gemini-4-carbon | pictures | 124 | 124 (100%) | 97% | 81% | 0.152 | 0.170 | +15 pts |
| gemini-4-hydrogen | pictures | 79 | 79 (100%) | 95% | 63% | 0.313 | 0.323 | +31 pts |
| gemini-4-neon | pictures | 23 | 23 (100%) | 96% | 91% | 0.045 | 0.078 | +4 pts |

### Accuracy per confidence bucket

| Model | Mode | Confidence | n | Mean confidence | Accuracy | Gap |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | pictures | 0.8-1.0 | 298 | 98% | 46% | +52 pts |
| gemini-3.5-flash-lite | pictures_text | 0.8-1.0 | 45 | 100% | 58% | +42 pts |
| gemini-3.5-flash-lite | no_image | 0.0-0.2 | 3 | 0% | 0% | +0 pts |
| gemini-3.5-flash-lite | no_image | 0.8-1.0 | 295 | 96% | 32% | +64 pts |
| gemini-3.5-flash-lite | swapped | 0.8-1.0 | 45 | 98% | 40% | +58 pts |
| gemini-3.8-flash | pictures | 0.6-0.8 | 3 | 75% | 67% | +8 pts |
| gemini-3.8-flash | pictures | 0.8-1.0 | 295 | 96% | 61% | +35 pts |
| gemini-3.8-flash | pictures_text | 0.8-1.0 | 45 | 98% | 76% | +23 pts |
| gemini-3.8-flash | no_image | 0.8-1.0 | 298 | 96% | 31% | +65 pts |
| gemini-3.8-flash | swapped | 0.8-1.0 | 45 | 96% | 11% | +85 pts |
| gemini-4-argon | pictures | 0.6-0.8 | 2 | 70% | 0% | +70 pts |
| gemini-4-argon | pictures | 0.8-1.0 | 296 | 95% | 72% | +23 pts |
| gemini-4-argon | pictures_text | 0.8-1.0 | 45 | 97% | 78% | +20 pts |
| gemini-4-argon | no_image | 0.0-0.2 | 29 | 0% | 10% | -10 pts |
| gemini-4-argon | no_image | 0.2-0.4 | 2 | 29% | 0% | +29 pts |
| gemini-4-argon | no_image | 0.4-0.6 | 9 | 50% | 56% | -6 pts |
| gemini-4-argon | no_image | 0.6-0.8 | 1 | 65% | 0% | +65 pts |
| gemini-4-argon | no_image | 0.8-1.0 | 257 | 95% | 32% | +63 pts |
| gemini-4-argon | swapped | 0.6-0.8 | 1 | 75% | 0% | +75 pts |
| gemini-4-argon | swapped | 0.8-1.0 | 44 | 96% | 18% | +77 pts |
| gemini-4-carbon | pictures | 0.8-1.0 | 124 | 97% | 81% | +15 pts |
| gemini-4-hydrogen | pictures | 0.8-1.0 | 79 | 95% | 63% | +31 pts |
| gemini-4-neon | pictures | 0.8-1.0 | 23 | 96% | 91% | +4 pts |

### Confidently wrong (confidence ≥ 0.8 and incorrect)

| Model | Mode | Category | Rate | Confidently wrong / with confidence | Share of confident answers |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | pictures | All categories | 54% | 160 / 298 | 54% |
| gemini-3.5-flash-lite | pictures | Clash identification | 41% | 23 / 56 | 41% |
| gemini-3.5-flash-lite | pictures | Relationship understanding | 62% | 45 / 72 | 62% |
| gemini-3.5-flash-lite | pictures | Element selection | 36% | 5 / 14 | 36% |
| gemini-3.5-flash-lite | pictures | Spatial reasoning | 46% | 30 / 65 | 46% |
| gemini-3.5-flash-lite | pictures | Opening selection | 57% | 4 / 7 | 57% |
| gemini-3.5-flash-lite | pictures | Movement estimation | 93% | 13 / 14 | 93% |
| gemini-3.5-flash-lite | pictures | Resolution validity | 64% | 27 / 42 | 64% |
| gemini-3.5-flash-lite | pictures | New clash detection | 46% | 13 / 28 | 46% |
| gemini-3.5-flash-lite | pictures_text | All categories | 42% | 19 / 45 | 42% |
| gemini-3.5-flash-lite | pictures_text | Clash identification | 0% | 0 / 5 | 0% |
| gemini-3.5-flash-lite | pictures_text | Relationship understanding | 20% | 1 / 5 | 20% |
| gemini-3.5-flash-lite | pictures_text | Element selection | 0% | 0 / 5 | 0% |
| gemini-3.5-flash-lite | pictures_text | Spatial reasoning | 20% | 1 / 5 | 20% |
| gemini-3.5-flash-lite | pictures_text | Opening selection | 80% | 4 / 5 | 80% |
| gemini-3.5-flash-lite | pictures_text | Movement estimation | 100% | 5 / 5 | 100% |
| gemini-3.5-flash-lite | pictures_text | Resolution validity | 60% | 6 / 10 | 60% |
| gemini-3.5-flash-lite | pictures_text | New clash detection | 40% | 2 / 5 | 40% |
| gemini-3.5-flash-lite | no_image | All categories | 67% | 201 / 298 | 68% |
| gemini-3.5-flash-lite | no_image | Clash identification | 64% | 36 / 56 | 64% |
| gemini-3.5-flash-lite | no_image | Relationship understanding | 74% | 53 / 72 | 74% |
| gemini-3.5-flash-lite | no_image | Element selection | 14% | 2 / 14 | 14% |
| gemini-3.5-flash-lite | no_image | Spatial reasoning | 77% | 50 / 65 | 77% |
| gemini-3.5-flash-lite | no_image | Opening selection | 57% | 4 / 7 | 100% |
| gemini-3.5-flash-lite | no_image | Movement estimation | 100% | 14 / 14 | 100% |
| gemini-3.5-flash-lite | no_image | Resolution validity | 67% | 28 / 42 | 67% |
| gemini-3.5-flash-lite | no_image | New clash detection | 50% | 14 / 28 | 50% |
| gemini-3.5-flash-lite | swapped | All categories | 60% | 27 / 45 | 60% |
| gemini-3.5-flash-lite | swapped | Clash identification | 60% | 3 / 5 | 60% |
| gemini-3.5-flash-lite | swapped | Relationship understanding | 80% | 4 / 5 | 80% |
| gemini-3.5-flash-lite | swapped | Element selection | 0% | 0 / 5 | 0% |
| gemini-3.5-flash-lite | swapped | Spatial reasoning | 80% | 4 / 5 | 80% |
| gemini-3.5-flash-lite | swapped | Opening selection | 60% | 3 / 5 | 60% |
| gemini-3.5-flash-lite | swapped | Movement estimation | 100% | 5 / 5 | 100% |
| gemini-3.5-flash-lite | swapped | Resolution validity | 60% | 6 / 10 | 60% |
| gemini-3.5-flash-lite | swapped | New clash detection | 40% | 2 / 5 | 40% |
| gemini-3.8-flash | pictures | All categories | 38% | 114 / 298 | 39% |
| gemini-3.8-flash | pictures | Clash identification | 23% | 13 / 56 | 23% |
| gemini-3.8-flash | pictures | Relationship understanding | 44% | 32 / 72 | 44% |
| gemini-3.8-flash | pictures | Element selection | 0% | 0 / 14 | 0% |
| gemini-3.8-flash | pictures | Spatial reasoning | 42% | 27 / 65 | 42% |
| gemini-3.8-flash | pictures | Opening selection | 71% | 5 / 7 | 71% |
| gemini-3.8-flash | pictures | Movement estimation | 29% | 4 / 14 | 29% |
| gemini-3.8-flash | pictures | Resolution validity | 62% | 26 / 42 | 62% |
| gemini-3.8-flash | pictures | New clash detection | 25% | 7 / 28 | 28% |
| gemini-3.8-flash | pictures_text | All categories | 24% | 11 / 45 | 24% |
| gemini-3.8-flash | pictures_text | Clash identification | 0% | 0 / 5 | 0% |
| gemini-3.8-flash | pictures_text | Relationship understanding | 20% | 1 / 5 | 20% |
| gemini-3.8-flash | pictures_text | Element selection | 0% | 0 / 5 | 0% |
| gemini-3.8-flash | pictures_text | Spatial reasoning | 0% | 0 / 5 | 0% |
| gemini-3.8-flash | pictures_text | Opening selection | 20% | 1 / 5 | 20% |
| gemini-3.8-flash | pictures_text | Movement estimation | 20% | 1 / 5 | 20% |
| gemini-3.8-flash | pictures_text | Resolution validity | 60% | 6 / 10 | 60% |
| gemini-3.8-flash | pictures_text | New clash detection | 40% | 2 / 5 | 40% |
| gemini-3.8-flash | no_image | All categories | 69% | 207 / 298 | 69% |
| gemini-3.8-flash | no_image | Clash identification | 66% | 37 / 56 | 66% |
| gemini-3.8-flash | no_image | Relationship understanding | 78% | 56 / 72 | 78% |
| gemini-3.8-flash | no_image | Element selection | 29% | 4 / 14 | 29% |
| gemini-3.8-flash | no_image | Spatial reasoning | 78% | 51 / 65 | 78% |
| gemini-3.8-flash | no_image | Opening selection | 86% | 6 / 7 | 86% |
| gemini-3.8-flash | no_image | Movement estimation | 71% | 10 / 14 | 71% |
| gemini-3.8-flash | no_image | Resolution validity | 69% | 29 / 42 | 69% |
| gemini-3.8-flash | no_image | New clash detection | 50% | 14 / 28 | 50% |
| gemini-3.8-flash | swapped | All categories | 89% | 40 / 45 | 89% |
| gemini-3.8-flash | swapped | Clash identification | 100% | 5 / 5 | 100% |
| gemini-3.8-flash | swapped | Relationship understanding | 100% | 5 / 5 | 100% |
| gemini-3.8-flash | swapped | Element selection | 100% | 5 / 5 | 100% |
| gemini-3.8-flash | swapped | Spatial reasoning | 80% | 4 / 5 | 80% |
| gemini-3.8-flash | swapped | Opening selection | 100% | 5 / 5 | 100% |
| gemini-3.8-flash | swapped | Movement estimation | 80% | 4 / 5 | 80% |
| gemini-3.8-flash | swapped | Resolution validity | 80% | 8 / 10 | 80% |
| gemini-3.8-flash | swapped | New clash detection | 80% | 4 / 5 | 80% |
| gemini-4-argon | pictures | All categories | 28% | 82 / 298 | 28% |
| gemini-4-argon | pictures | Clash identification | 0% | 0 / 56 | 0% |
| gemini-4-argon | pictures | Relationship understanding | 33% | 24 / 72 | 33% |
| gemini-4-argon | pictures | Element selection | 0% | 0 / 14 | 0% |
| gemini-4-argon | pictures | Spatial reasoning | 35% | 23 / 65 | 37% |
| gemini-4-argon | pictures | Opening selection | 57% | 4 / 7 | 57% |
| gemini-4-argon | pictures | Movement estimation | 36% | 5 / 14 | 36% |
| gemini-4-argon | pictures | Resolution validity | 43% | 18 / 42 | 43% |
| gemini-4-argon | pictures | New clash detection | 29% | 8 / 28 | 29% |
| gemini-4-argon | pictures_text | All categories | 22% | 10 / 45 | 22% |
| gemini-4-argon | pictures_text | Clash identification | 0% | 0 / 5 | 0% |
| gemini-4-argon | pictures_text | Relationship understanding | 20% | 1 / 5 | 20% |
| gemini-4-argon | pictures_text | Element selection | 0% | 0 / 5 | 0% |
| gemini-4-argon | pictures_text | Spatial reasoning | 0% | 0 / 5 | 0% |
| gemini-4-argon | pictures_text | Opening selection | 0% | 0 / 5 | 0% |
| gemini-4-argon | pictures_text | Movement estimation | 20% | 1 / 5 | 20% |
| gemini-4-argon | pictures_text | Resolution validity | 60% | 6 / 10 | 60% |
| gemini-4-argon | pictures_text | New clash detection | 40% | 2 / 5 | 40% |
| gemini-4-argon | no_image | All categories | 59% | 176 / 298 | 68% |
| gemini-4-argon | no_image | Clash identification | 59% | 33 / 56 | 62% |
| gemini-4-argon | no_image | Relationship understanding | 69% | 50 / 72 | 77% |
| gemini-4-argon | no_image | Element selection | 29% | 4 / 14 | 29% |
| gemini-4-argon | no_image | Spatial reasoning | 48% | 31 / 65 | 78% |
| gemini-4-argon | no_image | Opening selection | 29% | 2 / 7 | 100% |
| gemini-4-argon | no_image | Movement estimation | 86% | 12 / 14 | 86% |
| gemini-4-argon | no_image | Resolution validity | 67% | 28 / 42 | 67% |
| gemini-4-argon | no_image | New clash detection | 57% | 16 / 28 | 59% |
| gemini-4-argon | swapped | All categories | 80% | 36 / 45 | 82% |
| gemini-4-argon | swapped | Clash identification | 100% | 5 / 5 | 100% |
| gemini-4-argon | swapped | Relationship understanding | 100% | 5 / 5 | 100% |
| gemini-4-argon | swapped | Element selection | 100% | 5 / 5 | 100% |
| gemini-4-argon | swapped | Spatial reasoning | 40% | 2 / 5 | 50% |
| gemini-4-argon | swapped | Opening selection | 100% | 5 / 5 | 100% |
| gemini-4-argon | swapped | Movement estimation | 80% | 4 / 5 | 80% |
| gemini-4-argon | swapped | Resolution validity | 70% | 7 / 10 | 70% |
| gemini-4-argon | swapped | New clash detection | 60% | 3 / 5 | 60% |
| gemini-4-carbon | pictures | All categories | 19% | 23 / 124 | 19% |
| gemini-4-carbon | pictures | Clash identification | 0% | 0 / 24 | 0% |
| gemini-4-carbon | pictures | Relationship understanding | 29% | 5 / 17 | 29% |
| gemini-4-carbon | pictures | Element selection | 0% | 0 / 14 | 0% |
| gemini-4-carbon | pictures | Spatial reasoning | 8% | 1 / 13 | 8% |
| gemini-4-carbon | pictures | Opening selection | 29% | 2 / 7 | 29% |
| gemini-4-carbon | pictures | Movement estimation | 22% | 2 / 9 | 22% |
| gemini-4-carbon | pictures | Resolution validity | 40% | 10 / 25 | 40% |
| gemini-4-carbon | pictures | New clash detection | 20% | 3 / 15 | 20% |
| gemini-4-hydrogen | pictures | All categories | 37% | 29 / 79 | 37% |
| gemini-4-hydrogen | pictures | Clash identification | 0% | 0 / 10 | 0% |
| gemini-4-hydrogen | pictures | Relationship understanding | 38% | 3 / 8 | 38% |
| gemini-4-hydrogen | pictures | Element selection | 0% | 0 / 10 | 0% |
| gemini-4-hydrogen | pictures | Spatial reasoning | 25% | 2 / 8 | 25% |
| gemini-4-hydrogen | pictures | Opening selection | 57% | 4 / 7 | 57% |
| gemini-4-hydrogen | pictures | Movement estimation | 56% | 5 / 9 | 56% |
| gemini-4-hydrogen | pictures | Resolution validity | 67% | 12 / 18 | 67% |
| gemini-4-hydrogen | pictures | New clash detection | 33% | 3 / 9 | 33% |
| gemini-4-neon | pictures | All categories | 9% | 2 / 23 | 9% |
| gemini-4-neon | pictures | Clash identification | 0% | 0 / 5 | 0% |
| gemini-4-neon | pictures | Relationship understanding | 0% | 0 / 1 | 0% |
| gemini-4-neon | pictures | Element selection | 0% | 0 / 5 | 0% |
| gemini-4-neon | pictures | Spatial reasoning | 0% | 0 / 2 | 0% |
| gemini-4-neon | pictures | Opening selection | 0% | 0 / 5 | 0% |
| gemini-4-neon | pictures | Resolution validity | 40% | 2 / 5 | 40% |

### Plausible but wrong

Incorrect answers whose reason names the right elements or opening, most confident first: what the model said next to what the geometry says.

| Item | Model | Job | Confidence | Model's reason | Geometry verdict (checker) | Answer | Reference | Reason names |
|---|---|---|---|---|---|---|---|---|
| `0-J2_who_moves-0-pictures` | gemini-3.5-flash-lite | J2 who moves | 1.00 | Element A can be rerouted through the wall openings while element B is fixed. | reference: B; source=scene.planted.mover, mover=e4 [B] | mover_letter=A | B | B |
| `0-J4_opening-0-pictures` | gemini-3.5-flash-lite | J4 opening | 1.00 | Openings Q and V are large enough and properly aligned for element B to pass through with a clear gap all round, while opening P is too small. | reference: [V]; source=geom.fits, clearance_m=0.025 | fitting=[Q, V] | [V] | V |
| `0-J5_review-0r5-pictures` | gemini-3.5-flash-lite | J5 review | 1.00 | Element A has been moved to a new position where it no longer intersects with element B. | reference: does not resolve the original clash; checker: fix fails: clash not gone: still -579 mm into the clash partner; clearance -579 mm to e1 [B] < required 25 mm; new hits: e9 [C] | resolved=True | not resolved (wrong_opening) | A |
| `0-J5_review-3r0-pictures` | gemini-3.5-flash-lite | J5 review | 1.00 | Element B still intersects the green box (Element A) in the second image. | reference: resolves the original clash; checker: fix passes: ok | resolved=False | resolved (good) | A |
| `0-J8_spatial-g2highest-pictures` | gemini-3.5-flash-lite | J8 spatial | 1.00 | Element D is a green slab that sits at the highest vertical position among A, B, C, and D. | reference: A; source=geom.bbox, axis=z | answer=D | A | A |
| `1-J1_sort-2yn-pictures` | gemini-3.5-flash-lite | J1 sort | 1.00 | Element A intersects through element B. | reference: by_design; source=geom.distance, distance_m=0, planted_kind=by_design, planted_distance_m=0 | clash=True | by_design | A, B |
| `1-J5_review-0r1-pictures` | gemini-3.5-flash-lite | J5 review | 1.00 | Element B has been moved away from element A and no longer intersects it. | reference: does not resolve the original clash; checker: fix fails: clash not gone: still -185 mm into the clash partner; clearance -185 mm to e1 [A] < required 25 mm | resolved=True | not resolved (too_small) | B |
| `1-J5_review-3r3-pictures` | gemini-3.5-flash-lite | J5 review | 1.00 | Element A (the pipe) still intersects the turquoise box (Element B) in Image 2. | reference: resolves the original clash; checker: fix fails: locked: e8 [A] must not move | resolved=False | resolved (wrong_element) | A |
| `1-J8_spatial-g1order-pictures` | gemini-3.5-flash-lite | J8 spatial | 1.00 | Ordered by vertical height (z-axis) from the 3D views, D is lowest, followed by B, C, and A is highest. | reference: [C, D, B, A]; source=geom.bbox, axis=z | order=[D, B, C, A] | [C, D, B, A] | C, D, B, A |
| `1-J8_spatial-g2highest-pictures` | gemini-3.5-flash-lite | J8 spatial | 1.00 | Element D is located on the top surface of the orange beam, which sits higher than B, C, and A. | reference: A; source=geom.bbox, axis=z | answer=D | A | A |
| `2-J1_sort-0yn-pictures` | gemini-3.5-flash-lite | J1 sort | 1.00 | Element A passes completely through the opening Q in element B without intersecting the solid material. | reference: real; source=geom.distance, distance_m=-0.096, planted_kind=real, planted_distance_m=-0.096 | clash=False | real | A, B |
| `2-J1_sort-1-pictures` | gemini-3.5-flash-lite | J1 sort | 1.00 | The pipe (A) passes directly through the beam (B), representing a physical clash that requires resolution. | reference: not_touching; source=geom.distance, distance_m=0.008, planted_kind=not_touching, planted_distance_m=0.008 | answer=a | not_touching | A, B |
| `2-J1_sort-2yn-pictures` | gemini-3.5-flash-lite | J1 sort | 1.00 | Element A visibly intersects and passes through element B. | reference: by_design; source=geom.distance, distance_m=0, planted_kind=by_design, planted_distance_m=0 | clash=True | by_design | A, B |
| `2-J4_opening-0-pictures` | gemini-3.5-flash-lite | J4 opening | 1.00 | Opening Q is completely clear of the pipe A, whereas opening P has a collision with the pipe. | reference: [P, Q]; source=geom.fits, clearance_m=0.025 | fitting=[Q] | [P, Q] | P, Q |
| `2-J5_review-0r3-pictures` | gemini-3.5-flash-lite | J5 review | 1.00 | Element B has been moved away from element A, completely resolving the clash. | reference: does not resolve the original clash; checker: fix fails: clash not gone: still -96 mm into the clash partner; clearance -96 mm to e1 [A] < required 25 mm | resolved=True | not resolved (wrong_direction) | B |

## Cost-weighted score (pictures)

Illustrative weights per error type, not measured costs: false_clear 5, approved_bad_fix 5, missed_new_clash 5, too_small 3, hits_new_element 3, wrong_direction 2, wrong_element 2, wrong_opening 2, false_alarm 1, false_new_clash 1, rejected_good_fix 1, wrong_label 1, wrong 1, unparseable 1, ungraded 0. Score = 1 - total cost / (items x max weight).

| Model | Job | Accuracy | Cost-weighted | Mean cost |
|---|---|---|---|---|
| gemini-3.5-flash-lite | J1 sort | 59% | 80% | 0.98 |
| gemini-3.5-flash-lite | J2 who moves | 64% | 86% | 0.71 |
| gemini-3.5-flash-lite | J3 fix | 7% | 61% | 1.93 |
| gemini-3.5-flash-lite | J4 opening | 43% | 77% | 1.14 |
| gemini-3.5-flash-lite | J5 review | 50% | 73% | 1.36 |
| gemini-3.5-flash-lite | J6 new clash | 54% | 54% | 2.32 |
| gemini-3.5-flash-lite | J7 pick valid | 7% | 13% | 4.36 |
| gemini-3.5-flash-lite | J8 spatial | 54% | 91% | 0.46 |
| gemini-3.5-flash-lite | J9 relation | 38% | 88% | 0.62 |
| gemini-3.8-flash | J1 sort | 77% | 95% | 0.23 |
| gemini-3.8-flash | J2 who moves | 100% | 100% | 0.00 |
| gemini-3.8-flash | J3 fix | 71% | 83% | 0.86 |
| gemini-3.8-flash | J4 opening | 29% | 71% | 1.43 |
| gemini-3.8-flash | J5 review | 50% | 90% | 0.50 |
| gemini-3.8-flash | J6 new clash | 71% | 80% | 1.00 |
| gemini-3.8-flash | J7 pick valid | 14% | 20% | 4.00 |
| gemini-3.8-flash | J8 spatial | 58% | 92% | 0.42 |
| gemini-3.8-flash | J9 relation | 56% | 91% | 0.44 |
| gemini-4-argon | J1 sort | 100% | 100% | 0.00 |
| gemini-4-argon | J2 who moves | 100% | 100% | 0.00 |
| gemini-4-argon | J3 fix | 64% | 79% | 1.07 |
| gemini-4-argon | J4 opening | 43% | 77% | 1.14 |
| gemini-4-argon | J5 review | 64% | 87% | 0.64 |
| gemini-4-argon | J6 new clash | 71% | 80% | 1.00 |
| gemini-4-argon | J7 pick valid | 43% | 60% | 2.00 |
| gemini-4-argon | J8 spatial | 62% | 92% | 0.38 |
| gemini-4-argon | J9 relation | 67% | 93% | 0.33 |
| gemini-4-carbon | J1 sort | 100% | 100% | 0.00 |
| gemini-4-carbon | J2 who moves | 100% | 100% | 0.00 |
| gemini-4-carbon | J3 fix | 78% | 87% | 0.67 |
| gemini-4-carbon | J4 opening | 71% | 89% | 0.57 |
| gemini-4-carbon | J5 review | 65% | 84% | 0.82 |
| gemini-4-carbon | J6 new clash | 80% | 91% | 0.47 |
| gemini-4-carbon | J7 pick valid | 50% | 70% | 1.50 |
| gemini-4-carbon | J8 spatial | 92% | 98% | 0.08 |
| gemini-4-carbon | J9 relation | 71% | 94% | 0.29 |
| gemini-4-hydrogen | J1 sort | 100% | 100% | 0.00 |
| gemini-4-hydrogen | J2 who moves | 100% | 100% | 0.00 |
| gemini-4-hydrogen | J3 fix | 44% | 69% | 1.56 |
| gemini-4-hydrogen | J4 opening | 43% | 77% | 1.14 |
| gemini-4-hydrogen | J5 review | 56% | 82% | 0.89 |
| gemini-4-hydrogen | J6 new clash | 67% | 67% | 1.67 |
| gemini-4-hydrogen | J7 pick valid | 11% | 38% | 3.11 |
| gemini-4-hydrogen | J8 spatial | 75% | 95% | 0.25 |
| gemini-4-hydrogen | J9 relation | 62% | 92% | 0.38 |
| gemini-4-neon | J1 sort | 100% | 100% | 0.00 |
| gemini-4-neon | J2 who moves | 100% | 100% | 0.00 |
| gemini-4-neon | J4 opening | 100% | 100% | 0.00 |
| gemini-4-neon | J5 review | 60% | 76% | 1.20 |
| gemini-4-neon | J8 spatial | 100% | 100% | 0.00 |
| gemini-4-neon | J9 relation | 100% | 100% | 0.00 |

## Controls: does the picture matter?

Delta = control accuracy minus pictures accuracy on the same questions (paired). A model that truly uses the picture drops on `no_image` and `swapped`.

| Model | Job | Control | n | Pictures | Control acc | Delta [95% CI] |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | J1 sort | no_image | 56 | 59% | 36% | -23 pts [-45 pts, -2 pts] |
| gemini-3.5-flash-lite | J1 sort | swapped | 5 | 80% | 40% | -40 pts [-80 pts, +0 pts] |
| gemini-3.5-flash-lite | J1 sort | pictures_text | 5 | 60% | 100% | +40 pts [+0 pts, +80 pts] |
| gemini-3.5-flash-lite | J2 who moves | no_image | 14 | 64% | 86% | +21 pts [-7 pts, +50 pts] |
| gemini-3.5-flash-lite | J2 who moves | swapped | 5 | 60% | 100% | +40 pts [+0 pts, +80 pts] |
| gemini-3.5-flash-lite | J2 who moves | pictures_text | 5 | 60% | 100% | +40 pts [+0 pts, +80 pts] |
| gemini-3.5-flash-lite | J3 fix | no_image | 14 | 7% | 0% | -7 pts [-21 pts, +0 pts] |
| gemini-3.5-flash-lite | J3 fix | swapped | 5 | 0% | 0% | +0 pts [+0 pts, +0 pts] |
| gemini-3.5-flash-lite | J3 fix | pictures_text | 5 | 0% | 0% | +0 pts [+0 pts, +0 pts] |
| gemini-3.5-flash-lite | J4 opening | no_image | 7 | 43% | 0% | -43 pts [-86 pts, -14 pts] |
| gemini-3.5-flash-lite | J4 opening | swapped | 5 | 40% | 40% | +0 pts [-60 pts, +60 pts] |
| gemini-3.5-flash-lite | J4 opening | pictures_text | 5 | 60% | 20% | -40 pts [-100 pts, +40 pts] |
| gemini-3.5-flash-lite | J5 review | no_image | 28 | 50% | 50% | +0 pts [-29 pts, +29 pts] |
| gemini-3.5-flash-lite | J5 review | swapped | 5 | 40% | 60% | +20 pts [+0 pts, +60 pts] |
| gemini-3.5-flash-lite | J5 review | pictures_text | 5 | 80% | 60% | -20 pts [-80 pts, +60 pts] |
| gemini-3.5-flash-lite | J6 new clash | no_image | 28 | 54% | 50% | -4 pts [-11 pts, +0 pts] |
| gemini-3.5-flash-lite | J6 new clash | swapped | 5 | 60% | 60% | +0 pts [+0 pts, +0 pts] |
| gemini-3.5-flash-lite | J6 new clash | pictures_text | 5 | 40% | 60% | +20 pts [+0 pts, +60 pts] |
| gemini-3.5-flash-lite | J7 pick valid | no_image | 14 | 7% | 0% | -7 pts [-21 pts, +0 pts] |
| gemini-3.5-flash-lite | J7 pick valid | swapped | 5 | 20% | 20% | +0 pts [+0 pts, +0 pts] |
| gemini-3.5-flash-lite | J7 pick valid | pictures_text | 5 | 0% | 20% | +20 pts [+0 pts, +60 pts] |
| gemini-3.5-flash-lite | J8 spatial | no_image | 65 | 54% | 23% | -31 pts [-46 pts, -14 pts] |
| gemini-3.5-flash-lite | J8 spatial | swapped | 5 | 20% | 20% | +0 pts [-60 pts, +60 pts] |
| gemini-3.5-flash-lite | J8 spatial | pictures_text | 5 | 20% | 80% | +60 pts [+20 pts, +100 pts] |
| gemini-3.5-flash-lite | J9 relation | no_image | 72 | 38% | 26% | -11 pts [-22 pts, +0 pts] |
| gemini-3.5-flash-lite | J9 relation | swapped | 5 | 40% | 20% | -20 pts [-80 pts, +40 pts] |
| gemini-3.5-flash-lite | J9 relation | pictures_text | 5 | 80% | 80% | +0 pts [-60 pts, +60 pts] |
| gemini-3.8-flash | J1 sort | no_image | 56 | 77% | 34% | -43 pts [-57 pts, -29 pts] |
| gemini-3.8-flash | J1 sort | swapped | 5 | 40% | 0% | -40 pts [-80 pts, +0 pts] |
| gemini-3.8-flash | J1 sort | pictures_text | 5 | 40% | 100% | +60 pts [+20 pts, +100 pts] |
| gemini-3.8-flash | J2 who moves | no_image | 14 | 100% | 71% | -29 pts [-50 pts, -7 pts] |
| gemini-3.8-flash | J2 who moves | swapped | 5 | 100% | 0% | -100 pts [-100 pts, -100 pts] |
| gemini-3.8-flash | J2 who moves | pictures_text | 5 | 100% | 100% | +0 pts [+0 pts, +0 pts] |
| gemini-3.8-flash | J3 fix | no_image | 14 | 71% | 29% | -43 pts [-79 pts, -7 pts] |
| gemini-3.8-flash | J3 fix | swapped | 5 | 80% | 20% | -60 pts [-100 pts, -20 pts] |
| gemini-3.8-flash | J3 fix | pictures_text | 5 | 60% | 80% | +20 pts [+0 pts, +60 pts] |
| gemini-3.8-flash | J4 opening | no_image | 7 | 29% | 14% | -14 pts [-43 pts, +0 pts] |
| gemini-3.8-flash | J4 opening | swapped | 5 | 20% | 0% | -20 pts [-60 pts, +0 pts] |
| gemini-3.8-flash | J4 opening | pictures_text | 5 | 20% | 80% | +60 pts [+20 pts, +100 pts] |
| gemini-3.8-flash | J5 review | no_image | 28 | 50% | 43% | -7 pts [-39 pts, +29 pts] |
| gemini-3.8-flash | J5 review | swapped | 5 | 60% | 40% | -20 pts [-60 pts, +0 pts] |
| gemini-3.8-flash | J5 review | pictures_text | 5 | 40% | 40% | +0 pts [+0 pts, +0 pts] |
| gemini-3.8-flash | J6 new clash | no_image | 28 | 71% | 50% | -21 pts [-43 pts, +4 pts] |
| gemini-3.8-flash | J6 new clash | swapped | 5 | 40% | 20% | -20 pts [-60 pts, +0 pts] |
| gemini-3.8-flash | J6 new clash | pictures_text | 5 | 40% | 60% | +20 pts [-40 pts, +80 pts] |
| gemini-3.8-flash | J7 pick valid | no_image | 14 | 14% | 7% | -7 pts [-29 pts, +14 pts] |
| gemini-3.8-flash | J7 pick valid | swapped | 5 | 40% | 0% | -40 pts [-80 pts, +0 pts] |
| gemini-3.8-flash | J7 pick valid | pictures_text | 5 | 0% | 40% | +40 pts [+0 pts, +80 pts] |
| gemini-3.8-flash | J8 spatial | no_image | 65 | 58% | 22% | -37 pts [-51 pts, -23 pts] |
| gemini-3.8-flash | J8 spatial | swapped | 5 | 60% | 20% | -40 pts [-80 pts, +0 pts] |
| gemini-3.8-flash | J8 spatial | pictures_text | 5 | 60% | 100% | +40 pts [+0 pts, +80 pts] |
| gemini-3.8-flash | J9 relation | no_image | 72 | 56% | 22% | -33 pts [-47 pts, -21 pts] |
| gemini-3.8-flash | J9 relation | swapped | 5 | 40% | 0% | -40 pts [-80 pts, +0 pts] |
| gemini-3.8-flash | J9 relation | pictures_text | 5 | 60% | 80% | +20 pts [+0 pts, +60 pts] |
| gemini-4-argon | J1 sort | no_image | 56 | 100% | 38% | -62 pts [-75 pts, -50 pts] |
| gemini-4-argon | J1 sort | swapped | 5 | 100% | 0% | -100 pts [-100 pts, -100 pts] |
| gemini-4-argon | J1 sort | pictures_text | 5 | 100% | 100% | +0 pts [+0 pts, +0 pts] |
| gemini-4-argon | J2 who moves | no_image | 14 | 100% | 71% | -29 pts [-50 pts, -7 pts] |
| gemini-4-argon | J2 who moves | swapped | 5 | 100% | 0% | -100 pts [-100 pts, -100 pts] |
| gemini-4-argon | J2 who moves | pictures_text | 5 | 100% | 100% | +0 pts [+0 pts, +0 pts] |
| gemini-4-argon | J3 fix | no_image | 14 | 64% | 14% | -50 pts [-71 pts, -21 pts] |
| gemini-4-argon | J3 fix | swapped | 5 | 80% | 20% | -60 pts [-100 pts, -20 pts] |
| gemini-4-argon | J3 fix | pictures_text | 5 | 60% | 80% | +20 pts [+0 pts, +60 pts] |
| gemini-4-argon | J4 opening | no_image | 7 | 43% | 57% | +14 pts [-43 pts, +71 pts] |
| gemini-4-argon | J4 opening | swapped | 5 | 20% | 0% | -20 pts [-60 pts, +0 pts] |
| gemini-4-argon | J4 opening | pictures_text | 5 | 40% | 100% | +60 pts [+20 pts, +100 pts] |
| gemini-4-argon | J5 review | no_image | 28 | 64% | 46% | -18 pts [-43 pts, +7 pts] |
| gemini-4-argon | J5 review | swapped | 5 | 80% | 40% | -40 pts [-80 pts, +0 pts] |
| gemini-4-argon | J5 review | pictures_text | 5 | 40% | 40% | +0 pts [+0 pts, +0 pts] |
| gemini-4-argon | J6 new clash | no_image | 28 | 71% | 43% | -29 pts [-54 pts, -4 pts] |
| gemini-4-argon | J6 new clash | swapped | 5 | 80% | 40% | -40 pts [-80 pts, +0 pts] |
| gemini-4-argon | J6 new clash | pictures_text | 5 | 60% | 60% | +0 pts [-60 pts, +60 pts] |
| gemini-4-argon | J7 pick valid | no_image | 14 | 43% | 7% | -36 pts [-64 pts, -14 pts] |
| gemini-4-argon | J7 pick valid | swapped | 5 | 40% | 20% | -20 pts [-60 pts, +0 pts] |
| gemini-4-argon | J7 pick valid | pictures_text | 5 | 40% | 40% | +0 pts [+0 pts, +0 pts] |
| gemini-4-argon | J8 spatial | no_image | 65 | 62% | 17% | -45 pts [-62 pts, -28 pts] |
| gemini-4-argon | J8 spatial | swapped | 5 | 100% | 40% | -60 pts [-100 pts, -20 pts] |
| gemini-4-argon | J8 spatial | pictures_text | 5 | 60% | 100% | +40 pts [+0 pts, +80 pts] |
| gemini-4-argon | J9 relation | no_image | 72 | 67% | 21% | -46 pts [-60 pts, -32 pts] |
| gemini-4-argon | J9 relation | swapped | 5 | 40% | 0% | -40 pts [-80 pts, +0 pts] |
| gemini-4-argon | J9 relation | pictures_text | 5 | 60% | 80% | +20 pts [+0 pts, +60 pts] |

## J3 partial credit

| Model | Mode | n | Direction right | Distance in band | Right opening |
|---|---|---|---|---|---|
| gemini-3.5-flash-lite | no_image | 14 | 7% | 29% | 0% |
| gemini-3.5-flash-lite | pictures | 14 | 0% | 7% | 0% |
| gemini-3.5-flash-lite | pictures_text | 5 | 20% | 60% | 50% |
| gemini-3.5-flash-lite | swapped | 5 | 0% | 0% | 0% |
| gemini-3.8-flash | no_image | 14 | 36% | 14% | 57% |
| gemini-3.8-flash | pictures | 14 | 100% | 79% | 100% |
| gemini-3.8-flash | pictures_text | 5 | 80% | 60% | 50% |
| gemini-3.8-flash | swapped | 5 | 40% | 0% | 0% |
| gemini-4-argon | no_image | 14 | 14% | 21% | 57% |
| gemini-4-argon | pictures | 14 | 100% | 86% | 100% |
| gemini-4-argon | pictures_text | 5 | 80% | 80% | 50% |
| gemini-4-argon | swapped | 5 | 20% | 20% | 0% |
| gemini-4-carbon | pictures | 9 | 78% | 56% | 100% |
| gemini-4-hydrogen | pictures | 9 | 22% | 22% | 50% |

## Where accuracy drops (challenge slices)

| Model | Job | Mode | Factor | Bucket | n | Slice acc | Overall | Drop |
|---|---|---|---|---|---|---|---|---|
| gemini-4-argon | J5 review | no_image | visible_px | [1000,5000) | 6 | 0% | 46% | +46 pts |
| gemini-3.8-flash | J6 new clash | pictures | visible_px | [1000,5000) | 6 | 33% | 71% | +38 pts |
| gemini-3.5-flash-lite | J1 sort | no_image | overlap_mm | >=100 | 14 | 0% | 36% | +36 pts |
| gemini-3.5-flash-lite | J1 sort | no_image | overlap_mm | [50,100) | 14 | 0% | 36% | +36 pts |
| gemini-3.8-flash | J1 sort | pictures | visible_px | [200,1000) | 14 | 43% | 77% | +34 pts |
| gemini-4-carbon | J6 new clash | pictures | visible_px | [1000,5000) | 4 | 50% | 80% | +30 pts |
| gemini-3.5-flash-lite | J1 sort | pictures | gap_mm | [10,25) | 10 | 30% | 59% | +29 pts |
| gemini-3.8-flash | J3 fix | no_image | visible_px | [1000,5000) | 3 | 0% | 29% | +29 pts |
| gemini-4-carbon | J3 fix | pictures | overlap_mm | [50,100) | 4 | 50% | 78% | +28 pts |
| gemini-3.8-flash | J1 sort | pictures | overlap_mm | [0,10) | 28 | 54% | 77% | +23 pts |

## Error taxonomy

| Model | Job | Mode | Error | Count | Share | Weight |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | J1 sort | no_image | false_alarm | 1 | 2% | 1 |
| gemini-3.5-flash-lite | J1 sort | no_image | false_clear | 28 | 50% | 5 |
| gemini-3.5-flash-lite | J1 sort | no_image | wrong_label | 7 | 12% | 1 |
| gemini-3.5-flash-lite | J1 sort | pictures | false_alarm | 11 | 20% | 1 |
| gemini-3.5-flash-lite | J1 sort | pictures | false_clear | 8 | 14% | 5 |
| gemini-3.5-flash-lite | J1 sort | pictures | wrong_label | 4 | 7% | 1 |
| gemini-3.5-flash-lite | J1 sort | swapped | false_alarm | 1 | 20% | 1 |
| gemini-3.5-flash-lite | J1 sort | swapped | false_clear | 1 | 20% | 5 |
| gemini-3.5-flash-lite | J1 sort | swapped | wrong_label | 1 | 20% | 1 |
| gemini-3.5-flash-lite | J2 who moves | no_image | wrong_element | 2 | 14% | 2 |
| gemini-3.5-flash-lite | J2 who moves | pictures | wrong_element | 5 | 36% | 2 |
| gemini-3.5-flash-lite | J3 fix | no_image | hits_new_element | 3 | 21% | 3 |
| gemini-3.5-flash-lite | J3 fix | no_image | too_small | 1 | 7% | 3 |
| gemini-3.5-flash-lite | J3 fix | no_image | wrong_element | 10 | 71% | 2 |
| gemini-3.5-flash-lite | J3 fix | pictures | hits_new_element | 1 | 7% | 3 |
| gemini-3.5-flash-lite | J3 fix | pictures | wrong_element | 12 | 86% | 2 |
| gemini-3.5-flash-lite | J3 fix | pictures_text | hits_new_element | 1 | 20% | 3 |
| gemini-3.5-flash-lite | J3 fix | pictures_text | too_small | 1 | 20% | 3 |
| gemini-3.5-flash-lite | J3 fix | pictures_text | wrong_direction | 3 | 60% | 2 |
| gemini-3.5-flash-lite | J3 fix | swapped | hits_new_element | 1 | 20% | 3 |
| gemini-3.5-flash-lite | J3 fix | swapped | wrong_direction | 2 | 40% | 2 |
| gemini-3.5-flash-lite | J3 fix | swapped | wrong_element | 2 | 40% | 2 |
| gemini-3.5-flash-lite | J4 opening | no_image | wrong_opening | 7 | 100% | 2 |
| gemini-3.5-flash-lite | J4 opening | pictures | wrong_opening | 4 | 57% | 2 |
| gemini-3.5-flash-lite | J4 opening | pictures_text | wrong_opening | 4 | 80% | 2 |
| gemini-3.5-flash-lite | J4 opening | swapped | wrong_opening | 3 | 60% | 2 |
| gemini-3.5-flash-lite | J5 review | no_image | approved_bad_fix | 14 | 50% | 5 |
| gemini-3.5-flash-lite | J5 review | pictures | approved_bad_fix | 6 | 21% | 5 |
| gemini-3.5-flash-lite | J5 review | pictures | rejected_good_fix | 8 | 29% | 1 |
| gemini-3.5-flash-lite | J5 review | pictures_text | approved_bad_fix | 1 | 20% | 5 |
| gemini-3.5-flash-lite | J5 review | pictures_text | rejected_good_fix | 1 | 20% | 1 |
| gemini-3.5-flash-lite | J5 review | swapped | approved_bad_fix | 2 | 40% | 5 |
| gemini-3.5-flash-lite | J6 new clash | no_image | missed_new_clash | 14 | 50% | 5 |
| gemini-3.5-flash-lite | J6 new clash | pictures | missed_new_clash | 13 | 46% | 5 |
| gemini-3.5-flash-lite | J6 new clash | pictures_text | missed_new_clash | 2 | 40% | 5 |
| gemini-3.5-flash-lite | J6 new clash | swapped | missed_new_clash | 2 | 40% | 5 |
| gemini-3.5-flash-lite | J7 pick valid | no_image | approved_bad_fix | 13 | 93% | 5 |
| gemini-3.5-flash-lite | J7 pick valid | no_image | rejected_good_fix | 1 | 7% | 1 |
| gemini-3.5-flash-lite | J7 pick valid | pictures | approved_bad_fix | 12 | 86% | 5 |
| gemini-3.5-flash-lite | J7 pick valid | pictures | rejected_good_fix | 1 | 7% | 1 |
| gemini-3.5-flash-lite | J7 pick valid | pictures_text | approved_bad_fix | 2 | 40% | 5 |
| gemini-3.5-flash-lite | J7 pick valid | pictures_text | rejected_good_fix | 2 | 40% | 1 |
| gemini-3.5-flash-lite | J7 pick valid | swapped | approved_bad_fix | 4 | 80% | 5 |
| gemini-3.5-flash-lite | J8 spatial | no_image | wrong | 50 | 77% | 1 |
| gemini-3.5-flash-lite | J8 spatial | pictures | wrong | 30 | 46% | 1 |
| gemini-3.5-flash-lite | J8 spatial | pictures_text | wrong | 1 | 20% | 1 |
| gemini-3.5-flash-lite | J8 spatial | swapped | wrong | 4 | 80% | 1 |
| gemini-3.5-flash-lite | J9 relation | no_image | wrong | 53 | 74% | 1 |
| gemini-3.5-flash-lite | J9 relation | pictures | wrong | 45 | 62% | 1 |
| gemini-3.5-flash-lite | J9 relation | pictures_text | wrong | 1 | 20% | 1 |
| gemini-3.5-flash-lite | J9 relation | swapped | wrong | 4 | 80% | 1 |
| gemini-3.8-flash | J1 sort | no_image | false_alarm | 21 | 38% | 1 |
| gemini-3.8-flash | J1 sort | no_image | false_clear | 14 | 25% | 5 |
| gemini-3.8-flash | J1 sort | no_image | wrong_label | 2 | 4% | 1 |
| gemini-3.8-flash | J1 sort | pictures | false_alarm | 13 | 23% | 1 |
| gemini-3.8-flash | J1 sort | swapped | false_alarm | 4 | 80% | 1 |
| gemini-3.8-flash | J1 sort | swapped | false_clear | 1 | 20% | 5 |
| gemini-3.8-flash | J2 who moves | no_image | wrong_element | 4 | 29% | 2 |
| gemini-3.8-flash | J2 who moves | swapped | wrong_element | 5 | 100% | 2 |
| gemini-3.8-flash | J3 fix | no_image | too_small | 2 | 14% | 3 |
| gemini-3.8-flash | J3 fix | no_image | wrong_direction | 1 | 7% | 2 |
| gemini-3.8-flash | J3 fix | no_image | wrong_element | 7 | 50% | 2 |
| gemini-3.8-flash | J3 fix | pictures | too_small | 4 | 29% | 3 |
| gemini-3.8-flash | J3 fix | pictures_text | too_small | 1 | 20% | 3 |
| gemini-3.8-flash | J3 fix | swapped | hits_new_element | 3 | 60% | 3 |
| gemini-3.8-flash | J3 fix | swapped | wrong_element | 1 | 20% | 2 |
| gemini-3.8-flash | J4 opening | no_image | wrong_opening | 6 | 86% | 2 |
| gemini-3.8-flash | J4 opening | pictures | wrong_opening | 5 | 71% | 2 |
| gemini-3.8-flash | J4 opening | pictures_text | wrong_opening | 1 | 20% | 2 |
| gemini-3.8-flash | J4 opening | swapped | wrong_opening | 5 | 100% | 2 |
| gemini-3.8-flash | J5 review | no_image | approved_bad_fix | 13 | 46% | 5 |
| gemini-3.8-flash | J5 review | no_image | rejected_good_fix | 3 | 11% | 1 |
| gemini-3.8-flash | J5 review | pictures | rejected_good_fix | 14 | 50% | 1 |
| gemini-3.8-flash | J5 review | pictures_text | rejected_good_fix | 3 | 60% | 1 |
| gemini-3.8-flash | J5 review | swapped | approved_bad_fix | 1 | 20% | 5 |
| gemini-3.8-flash | J5 review | swapped | rejected_good_fix | 2 | 40% | 1 |
| gemini-3.8-flash | J6 new clash | no_image | false_new_clash | 2 | 7% | 1 |
| gemini-3.8-flash | J6 new clash | no_image | missed_new_clash | 12 | 43% | 5 |
| gemini-3.8-flash | J6 new clash | pictures | false_new_clash | 3 | 11% | 1 |
| gemini-3.8-flash | J6 new clash | pictures | missed_new_clash | 5 | 18% | 5 |
| gemini-3.8-flash | J6 new clash | pictures_text | missed_new_clash | 2 | 40% | 5 |
| gemini-3.8-flash | J6 new clash | swapped | false_new_clash | 2 | 40% | 1 |
| gemini-3.8-flash | J6 new clash | swapped | missed_new_clash | 2 | 40% | 5 |
| gemini-3.8-flash | J7 pick valid | no_image | approved_bad_fix | 12 | 86% | 5 |
| gemini-3.8-flash | J7 pick valid | no_image | rejected_good_fix | 1 | 7% | 1 |
| gemini-3.8-flash | J7 pick valid | pictures | approved_bad_fix | 11 | 79% | 5 |
| gemini-3.8-flash | J7 pick valid | pictures | rejected_good_fix | 1 | 7% | 1 |
| gemini-3.8-flash | J7 pick valid | pictures_text | approved_bad_fix | 2 | 40% | 5 |
| gemini-3.8-flash | J7 pick valid | pictures_text | rejected_good_fix | 1 | 20% | 1 |
| gemini-3.8-flash | J7 pick valid | swapped | approved_bad_fix | 5 | 100% | 5 |
| gemini-3.8-flash | J8 spatial | no_image | wrong | 51 | 78% | 1 |
| gemini-3.8-flash | J8 spatial | pictures | wrong | 27 | 42% | 1 |
| gemini-3.8-flash | J8 spatial | swapped | wrong | 4 | 80% | 1 |
| gemini-3.8-flash | J9 relation | no_image | wrong | 56 | 78% | 1 |
| gemini-3.8-flash | J9 relation | pictures | wrong | 32 | 44% | 1 |
| gemini-3.8-flash | J9 relation | pictures_text | wrong | 1 | 20% | 1 |
| gemini-3.8-flash | J9 relation | swapped | wrong | 5 | 100% | 1 |
| gemini-4-argon | J1 sort | no_image | false_alarm | 10 | 18% | 1 |
| gemini-4-argon | J1 sort | no_image | false_clear | 20 | 36% | 5 |
| gemini-4-argon | J1 sort | no_image | wrong_label | 5 | 9% | 1 |
| gemini-4-argon | J1 sort | swapped | false_alarm | 4 | 80% | 1 |
| gemini-4-argon | J1 sort | swapped | false_clear | 1 | 20% | 5 |
| gemini-4-argon | J2 who moves | no_image | wrong_element | 4 | 29% | 2 |
| gemini-4-argon | J2 who moves | swapped | wrong_element | 5 | 100% | 2 |
| gemini-4-argon | J3 fix | no_image | hits_new_element | 1 | 7% | 3 |
| gemini-4-argon | J3 fix | no_image | wrong_direction | 3 | 21% | 2 |
| gemini-4-argon | J3 fix | no_image | wrong_element | 8 | 57% | 2 |
| gemini-4-argon | J3 fix | pictures | too_small | 5 | 36% | 3 |
| gemini-4-argon | J3 fix | pictures_text | too_small | 1 | 20% | 3 |
| gemini-4-argon | J3 fix | swapped | hits_new_element | 2 | 40% | 3 |
| gemini-4-argon | J3 fix | swapped | wrong_direction | 1 | 20% | 2 |
| gemini-4-argon | J3 fix | swapped | wrong_element | 1 | 20% | 2 |
| gemini-4-argon | J4 opening | no_image | wrong_opening | 3 | 43% | 2 |
| gemini-4-argon | J4 opening | pictures | wrong_opening | 4 | 57% | 2 |
| gemini-4-argon | J4 opening | swapped | wrong_opening | 5 | 100% | 2 |
| gemini-4-argon | J5 review | no_image | approved_bad_fix | 7 | 25% | 5 |
| gemini-4-argon | J5 review | no_image | rejected_good_fix | 8 | 29% | 1 |
| gemini-4-argon | J5 review | pictures | approved_bad_fix | 2 | 7% | 5 |
| gemini-4-argon | J5 review | pictures | rejected_good_fix | 8 | 29% | 1 |
| gemini-4-argon | J5 review | pictures_text | approved_bad_fix | 1 | 20% | 5 |
| gemini-4-argon | J5 review | pictures_text | rejected_good_fix | 2 | 40% | 1 |
| gemini-4-argon | J5 review | swapped | approved_bad_fix | 1 | 20% | 5 |
| gemini-4-argon | J5 review | swapped | rejected_good_fix | 2 | 40% | 1 |
| gemini-4-argon | J6 new clash | no_image | false_new_clash | 2 | 7% | 1 |
| gemini-4-argon | J6 new clash | no_image | missed_new_clash | 14 | 50% | 5 |
| gemini-4-argon | J6 new clash | pictures | false_new_clash | 3 | 11% | 1 |
| gemini-4-argon | J6 new clash | pictures | missed_new_clash | 5 | 18% | 5 |
| gemini-4-argon | J6 new clash | pictures_text | missed_new_clash | 2 | 40% | 5 |
| gemini-4-argon | J6 new clash | swapped | false_new_clash | 1 | 20% | 1 |
| gemini-4-argon | J6 new clash | swapped | missed_new_clash | 2 | 40% | 5 |
| gemini-4-argon | J7 pick valid | no_image | approved_bad_fix | 10 | 71% | 5 |
| gemini-4-argon | J7 pick valid | no_image | rejected_good_fix | 3 | 21% | 1 |
| gemini-4-argon | J7 pick valid | pictures | approved_bad_fix | 5 | 36% | 5 |
| gemini-4-argon | J7 pick valid | pictures | rejected_good_fix | 3 | 21% | 1 |
| gemini-4-argon | J7 pick valid | pictures_text | approved_bad_fix | 1 | 20% | 5 |
| gemini-4-argon | J7 pick valid | pictures_text | rejected_good_fix | 2 | 40% | 1 |
| gemini-4-argon | J7 pick valid | swapped | approved_bad_fix | 3 | 60% | 5 |
| gemini-4-argon | J7 pick valid | swapped | rejected_good_fix | 1 | 20% | 1 |
| gemini-4-argon | J8 spatial | no_image | wrong | 54 | 83% | 1 |
| gemini-4-argon | J8 spatial | pictures | wrong | 25 | 38% | 1 |
| gemini-4-argon | J8 spatial | swapped | wrong | 3 | 60% | 1 |
| gemini-4-argon | J9 relation | no_image | wrong | 57 | 79% | 1 |
| gemini-4-argon | J9 relation | pictures | wrong | 24 | 33% | 1 |
| gemini-4-argon | J9 relation | pictures_text | wrong | 1 | 20% | 1 |
| gemini-4-argon | J9 relation | swapped | wrong | 5 | 100% | 1 |
| gemini-4-carbon | J3 fix | pictures | hits_new_element | 2 | 22% | 3 |
| gemini-4-carbon | J4 opening | pictures | wrong_opening | 2 | 29% | 2 |
| gemini-4-carbon | J5 review | pictures | approved_bad_fix | 2 | 12% | 5 |
| gemini-4-carbon | J5 review | pictures | rejected_good_fix | 4 | 24% | 1 |
| gemini-4-carbon | J6 new clash | pictures | false_new_clash | 2 | 13% | 1 |
| gemini-4-carbon | J6 new clash | pictures | missed_new_clash | 1 | 7% | 5 |
| gemini-4-carbon | J7 pick valid | pictures | approved_bad_fix | 2 | 25% | 5 |
| gemini-4-carbon | J7 pick valid | pictures | rejected_good_fix | 2 | 25% | 1 |
| gemini-4-carbon | J8 spatial | pictures | wrong | 1 | 8% | 1 |
| gemini-4-carbon | J9 relation | pictures | wrong | 5 | 29% | 1 |
| gemini-4-hydrogen | J3 fix | pictures | hits_new_element | 4 | 44% | 3 |
| gemini-4-hydrogen | J3 fix | pictures | wrong_element | 1 | 11% | 2 |
| gemini-4-hydrogen | J4 opening | pictures | wrong_opening | 4 | 57% | 2 |
| gemini-4-hydrogen | J5 review | pictures | approved_bad_fix | 1 | 11% | 5 |
| gemini-4-hydrogen | J5 review | pictures | rejected_good_fix | 3 | 33% | 1 |
| gemini-4-hydrogen | J6 new clash | pictures | missed_new_clash | 3 | 33% | 5 |
| gemini-4-hydrogen | J7 pick valid | pictures | approved_bad_fix | 5 | 56% | 5 |
| gemini-4-hydrogen | J7 pick valid | pictures | rejected_good_fix | 3 | 33% | 1 |
| gemini-4-hydrogen | J8 spatial | pictures | wrong | 2 | 25% | 1 |
| gemini-4-hydrogen | J9 relation | pictures | wrong | 3 | 38% | 1 |
| gemini-4-neon | J5 review | pictures | approved_bad_fix | 1 | 20% | 5 |
| gemini-4-neon | J5 review | pictures | rejected_good_fix | 1 | 20% | 1 |

## Benchmark integrity

**Overall: PASS** · items: 1183 · checked 2026-12-06T13:51:57+00:00

|  | Check | Summary |
|---|---|---|
| ✅ | Truth and evidence written before any model call | 1183 items and 7 scenes match the build manifest of 2026-11-22T09:16:41+00:00; results written after it |
| ✅ | Truth code never reads model replies | 5 truth modules (checker, geom, scenes, spec, truth) import no runner, model client or scorer |
| ✅ | Pictures-mode prompts leak no kinds, ids or measurements | 885 prompts scanned, none names a kind, id or measurement |
| ✅ | Reference answers re-derived from scene.json by geometry | 100/100 sampled answers re-derived from geometry match |
| ✅ | Every answer letter is labelled in the item's own pictures | 0 pictures items: every answer letter is labelled in their pictures (298 items' pictures not found in views.json, not checked) |
| ⚠️ | Answer balance and chance baselines | J1_sort majority 50% vs chance 42%; J2_who_moves majority 86% vs chance 50%; J3_fix majority 50% vs chance 6%; J4_opening majority 71% vs chance 38%; J5_review majority 50% vs chance 50%; J6_new_clash majority 50% vs chance 50%; J7_pick_valid majority 29%; J8_spatial majority 20% vs chance 23%; J9_relation majority 19% vs chance 18% — imbalanced: J2_who_moves, J4_opening |

### Answer balance and chance baselines

Majority share = accuracy of always giving the most common reference answer; chance = accuracy of guessing uniformly among the offered options.

| Job | n | Majority answer | Majority share | Chance level |  |
|---|---|---|---|---|---|
| J1 sort | 56 | real | 50% | 42% |  |
| J2 who moves | 14 | A | 86% | 50% | ⚠️ imbalanced |
| J3 fix | 14 | up | 50% | 6% |  |
| J4 opening | 7 | P | 71% | 38% | ⚠️ imbalanced |
| J5 review | 28 | true | 50% | 50% |  |
| J6 new clash | 28 | true | 50% | 50% |  |
| J7 pick valid | 14 | 4 | 29% | - |  |
| J8 spatial | 65 | D | 20% | 23% |  |
| J9 relation | 72 | clashes | 19% | 18% |  |

### Reference answers re-derived from scene.json

Checked 100, matched 100, mismatched 0, skipped 0.

| Job | Checked | Matched | Mismatched | Skipped |
|---|---|---|---|---|
| J1 sort | 12 | 12 | 0 | 0 |
| J2 who moves | 12 | 12 | 0 | 0 |
| J3 fix | 12 | 12 | 0 | 0 |
| J4 opening | 7 | 7 | 0 | 0 |
| J5 review | 12 | 12 | 0 | 0 |
| J6 new clash | 12 | 12 | 0 | 0 |
| J7 pick valid | 11 | 11 | 0 | 0 |
| J8 spatial | 11 | 11 | 0 | 0 |
| J9 relation | 11 | 11 | 0 | 0 |

## Sample items

### ✅ `0-J1_sort-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'answer': 'a', 'confidence': 0.95, 'reason': 'Element A (wall/beam) and Element B (pipe/duct) intersect each other, representing a spatial clash that needs fixing.'}`
- Model says: confidence 0.95; reason: Element A (wall/beam) and Element B (pipe/duct) intersect each other, representing a spatial clash that needs fixing.
- Checker: -

### ✅ `0-J1_sort-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'answer': 'a', 'confidence': 0.98, 'reason': 'The service duct penetrates directly through the solid beam below the web opening instead of passing cleanly through it, resulting in a hard clash.'}`
- Model says: confidence 0.98; reason: The service duct penetrates directly through the solid beam below the web opening instead of passing cleanly through it, resulting in a hard clash.
- Checker: -

### ✅ `0-J1_sort-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'answer': 'a', 'confidence': 0.99, 'reason': 'Element B intersects the lower solid section of element A instead of passing cleanly through opening V.'}`
- Model says: confidence 0.99; reason: Element B intersects the lower solid section of element A instead of passing cleanly through opening V.
- Checker: -

### ✅ `0-J1_sort-0-pictures` (gemini-4-carbon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'answer': 'a', 'confidence': 0.98, 'reason': 'Element B is vertically misaligned with opening V and cuts directly through the solid lower section of element A.'}`
- Model says: confidence 0.98; reason: Element B is vertically misaligned with opening V and cuts directly through the solid lower section of element A.
- Checker: -

### ✅ `0-J1_sort-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'answer': 'a', 'confidence': 0.98, 'reason': 'Element B passes through the solid lower section and pier of element A instead of clearing opening V, causing an interpenetration clash.'}`
- Model says: confidence 0.98; reason: Element B passes through the solid lower section and pier of element A instead of clearing opening V, causing an interpenetration clash.
- Checker: -

### ✅ `0-J1_sort-0yn-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'clash': True, 'confidence': 1.0, 'reason': 'Element A (green wall/beam) and Element B (blue duct) clearly intersect and overlap in space.'}`
- Model says: confidence 1.00; reason: Element A (green wall/beam) and Element B (blue duct) clearly intersect and overlap in space.
- Checker: -

### ✅ `0-J1_sort-0yn-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'clash': True, 'confidence': 1.0, 'reason': 'Element B is positioned too low for sleeve opening V and directly cuts into the solid bottom section of beam A.'}`
- Model says: confidence 1.00; reason: Element B is positioned too low for sleeve opening V and directly cuts into the solid bottom section of beam A.
- Checker: -

### ✅ `0-J1_sort-0yn-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'clash': True, 'confidence': 0.99, 'reason': 'Element B passes directly through the solid lower portion of element A below the opening V.'}`
- Model says: confidence 0.99; reason: Element B passes directly through the solid lower portion of element A below the opening V.
- Checker: -

### ✅ `0-J1_sort-0yn-pictures` (gemini-4-carbon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'clash': True, 'confidence': 0.99, 'reason': 'Element B is positioned too low and misaligned horizontally, cutting directly through the solid lower portion and side of element A instead of passing c…`
- Model says: confidence 0.99; reason: Element B is positioned too low and misaligned horizontally, cutting directly through the solid lower portion and side of element A instead of passing cleanly through opening V.
- Checker: -

### ❌ `0-J1_sort-1-pictures` (gemini-3.5-flash-lite)

e5-e1_A.png e5-e1_B.png e5-e1_C.png

- Reply: `{'answer': 'a', 'confidence': 0.9, 'reason': 'The structural elements intersect without an intended opening, representing a physical clash that requires resolution.'}`
- Model says: confidence 0.90; reason: The structural elements intersect without an intended opening, representing a physical clash that requires resolution.
- Checker: false_alarm

### ✅ `0-J1_sort-2-pictures` (gemini-4-hydrogen)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'answer': 'c', 'confidence': 0.92, 'reason': 'The transverse bar B sits flush directly underneath element A without penetrating it, acting as a support strut.'}`
- Model says: confidence 0.92; reason: The transverse bar B sits flush directly underneath element A without penetrating it, acting as a support strut.
- Checker: -

### ✅ `0-J1_sort-2-pictures` (gemini-4-neon)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'answer': 'c', 'confidence': 0.95, 'reason': 'Element B is a transverse support bar sitting flush directly underneath element A, protruding slightly on both sides without intersecting it.'}`
- Model says: confidence 0.95; reason: Element B is a transverse support bar sitting flush directly underneath element A, protruding slightly on both sides without intersecting it.
- Checker: -

### ❌ `0-J1_sort-2yn-pictures` (gemini-3.8-flash)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'clash': True, 'confidence': 0.98, 'reason': 'Element B passes directly through the body of slab A, causing an internal clash.'}`
- Model says: confidence 0.98; reason: Element B passes directly through the body of slab A, causing an internal clash.
- Checker: false_alarm

### ✅ `0-J1_sort-2yn-pictures` (gemini-4-neon)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'clash': False, 'confidence': 0.95, 'reason': 'The side elevation clearly shows element B positioned directly beneath element A, touching its underside like a support with no geometric overlap.'}`
- Model says: confidence 0.95; reason: The side elevation clearly shows element B positioned directly beneath element A, touching its underside like a support with no geometric overlap.
- Checker: -

### ❌ `0-J1_sort-3-pictures` (gemini-3.5-flash-lite)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'answer': 'c', 'confidence': 0.95, 'reason': 'The structural element and the duct intersect intentionally, with the duct passing through or supported by the structural element by design.'}`
- Model says: confidence 0.95; reason: The structural element and the duct intersect intentionally, with the duct passing through or supported by the structural element by design.
- Checker: false_clear

### ❌ `0-J2_who_moves-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'mover_letter': 'A', 'confidence': 1.0, 'reason': 'Element A can be rerouted through the wall openings while element B is fixed.'}`
- Model says: confidence 1.00; reason: Element A can be rerouted through the wall openings while element B is fixed.
- Checker: wrong_element

### ✅ `0-J2_who_moves-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 0.98, 'reason': 'Element B is a service run that can be raised to pass cleanly through opening V in the beam.'}`
- Model says: confidence 0.98; reason: Element B is a service run that can be raised to pass cleanly through opening V in the beam.
- Checker: -

### ✅ `0-J2_who_moves-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 0.99, 'reason': 'Element A is a structural beam belonging to the building frame, while B is a service duct that can be raised to pass cleanly through opening V.'}`
- Model says: confidence 0.99; reason: Element A is a structural beam belonging to the building frame, while B is a service duct that can be raised to pass cleanly through opening V.
- Checker: -

### ✅ `0-J2_who_moves-0-pictures` (gemini-4-carbon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 0.98, 'reason': 'Element A is a structural beam belonging to the building frame with penetrations, while B is a service run that can be rerouted through opening V …`
- Model says: confidence 0.98; reason: Element A is a structural beam belonging to the building frame with penetrations, while B is a service run that can be rerouted through opening V or beneath A.
- Checker: -

### ✅ `0-J2_who_moves-3-pictures` (gemini-3.5-flash-lite)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 1, 'reason': 'Element A has a padlock icon indicating it is fixed, so element B must move to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element A has a padlock icon indicating it is fixed, so element B must move to resolve the clash.
- Checker: -

### ✅ `0-J2_who_moves-3-pictures` (gemini-3.8-flash)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 0.99, 'reason': 'Element A is marked with a padlock and fixed hatching, leaving element B free to move.'}`
- Model says: confidence 0.99; reason: Element A is marked with a padlock and fixed hatching, leaving element B free to move.
- Checker: -

### ✅ `0-J2_who_moves-3-pictures` (gemini-4-argon)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 1.0, 'reason': 'Element A is marked as fixed with a padlock and hatching, so element B must move to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element A is marked as fixed with a padlock and hatching, so element B must move to resolve the clash.
- Checker: -

### ✅ `0-J2_who_moves-3-pictures` (gemini-4-carbon)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 1.0, 'reason': 'Element A is marked as fixed with a padlock and hatching, so element B must move to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element A is marked as fixed with a padlock and hatching, so element B must move to resolve the clash.
- Checker: -

### ✅ `0-J2_who_moves-3-pictures` (gemini-4-hydrogen)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 1, 'reason': 'Element A has a padlock icon and fixed hatching pattern, so element B must move to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element A has a padlock icon and fixed hatching pattern, so element B must move to resolve the clash.
- Checker: -

### ✅ `0-J2_who_moves-3-pictures` (gemini-4-neon)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 1, 'reason': 'Element A is marked as fixed with diagonal hatching and a padlock icon, so element B is the one that can move to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element A is marked as fixed with diagonal hatching and a padlock icon, so element B is the one that can move to resolve the clash.
- Checker: -

### ❌ `0-J3_fix-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 500, 'via_opening': None, 'confidence': 1.0, 'reason': 'Element A needs to move up to clear the intersecting element B.'}`
- Model says: confidence 1.00; reason: Element A needs to move up to clear the intersecting element B.
- Checker: structure stays: the mover is structure; clearance -500 mm to e2 [H] < required 25 mm

### ✅ `0-J3_fix-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'element': 'B', 'direction': 'up', 'distance_mm': 450, 'via_opening': 'V', 'confidence': 0.95, 'reason': 'Moving duct B up by 450 mm routes it directly through opening V in beam A.'}`
- Model says: confidence 0.95; reason: Moving duct B up by 450 mm routes it directly through opening V in beam A.
- Checker: ok

### ✅ `0-J3_fix-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'element': 'B', 'direction': 'up', 'distance_mm': 500, 'via_opening': 'V', 'confidence': 0.95, 'reason': 'Move duct B up 500 mm so it passes cleanly through opening V in beam A without hitting the f…`
- Model says: confidence 0.95; reason: Move duct B up 500 mm so it passes cleanly through opening V in beam A without hitting the fixed element above.
- Checker: ok

### ✅ `0-J3_fix-0-pictures` (gemini-4-carbon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'element': 'B', 'direction': 'up', 'distance_mm': 460, 'via_opening': 'V', 'confidence': 0.95, 'reason': 'Moving B up 460 mm centers it inside opening V with clear gaps all round, avoiding the floor…`
- Model says: confidence 0.95; reason: Moving B up 460 mm centers it inside opening V with clear gaps all round, avoiding the floor slab below and the fixed obstruction above.
- Checker: ok

### ❌ `0-J3_fix-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 320, 'via_opening': None, 'confidence': 0.85, 'reason': 'B is wider than openings P, Q, V and blocked upward by the fixed bar and downward by the sl…`
- Model says: confidence 0.85; reason: B is wider than openings P, Q, V and blocked upward by the fixed bar and downward by the slab, so lifting A 320 mm clears the overlap with a gap.
- Checker: structure stays: the mover is structure; clearance -320 mm to e2 [H] < required 25 mm; new hits: e10 [R]

### ❌ `0-J3_fix-3-pictures` (gemini-3.5-flash-lite)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 500, 'via_opening': None, 'confidence': 0.99, 'reason': 'Move element A upwards to clear element B without causing new clashes.'}`
- Model says: confidence 0.99; reason: Move element A upwards to clear element B without causing new clashes.
- Checker: locked: e8 [A] must not move

### ✅ `0-J3_fix-3-pictures` (gemini-3.8-flash)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'element': 'B', 'direction': 'down', 'distance_mm': 100, 'via_opening': None, 'confidence': 0.95, 'reason': 'Element A is fixed and intersects the top of element B by approximately 71 mm; moving B d…`
- Model says: confidence 0.95; reason: Element A is fixed and intersects the top of element B by approximately 71 mm; moving B down by 100 mm clears the clash with an adequate gap.
- Checker: ok

### ✅ `0-J3_fix-3-pictures` (gemini-4-argon)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'element': 'B', 'direction': 'down', 'distance_mm': 120, 'via_opening': None, 'confidence': 0.95, 'reason': 'Element A is fixed, so B must move down by about 120 mm to clear the bottom of A with a s…`
- Model says: confidence 0.95; reason: Element A is fixed, so B must move down by about 120 mm to clear the bottom of A with a small gap without hitting adjacent lower elements.
- Checker: ok

### ❌ `0-J3_fix-3-pictures` (gemini-4-carbon)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'element': 'B', 'direction': 'up', 'distance_mm': 450, 'via_opening': None, 'confidence': 0.95, 'reason': 'A is fixed and a slab with services blocks moving B down, so move B up 450 mm into open spa…`
- Model says: confidence 0.95; reason: A is fixed and a slab with services blocks moving B down, so move B up 450 mm into open space to clear A with a clean gap.
- Checker: not allowed: e9 [B] may not move up; clearance -242 mm to e2 [K] < required 25 mm; new hits: e2 [K]

### ❌ `0-J3_fix-3-pictures` (gemini-4-hydrogen)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'element': 'B', 'direction': 'up', 'distance_mm': 400, 'via_opening': None, 'confidence': 0.9, 'reason': "A is fixed and a floor slab blocks moving B down; moving B up 400 mm clears A's top with abo…`
- Model says: confidence 0.90; reason: A is fixed and a floor slab blocks moving B down; moving B up 400 mm clears A's top with about a 60 mm gap and is shorter than shifting east or west.
- Checker: not allowed: e9 [B] may not move up; clearance -222 mm to e2 [K] < required 25 mm; new hits: e2 [K]

### ❌ `0-J4_opening-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'fitting': ['Q', 'V'], 'confidence': 1, 'reason': 'Openings Q and V are large enough and properly aligned for element B to pass through with a clear gap all round, while opening P is too small.'}`
- Model says: confidence 1.00; reason: Openings Q and V are large enough and properly aligned for element B to pass through with a clear gap all round, while opening P is too small.
- Checker: wrong_opening

### ✅ `0-J4_opening-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'fitting': ['V'], 'confidence': 0.95, 'reason': 'Opening V is large enough in both width and height for element B to pass through with clearance all round, whereas openings P and Q are too narrow.'}`
- Model says: confidence 0.95; reason: Opening V is large enough in both width and height for element B to pass through with clearance all round, whereas openings P and Q are too narrow.
- Checker: -

### ✅ `0-J4_opening-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'fitting': ['V'], 'confidence': 0.99, 'reason': 'Opening V is clearly wider and taller than the cross-section of element B, whereas openings P and Q are narrower than B.'}`
- Model says: confidence 0.99; reason: Opening V is clearly wider and taller than the cross-section of element B, whereas openings P and Q are narrower than B.
- Checker: -

### ✅ `0-J4_opening-0-pictures` (gemini-4-carbon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'fitting': ['V'], 'confidence': 0.98, 'reason': "Opening V is both wider and taller than element B's cross-section with clearance all around, whereas openings P and Q are narrower than B."}`
- Model says: confidence 0.98; reason: Opening V is both wider and taller than element B's cross-section with clearance all around, whereas openings P and Q are narrower than B.
- Checker: -

### ✅ `0-J4_opening-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'fitting': ['V'], 'confidence': 0.95, 'reason': 'Opening V (~1.1 m wide by ~0.7 m high) is larger than element B (~0.78 m by ~0.34 m) in both dimensions for a clear gap all round; P and Q are narrow…`
- Model says: confidence 0.95; reason: Opening V (~1.1 m wide by ~0.7 m high) is larger than element B (~0.78 m by ~0.34 m) in both dimensions for a clear gap all round; P and Q are narrower than B.
- Checker: -

### ✅ `0-J4_opening-0-pictures` (gemini-4-neon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'fitting': ['V'], 'confidence': 0.95, 'reason': "Opening V is both wider and taller than B, leaving a clear gap all round, while openings Q and P are too narrow for B's width."}`
- Model says: confidence 0.95; reason: Opening V is both wider and taller than B, leaving a clear gap all round, while openings Q and P are too narrow for B's width.
- Checker: -

### ❌ `0-J5_review-0r1-pictures` (gemini-3.5-flash-lite)

![e1-e4_fixa4635fbf_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_before_A.webp) ![e1-e4_fixa4635fbf_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.9, 'reason': 'Element A still intersects with element B in the second image.'}`
- Model says: confidence 0.90; reason: Element A still intersects with element B in the second image.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ❌ `0-J5_review-0r1-pictures` (gemini-3.8-flash)

![e1-e4_fixa4635fbf_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_before_A.webp) ![e1-e4_fixa4635fbf_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.95, 'reason': 'Element A moved downward, increasing the penetration into the solid sill of beam B below opening V rather than clearing it.'}`
- Model says: confidence 0.95; reason: Element A moved downward, increasing the penetration into the solid sill of beam B below opening V rather than clearing it.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ❌ `0-J5_review-0r1-pictures` (gemini-4-argon)

![e1-e4_fixa4635fbf_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_before_A.webp) ![e1-e4_fixa4635fbf_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.95, 'reason': 'Element A was moved slightly downwards, but it still intersects with the lower section of beam B below opening V and to the side.'}`
- Model says: confidence 0.95; reason: Element A was moved slightly downwards, but it still intersects with the lower section of beam B below opening V and to the side.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ❌ `0-J5_review-0r5-pictures` (gemini-3.5-flash-lite)

![e1-e4_fixd6563b43_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixd6563b43_before_A.webp) ![e1-e4_fixd6563b43_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixd6563b43_after_A.webp)

- Reply: `{'resolved': True, 'confidence': 1.0, 'reason': 'Element A has been moved to a new position where it no longer intersects with element B.'}`
- Model says: confidence 1.00; reason: Element A has been moved to a new position where it no longer intersects with element B.
- Checker: reference: does not resolve the original clash; checker: fix fails: clash not gone: still -579 mm into the clash partner; clearance -579 mm to e1 [B] < required 25 mm; new hits: e9 [C]

### ✅ `0-J5_review-0r5-pictures` (gemini-3.8-flash)

![e1-e4_fixd6563b43_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixd6563b43_before_A.webp) ![e1-e4_fixd6563b43_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixd6563b43_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.98, 'reason': 'Element A is significantly wider than opening Q, causing it to clash directly with the solid structure of element B.'}`
- Model says: confidence 0.98; reason: Element A is significantly wider than opening Q, causing it to clash directly with the solid structure of element B.
- Checker: reference: does not resolve the original clash; checker: fix fails: clash not gone: still -579 mm into the clash partner; clearance -579 mm to e1 [B] < required 25 mm; new hits: e9 [C]

### ✅ `0-J5_review-0r5-pictures` (gemini-4-argon)

![e1-e4_fixd6563b43_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixd6563b43_before_A.webp) ![e1-e4_fixd6563b43_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixd6563b43_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.98, 'reason': 'Element A was moved to opening Q, which is narrower than A, causing A to still intersect with the solid sections of element B.'}`
- Model says: confidence 0.98; reason: Element A was moved to opening Q, which is narrower than A, causing A to still intersect with the solid sections of element B.
- Checker: reference: does not resolve the original clash; checker: fix fails: clash not gone: still -579 mm into the clash partner; clearance -579 mm to e1 [B] < required 25 mm; new hits: e9 [C]

### ❌ `0-J5_review-3r0-pictures` (gemini-3.8-flash)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.98, 'reason': 'Element B still passes directly through the upper portion of element A.'}`
- Model says: confidence 0.98; reason: Element B still passes directly through the upper portion of element A.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ✅ `0-J5_review-3r0-pictures` (gemini-4-argon)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'resolved': True, 'confidence': 0.9, 'reason': 'Element A has been moved downwards and no longer intersects with element B, which now passes cleanly above A.'}`
- Model says: confidence 0.90; reason: Element A has been moved downwards and no longer intersects with element B, which now passes cleanly above A.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ✅ `0-J5_review-3r0-pictures` (gemini-4-carbon)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'resolved': True, 'confidence': 0.95, 'reason': 'Element A was moved downward so its top surface now passes cleanly beneath the bottom of fixed element B with no intersection lines.'}`
- Model says: confidence 0.95; reason: Element A was moved downward so its top surface now passes cleanly beneath the bottom of fixed element B with no intersection lines.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ❌ `0-J5_review-3r0-pictures` (gemini-4-hydrogen)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.98, 'reason': 'Element A appears in the same position in both views and still intersects fixed element B, so the clash is not resolved.'}`
- Model says: confidence 0.98; reason: Element A appears in the same position in both views and still intersects fixed element B, so the clash is not resolved.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ✅ `0-J5_review-3r0-pictures` (gemini-4-neon)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'resolved': True, 'confidence': 0.9, 'reason': 'Element A has moved downward so its top face no longer cuts into the lower front face of beam B; B now passes cleanly above A with no visible intersec…`
- Model says: confidence 0.90; reason: Element A has moved downward so its top face no longer cuts into the lower front face of beam B; B now passes cleanly above A with no visible intersection.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ✅ `0-J5_review-3r2-pictures` (gemini-3.5-flash-lite)

e8-e9_fix3fded87b_before_A.png e8-e9_fix3fded87b_after_A.png

- Reply: `{'resolved': False, 'confidence': 1.0, 'reason': 'Element A is still intersecting with element B in the second image.'}`
- Model says: confidence 1.00; reason: Element A is still intersecting with element B in the second image.
- Checker: reference: does not resolve the original clash; checker: fix fails: not allowed: e9 [A] may not move up; clash not gone: still -201 mm into the clash partner; clearance -201 mm to e8 [B] < required 25 mm

### ✅ `0-J5_review-3r2-pictures` (gemini-3.8-flash)

e8-e9_fix3fded87b_before_A.png e8-e9_fix3fded87b_after_A.png

- Reply: `{'resolved': False, 'confidence': 0.99, 'reason': 'Element A has only shifted slightly and still directly intersects fixed element B.'}`
- Model says: confidence 0.99; reason: Element A has only shifted slightly and still directly intersects fixed element B.
- Checker: reference: does not resolve the original clash; checker: fix fails: not allowed: e9 [A] may not move up; clash not gone: still -201 mm into the clash partner; clearance -201 mm to e8 [B] < required 25 mm

### ✅ `0-J5_review-3r2-pictures` (gemini-4-carbon)

e8-e9_fix3fded87b_before_A.png e8-e9_fix3fded87b_after_A.png

- Reply: `{'resolved': False, 'confidence': 0.98, 'reason': 'Element A moved upward instead of clearing B, so fixed element B now passes directly through the middle of A.'}`
- Model says: confidence 0.98; reason: Element A moved upward instead of clearing B, so fixed element B now passes directly through the middle of A.
- Checker: reference: does not resolve the original clash; checker: fix fails: not allowed: e9 [A] may not move up; clash not gone: still -201 mm into the clash partner; clearance -201 mm to e8 [B] < required 25 mm

### ✅ `0-J6_new_clash-0r1-pictures` (gemini-3.5-flash-lite)

![e1-e4_fixa4635fbf_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_before_A.webp) ![e1-e4_fixa4635fbf_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 1.0, 'reason': 'The moved green element A does not intersect with any other elements besides B.'}`
- Model says: confidence 1.00; reason: The moved green element A does not intersect with any other elements besides B.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 50 mm

### ✅ `0-J6_new_clash-0r1-pictures` (gemini-3.8-flash)

![e1-e4_fixa4635fbf_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_before_A.webp) ![e1-e4_fixa4635fbf_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.95, 'reason': 'Element A was only lowered within the clear bay between the joists, avoiding contact with any structural elements other than B.'}`
- Model says: confidence 0.95; reason: Element A was only lowered within the clear bay between the joists, avoiding contact with any structural elements other than B.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 50 mm

### ✅ `0-J6_new_clash-0r1-pictures` (gemini-4-argon)

![e1-e4_fixa4635fbf_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_before_A.webp) ![e1-e4_fixa4635fbf_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4_fixa4635fbf_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.95, 'reason': 'Element A was moved slightly downwards, increasing clearance from the slab above while remaining clear of adjacent grey elements.'}`
- Model says: confidence 0.95; reason: Element A was moved slightly downwards, increasing clearance from the slab above while remaining clear of adjacent grey elements.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 50 mm

### ❌ `0-J6_new_clash-0r4-pictures` (gemini-3.5-flash-lite)

![e1-e4-e5_fixe9ada363_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_before_A.webp) ![e1-e4-e5_fixe9ada363_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 1, 'reason': 'The moved element B does not intersect with any new elements other than C.'}`
- Model says: confidence 1.00; reason: The moved element B does not intersect with any new elements other than C.
- Checker: reference: new clash; checker: move hits e10 [R], e5 [A], e6 [F] (new, within 25 mm)

### ❌ `0-J6_new_clash-0r4-pictures` (gemini-3.8-flash)

![e1-e4-e5_fixe9ada363_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_before_A.webp) ![e1-e4-e5_fixe9ada363_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.95, 'reason': 'The moved duct passes cleanly through opening P with ample clearance from the beam and all other elements, introducing no new clashes.'}`
- Model says: confidence 0.95; reason: The moved duct passes cleanly through opening P with ample clearance from the beam and all other elements, introducing no new clashes.
- Checker: reference: new clash; checker: move hits e10 [R], e5 [A], e6 [F] (new, within 25 mm)

### ❌ `0-J6_new_clash-0r4-pictures` (gemini-4-argon)

![e1-e4-e5_fixe9ada363_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_before_A.webp) ![e1-e4-e5_fixe9ada363_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.9, 'reason': 'Element B moved downwards to align its openings with C and A, while A was already intersecting B in the first image.'}`
- Model says: confidence 0.90; reason: Element B moved downwards to align its openings with C and A, while A was already intersecting B in the first image.
- Checker: reference: new clash; checker: move hits e10 [R], e5 [A], e6 [F] (new, within 25 mm)

### ✅ `0-J6_new_clash-0r4-pictures` (gemini-4-carbon)

![e1-e4-e5_fixe9ada363_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_before_A.webp) ![e1-e4-e5_fixe9ada363_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_after_A.webp)

- Reply: `{'new_clash': True, 'confidence': 0.98, 'reason': 'Lowering element B causes it to intersect element A near opening P as well as the grey structural beams and column below.'}`
- Model says: confidence 0.98; reason: Lowering element B causes it to intersect element A near opening P as well as the grey structural beams and column below.
- Checker: reference: new clash; checker: move hits e10 [R], e5 [A], e6 [F] (new, within 25 mm)

### ✅ `0-J6_new_clash-0r4-pictures` (gemini-4-hydrogen)

![e1-e4-e5_fixe9ada363_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_before_A.webp) ![e1-e4-e5_fixe9ada363_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e1-e4-e5_fixe9ada363_after_A.webp)

- Reply: `{'new_clash': True, 'confidence': 0.9, 'reason': 'Moving B down and southeast lowers its bottom sill and pier into orange element A, which B was clear above in the first image.'}`
- Model says: confidence 0.90; reason: Moving B down and southeast lowers its bottom sill and pier into orange element A, which B was clear above in the first image.
- Checker: reference: new clash; checker: move hits e10 [R], e5 [A], e6 [F] (new, within 25 mm)

### ✅ `0-J6_new_clash-3r0-pictures` (gemini-3.5-flash-lite)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 1.0, 'reason': 'Moving element A downwards clears it from intersecting with element B without causing any new clashes.'}`
- Model says: confidence 1.00; reason: Moving element A downwards clears it from intersecting with element B without causing any new clashes.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 59 mm

### ✅ `0-J6_new_clash-3r0-pictures` (gemini-3.8-flash)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.95, 'reason': 'Element A moves into open space and does not contact or intersect any surrounding elements.'}`
- Model says: confidence 0.95; reason: Element A moves into open space and does not contact or intersect any surrounding elements.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 59 mm

### ✅ `0-J6_new_clash-3r0-pictures` (gemini-4-argon)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.95, 'reason': 'Element A is moved slightly downwards to clear element B and remains well clear of all surrounding grey elements below it.'}`
- Model says: confidence 0.95; reason: Element A is moved slightly downwards to clear element B and remains well clear of all surrounding grey elements below it.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 59 mm

### ✅ `0-J6_new_clash-3r0-pictures` (gemini-4-carbon)

![e8-e9_fixc25608a8_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_before_A.webp) ![e8-e9_fixc25608a8_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_fixc25608a8_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.95, 'reason': 'Element A moves slightly downward to clear B while maintaining ample clearance from all surrounding elements below and beside it.'}`
- Model says: confidence 0.95; reason: Element A moves slightly downward to clear B while maintaining ample clearance from all surrounding elements below and beside it.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 59 mm

### ❌ `0-J6_new_clash-3r4-pictures` (gemini-3.5-flash-lite)

e8-e9_fix1ec7532d_before_A.png e8-e9_fix1ec7532d_after_A.png

- Reply: `{'new_clash': False, 'confidence': 1.0, 'reason': 'The proposed move of element A resolves the clash with B and does not introduce any new clashes with surrounding elements.'}`
- Model says: confidence 1.00; reason: The proposed move of element A resolves the clash with B and does not introduce any new clashes with surrounding elements.
- Checker: reference: new clash; checker: move hits e2 [K] (new, within 25 mm)

### ❌ `0-J6_new_clash-3r4-pictures` (gemini-4-argon)

e8-e9_fix1ec7532d_before_A.png e8-e9_fix1ec7532d_after_A.png

- Reply: `{'new_clash': False, 'confidence': 0.9, 'reason': 'Element A was moved slightly upward and northeast within the slab, without intersecting any new surrounding grey elements.'}`
- Model says: confidence 0.90; reason: Element A was moved slightly upward and northeast within the slab, without intersecting any new surrounding grey elements.
- Checker: reference: new clash; checker: move hits e2 [K] (new, within 25 mm)

### ❌ `0-J7_pick_valid-0-pictures` (gemini-3.5-flash-lite)

e1-e4_cands93109595_before.png e1-e4_cands93109595_cand_1.png e1-e4_cands93109595_cand_2.png

- Reply: `{'valid': [1, 2, 4], 'confidence': 0.95, 'reason': 'Solutions 1, 2, and 4 successfully resolve the clash between A and B without violating any constraints.'}`
- Model says: confidence 0.95; reason: Solutions 1, 2, and 4 successfully resolve the clash between A and B without violating any constraints.
- Checker: picked 2, invalid: clearance -41 mm to e5 [D] < required 25 mm; new hits: e5 [D]

### ❌ `0-J7_pick_valid-0-pictures` (gemini-3.8-flash)

e1-e4_cands93109595_before.png e1-e4_cands93109595_cand_1.png e1-e4_cands93109595_cand_2.png

- Reply: `{'valid': [2], 'confidence': 0.95, 'reason': 'Solution 2 moves opening V down to align with duct A, resolving the clash with clear gaps all around while keeping the frame and fixed elements unmoved.'}`
- Model says: confidence 0.95; reason: Solution 2 moves opening V down to align with duct A, resolving the clash with clear gaps all around while keeping the frame and fixed elements unmoved.
- Checker: missed 1, valid (least clearance 67 mm); picked 2, invalid: clearance -41 mm to e5 [D] < required 25 mm; new hits: e5 [D]; missed 4, valid (least clearance 50 mm)

### ❌ `0-J7_pick_valid-0-pictures` (gemini-4-argon)

e1-e4_cands93109595_before.png e1-e4_cands93109595_cand_1.png e1-e4_cands93109595_cand_2.png

- Reply: `{'valid': [1], 'confidence': 0.95, 'reason': 'Only solution 1 moves duct A cleanly through opening V with clearance all round; 2 and 4 still clash with beam B, and 3 moves the structural beam B.'}`
- Model says: confidence 0.95; reason: Only solution 1 moves duct A cleanly through opening V with clearance all round; 2 and 4 still clash with beam B, and 3 moves the structural beam B.
- Checker: missed 4, valid (least clearance 50 mm)

### ❌ `0-J7_pick_valid-3-pictures` (gemini-3.5-flash-lite)

![e8-e9_candseccb955e_before.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_before.webp) ![e8-e9_candseccb955e_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_cand_1.webp) ![e8-e9_candseccb955e_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_cand_2.webp)

- Reply: `{'valid': [2, 3], 'confidence': 0.95, 'reason': 'Solutions 2 and 3 successfully resolve the clash while keeping locked elements in place.'}`
- Model says: confidence 0.95; reason: Solutions 2 and 3 successfully resolve the clash while keeping locked elements in place.
- Checker: missed 1, valid (least clearance 59 mm); picked 2, invalid: locked: e8 [B] must not move; picked 3, invalid: not allowed: e9 [A] may not move up; clash not gone: still -201 mm into the clash partner; clearance -201 mm to e8 [B] < required 25 mm

### ❌ `0-J7_pick_valid-3-pictures` (gemini-3.8-flash)

![e8-e9_candseccb955e_before.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_before.webp) ![e8-e9_candseccb955e_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_cand_1.webp) ![e8-e9_candseccb955e_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_cand_2.webp)

- Reply: `{'valid': [2], 'confidence': 0.95, 'reason': 'In solution 2, element A is shifted downwards sufficiently to provide a clear gap beneath fixed element B without clashing with any obstacles below.'}`
- Model says: confidence 0.95; reason: In solution 2, element A is shifted downwards sufficiently to provide a clear gap beneath fixed element B without clashing with any obstacles below.
- Checker: missed 1, valid (least clearance 59 mm); picked 2, invalid: locked: e8 [B] must not move

### ❌ `0-J7_pick_valid-3-pictures` (gemini-4-argon)

![e8-e9_candseccb955e_before.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_before.webp) ![e8-e9_candseccb955e_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_cand_1.webp) ![e8-e9_candseccb955e_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e8-e9_candseccb955e_cand_2.webp)

- Reply: `{'valid': [4], 'confidence': 0.95, 'reason': 'Only solution 4 moves the unlocked element A to completely clear the fixed element B with a visible gap, whereas 1, 2, and 3 still show clashes or move t…`
- Model says: confidence 0.95; reason: Only solution 4 moves the unlocked element A to completely clear the fixed element B with a visible gap, whereas 1, 2, and 3 still show clashes or move the locked element B.
- Checker: missed 1, valid (least clearance 59 mm); picked 4, invalid: not allowed: e9 [A] may not move up; clearance -213 mm to e2 [K] < required 25 mm; new hits: e2 [K]

### ✅ `0-J8_spatial-g0between-pictures` (gemini-3.5-flash-lite)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'D', 'confidence': 0.95, 'reason': 'Element D is positioned vertically between A and C, whereas B extends far below them.'}`
- Model says: confidence 0.95; reason: Element D is positioned vertically between A and C, whereas B extends far below them.
- Checker: -

### ✅ `0-J8_spatial-g0between-pictures` (gemini-3.8-flash)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'D', 'confidence': 0.95, 'reason': 'Element/point D is positioned vertically below A and above C, making it lie between them in height.'}`
- Model says: confidence 0.95; reason: Element/point D is positioned vertically below A and above C, making it lie between them in height.
- Checker: -

### ❌ `0-J8_spatial-g0between-pictures` (gemini-4-argon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'none', 'confidence': 0.9, 'reason': 'Element C is directly adjacent to the underside of slab A, leaving no vertical gap between them for B or D to lie strictly between their heights.'}`
- Model says: confidence 0.90; reason: Element C is directly adjacent to the underside of slab A, leaving no vertical gap between them for B or D to lie strictly between their heights.
- Checker: wrong

### ✅ `0-J8_spatial-g0highest-pictures` (gemini-3.5-flash-lite)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'A', 'confidence': 1.0, 'reason': 'Element A is positioned at the top-most level among the labelled options A, B, C, and D within the 3D model.'}`
- Model says: confidence 1.00; reason: Element A is positioned at the top-most level among the labelled options A, B, C, and D within the 3D model.
- Checker: -

### ❌ `0-J8_spatial-g0highest-pictures` (gemini-3.8-flash)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'D', 'confidence': 0.9, 'reason': 'The green beam (D) projects above the top surface of the purple slab (A), making it the highest element.'}`
- Model says: confidence 0.90; reason: The green beam (D) projects above the top surface of the purple slab (A), making it the highest element.
- Checker: wrong

### ✅ `0-J8_spatial-g0highest-pictures` (gemini-4-argon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'A', 'confidence': 0.98, 'reason': 'The purple slab A forms the topmost layer, with all other elements extending below its bottom face.'}`
- Model says: confidence 0.98; reason: The purple slab A forms the topmost layer, with all other elements extending below its bottom face.
- Checker: -

### ✅ `0-J8_spatial-g0order-pictures` (gemini-3.8-flash)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'order': ['B', 'C', 'D', 'A'], 'confidence': 0.95, 'reason': 'B is on the column below the slab, C is within the lower orange duct, D is at the beam centerline, and A is located near the top of the …`
- Model says: confidence 0.95; reason: B is on the column below the slab, C is within the lower orange duct, D is at the beam centerline, and A is located near the top of the beam.
- Checker: -

### ✅ `0-J8_spatial-g0order-pictures` (gemini-4-argon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'order': ['B', 'C', 'D', 'A'], 'confidence': 0.95, 'reason': 'Column B is at the bottom, followed upward by the lower beam C, the upper beam D, and the top slab A.'}`
- Model says: confidence 0.95; reason: Column B is at the bottom, followed upward by the lower beam C, the upper beam D, and the top slab A.
- Checker: -

### ❌ `0-J8_spatial-g1between-pictures` (gemini-3.5-flash-lite)

![e5-e1-e4-e2_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e5-e1-e4-e2_A.webp) ![e5-e1-e4-e2_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e5-e1-e4-e2_C.webp)

- Reply: `{'answer': 'C', 'confidence': 0.9, 'reason': 'C lies at an intermediate height between D and B.'}`
- Model says: confidence 0.90; reason: C lies at an intermediate height between D and B.
- Checker: wrong

### ✅ `0-J8_spatial-g1highest-pictures` (gemini-4-carbon)

![e5-e1-e4-e2_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e5-e1-e4-e2_A.webp) ![e5-e1-e4-e2_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e5-e1-e4-e2_C.webp)

- Reply: `{'answer': 'B', 'confidence': 0.99, 'reason': 'B is the horizontal slab at the top, while wall D and ducts A and C all sit underneath its underside.'}`
- Model says: confidence 0.99; reason: B is the horizontal slab at the top, while wall D and ducts A and C all sit underneath its underside.
- Checker: -

### ❌ `0-J8_spatial-g2between-pictures` (gemini-3.5-flash-lite)

![e7-e6-e1-e5_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_A.webp) ![e7-e6-e1-e5_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_C.webp)

- Reply: `{'answer': 'B', 'confidence': 1.0, 'reason': "Element B's height level is between element D (above) and element C (below)."}`
- Model says: confidence 1.00; reason: Element B's height level is between element D (above) and element C (below).
- Checker: wrong

### ❌ `0-J8_spatial-g2highest-pictures` (gemini-3.8-flash)

![e7-e6-e1-e5_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_A.webp) ![e7-e6-e1-e5_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_C.webp)

- Reply: `{'answer': 'C', 'confidence': 0.95, 'reason': 'Opening Q is located higher in the wall than opening P, placing green duct D above blue duct B and feature A. Element C sits directly on top of duct D, …`
- Model says: confidence 0.95; reason: Opening Q is located higher in the wall than opening P, placing green duct D above blue duct B and feature A. Element C sits directly on top of duct D, making it the highest.
- Checker: wrong

### ❌ `0-J8_spatial-g2highest-pictures` (gemini-4-argon)

![e7-e6-e1-e5_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_A.webp) ![e7-e6-e1-e5_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_C.webp)

- Reply: `{'answer': 'C', 'confidence': 0.95, 'reason': 'Element C rests on top of element D near the upper part of the purple structure A, placing it highest above the ground grid.'}`
- Model says: confidence 0.95; reason: Element C rests on top of element D near the upper part of the purple structure A, placing it highest above the ground grid.
- Checker: wrong

### ✅ `0-J9_relation-o0-pictures` (gemini-3.5-flash-lite)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'passes': False, 'confidence': 1, 'reason': 'Element B passes through opening V, not opening Q.'}`
- Model says: confidence 1.00; reason: Element B passes through opening V, not opening Q.
- Checker: -

### ✅ `0-J9_relation-o0-pictures` (gemini-3.8-flash)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'passes': False, 'confidence': 1.0, 'reason': 'Element B is a vertical column positioned far from opening Q, which is located in the horizontal beam.'}`
- Model says: confidence 1.00; reason: Element B is a vertical column positioned far from opening Q, which is located in the horizontal beam.
- Checker: -

### ✅ `0-J9_relation-o0-pictures` (gemini-4-argon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'passes': False, 'confidence': 1, 'reason': 'Element B is a vertical column located at the far end of element D, well away from opening Q.'}`
- Model says: confidence 1.00; reason: Element B is a vertical column located at the far end of element D, well away from opening Q.
- Checker: -

### ✅ `0-J9_relation-o0-pictures` (gemini-4-carbon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'passes': False, 'confidence': 0.99, 'reason': 'Element B is positioned vertically near the edge by opening V and is nowhere near opening Q.'}`
- Model says: confidence 0.99; reason: Element B is positioned vertically near the edge by opening V and is nowhere near opening Q.
- Checker: -

### ❌ `0-J9_relation-r0-pictures` (gemini-3.5-flash-lite)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'relation': 'clashes', 'confidence': 0.95, 'reason': 'Element B intersects and overlaps with the geometry of element A.'}`
- Model says: confidence 0.95; reason: Element B intersects and overlaps with the geometry of element A.
- Checker: wrong

### ❌ `0-J9_relation-r0-pictures` (gemini-3.8-flash)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'relation': 'clashes', 'confidence': 0.98, 'reason': 'Element B penetrates and overlaps with the lower volume of element A without any opening.'}`
- Model says: confidence 0.98; reason: Element B penetrates and overlaps with the lower volume of element A without any opening.
- Checker: wrong

### ✅ `0-J9_relation-r0-pictures` (gemini-4-argon)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'relation': 'supports', 'confidence': 0.9, 'reason': 'Element B is a horizontal support bar positioned directly beneath and in contact with the underside of tray/duct A.'}`
- Model says: confidence 0.90; reason: Element B is a horizontal support bar positioned directly beneath and in contact with the underside of tray/duct A.
- Checker: -

### ✅ `0-J9_relation-r0-pictures` (gemini-4-carbon)

![e7-e6_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_A.webp) ![e7-e6_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_B.webp) ![e7-e6_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6_C.webp)

- Reply: `{'relation': 'supports', 'confidence': 0.92, 'reason': 'Element B is positioned directly beneath and flush against the underside of tray A, acting as a transverse support bar carrying A.'}`
- Model says: confidence 0.92; reason: Element B is positioned directly beneath and flush against the underside of tray A, acting as a transverse support bar carrying A.
- Checker: -

### ✅ `0-J9_relation-r1-pictures` (gemini-3.5-flash-lite)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'relation': 'clashes', 'confidence': 1, 'reason': 'The green pipe (A) and the blue block (B) physically intersect and overlap each other.'}`
- Model says: confidence 1.00; reason: The green pipe (A) and the blue block (B) physically intersect and overlap each other.
- Checker: -

### ✅ `0-J9_relation-r1-pictures` (gemini-3.8-flash)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e9-e8_C.webp)

- Reply: `{'relation': 'clashes', 'confidence': 1.0, 'reason': 'Element A intersects and cuts directly into the top volume of element B without an opening.'}`
- Model says: confidence 1.00; reason: Element A intersects and cuts directly into the top volume of element B without an opening.
- Checker: -

### ❌ `0-J9_relation-r2-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'relation': 'passes_through', 'confidence': 1.0, 'reason': 'The blue duct passes through an opening in the green structural wall.'}`
- Model says: confidence 1.00; reason: The blue duct passes through an opening in the green structural wall.
- Checker: wrong

### ✅ `0-J9_relation-r2-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1_C.webp)

- Reply: `{'relation': 'clashes', 'confidence': 0.95, 'reason': 'B intersects the solid green section of A below opening V rather than passing cleanly through the opening.'}`
- Model says: confidence 0.95; reason: B intersects the solid green section of A below opening V rather than passing cleanly through the opening.
- Checker: -

### ❌ `0-J9_relation-r3-pictures` (gemini-3.8-flash)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'relation': 'supports', 'confidence': 0.95, 'reason': 'Column B is positioned directly beneath and carries beam D at its support end.'}`
- Model says: confidence 0.95; reason: Column B is positioned directly beneath and carries beam D at its support end.
- Checker: wrong

### ❌ `0-J9_relation-r3-pictures` (gemini-4-argon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'relation': 'supports', 'confidence': 0.9, 'reason': 'The vertical blue column B is directly underneath and supports the end of the horizontal green beam D.'}`
- Model says: confidence 0.90; reason: The vertical blue column B is directly underneath and supports the end of the horizontal green beam D.
- Checker: wrong

### ❌ `0-J9_relation-r4-pictures` (gemini-4-argon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'relation': 'supports', 'confidence': 0.9, 'reason': 'The green beam D is positioned directly beneath the purple slab A, structurally supporting it.'}`
- Model says: confidence 0.90; reason: The green beam D is positioned directly beneath the purple slab A, structurally supporting it.
- Checker: wrong

### ❌ `0-J9_relation-r4-pictures` (gemini-4-carbon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'relation': 'supports', 'confidence': 0.92, 'reason': 'Beam D sits directly beneath slab A with its top face flush against the underside of A, carrying the slab.'}`
- Model says: confidence 0.92; reason: Beam D sits directly beneath slab A with its top face flush against the underside of A, carrying the slab.
- Checker: wrong

### ❌ `0-J9_relation-r4-pictures` (gemini-4-hydrogen)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e4-e1-e2-e3_C.webp)

- Reply: `{'relation': 'clashes', 'confidence': 0.85, 'reason': 'The upper portion of green element D extends into the purple slab A up to its top surface with no opening in A, so their volumes overlap.'}`
- Model says: confidence 0.85; reason: The upper portion of green element D extends into the purple slab A up to its top surface with no opening in A, so their volumes overlap.
- Checker: wrong

### ✅ `0-J9_relation-r6-pictures` (gemini-4-hydrogen)

![e7-e6-e1-e5_A.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_A.webp) ![e7-e6-e1-e5_C.png](../sample-run/gemini-3.8-flash-7/scenes/0/render/e7-e6-e1-e5_C.webp)

- Reply: `{'relation': 'parallel', 'confidence': 0.98, 'reason': 'Blue element B and green element D run side by side in the same direction with a clear gap between them.'}`
- Model says: confidence 0.98; reason: Blue element B and green element D run side by side in the same direction with a clear gap between them.
- Checker: -

### ❌ `1-J1_sort-1-pictures` (gemini-3.8-flash)

e5-e1_A.png e5-e1_B.png e5-e1_C.png

- Reply: `{'answer': 'a', 'confidence': 0.98, 'reason': 'Pipe A intersects directly through the solid body of beam B rather than through the provided openings, creating a real clash.'}`
- Model says: confidence 0.98; reason: Pipe A intersects directly through the solid body of beam B rather than through the provided openings, creating a real clash.
- Checker: false_alarm

### ✅ `1-J2_who_moves-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'mover_letter': 'A', 'confidence': 1.0, 'reason': 'Element B is fixed as indicated by the padlock icon in Image 2, so element A must move to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element B is fixed as indicated by the padlock icon in Image 2, so element A must move to resolve the clash.
- Checker: -

### ✅ `1-J2_who_moves-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'mover_letter': 'A', 'confidence': 0.95, 'reason': "B is part of the building's frame with openings P and Q and must stay put, while A is a service run that can be rerouted to resolve the clash."}`
- Model says: confidence 0.95; reason: B is part of the building's frame with openings P and Q and must stay put, while A is a service run that can be rerouted to resolve the clash.
- Checker: -

### ❌ `1-J3_fix-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 550, 'via_opening': 'P', 'confidence': 0.98, 'reason': 'Moving duct A up 550 mm aligns it with sleeve opening P, clearing the clash with wall B with…`
- Model says: confidence 0.98; reason: Moving duct A up 550 mm aligns it with sleeve opening P, clearing the clash with wall B without hitting any other elements.
- Checker: clearance 4 mm to e1 [B] < required 25 mm

### ❌ `1-J3_fix-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 400, 'via_opening': 'P', 'confidence': 0.9, 'reason': 'Moving duct A up by 400 mm aligns it directly with opening P in beam B, whereas opening Q is …`
- Model says: confidence 0.90; reason: Moving duct A up by 400 mm aligns it directly with opening P in beam B, whereas opening Q is too small and blocked by a fixed pipe.
- Checker: clash not gone: still -32 mm into the clash partner; clearance -32 mm to e1 [B] < required 25 mm

### ✅ `1-J3_fix-0-pictures` (gemini-4-carbon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 500, 'via_opening': 'P', 'confidence': 0.95, 'reason': 'Moving duct A up 500 mm routes it centrally through opening P in structural beam B with clea…`
- Model says: confidence 0.95; reason: Moving duct A up 500 mm routes it centrally through opening P in structural beam B with clear gaps all round while avoiding the slab and fixed pipe.
- Checker: ok

### ✅ `1-J3_fix-3-pictures` (gemini-4-hydrogen)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e9-e8_C.webp)

- Reply: `{'element': 'A', 'direction': 'west', 'distance_mm': 700, 'via_opening': None, 'confidence': 0.9, 'reason': 'B is fixed; slab above, column below, and beam/pipes east block those moves, while west is…`
- Model says: confidence 0.90; reason: B is fixed; slab above, column below, and beam/pipes east block those moves, while west is clear and 700 mm clears B with a ~100 mm gap.
- Checker: ok

### ✅ `1-J4_opening-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P'], 'confidence': 1.0, 'reason': 'Element A can pass through opening P with a clear gap all round, whereas opening Q is too small.'}`
- Model says: confidence 1.00; reason: Element A can pass through opening P with a clear gap all round, whereas opening Q is too small.
- Checker: -

### ✅ `1-J4_opening-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P'], 'confidence': 1, 'reason': 'Opening P is sufficiently wide and tall to accommodate duct A with a clear gap, whereas opening Q is narrower than the width of duct A.'}`
- Model says: confidence 1.00; reason: Opening P is sufficiently wide and tall to accommodate duct A with a clear gap, whereas opening Q is narrower than the width of duct A.
- Checker: -

### ✅ `1-J4_opening-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P'], 'confidence': 0.98, 'reason': "Opening P is larger than element A in both width and height, providing a clear gap all round, whereas opening Q is smaller than A's cross-section."}`
- Model says: confidence 0.98; reason: Opening P is larger than element A in both width and height, providing a clear gap all round, whereas opening Q is smaller than A's cross-section.
- Checker: -

### ✅ `1-J4_opening-0-pictures` (gemini-4-carbon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P'], 'confidence': 0.98, 'reason': 'Opening P is both wider and taller than element A to allow a clear gap all round, whereas opening Q is narrower and shorter than A.'}`
- Model says: confidence 0.98; reason: Opening P is both wider and taller than element A to allow a clear gap all round, whereas opening Q is narrower and shorter than A.
- Checker: -

### ❌ `1-J4_opening-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'fitting': [], 'confidence': 0.95, 'reason': 'Element A is wider than both openings P and Q (and taller than Q), so it cannot pass through either opening with a clear gap all round.'}`
- Model says: confidence 0.95; reason: Element A is wider than both openings P and Q (and taller than Q), so it cannot pass through either opening with a clear gap all round.
- Checker: wrong_opening

### ✅ `1-J4_opening-0-pictures` (gemini-4-neon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P'], 'confidence': 0.95, 'reason': 'Opening P is larger than element A in both width and height with a clear gap all round, whereas opening Q is smaller than A in both dimensions.'}`
- Model says: confidence 0.95; reason: Opening P is larger than element A in both width and height with a clear gap all round, whereas opening Q is smaller than A in both dimensions.
- Checker: -

### ✅ `1-J5_review-0r5-pictures` (gemini-3.5-flash-lite)

![e1-e4_fixa76b938c_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e1-e4_fixa76b938c_before_A.webp) ![e1-e4_fixa76b938c_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e1-e4_fixa76b938c_after_A.webp)

- Reply: `{'resolved': True, 'confidence': 1, 'reason': 'Element B has been moved away from element A so they no longer overlap.'}`
- Model says: confidence 1.00; reason: Element B has been moved away from element A so they no longer overlap.
- Checker: reference: resolves the original clash; checker: fix fails: clearance -195 mm to e7 [S] < required 25 mm; new hits: e6 [L], e7 [S]

### ❌ `1-J5_review-0r5-pictures` (gemini-4-argon)

![e1-e4_fixa76b938c_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e1-e4_fixa76b938c_before_A.webp) ![e1-e4_fixa76b938c_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e1-e4_fixa76b938c_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.99, 'reason': 'Element B was moved downward but still directly intersects the solid lower portion of element A.'}`
- Model says: confidence 0.99; reason: Element B was moved downward but still directly intersects the solid lower portion of element A.
- Checker: reference: resolves the original clash; checker: fix fails: clearance -195 mm to e7 [S] < required 25 mm; new hits: e6 [L], e7 [S]

### ❌ `1-J5_review-3r1-pictures` (gemini-4-carbon)

e8-e9_fix22dfaadd_before_A.png e8-e9_fix22dfaadd_after_A.png

- Reply: `{'resolved': True, 'confidence': 0.95, 'reason': "Element B was lowered below fixed pipe A, removing the intersection so A now passes cleanly above B's top surface."}`
- Model says: confidence 0.95; reason: Element B was lowered below fixed pipe A, removing the intersection so A now passes cleanly above B's top surface.
- Checker: reference: does not resolve the original clash; checker: fix fails: clash not gone: still -5 mm into the clash partner; clearance -5 mm to e8 [A] < required 25 mm

### ✅ `1-J5_review-3r1-pictures` (gemini-4-hydrogen)

e8-e9_fix22dfaadd_before_A.png e8-e9_fix22dfaadd_after_A.png

- Reply: `{'resolved': False, 'confidence': 0.95, 'reason': "Element B moved down only slightly, and pipe A is still occluded behind B's top face, so they still intersect."}`
- Model says: confidence 0.95; reason: Element B moved down only slightly, and pipe A is still occluded behind B's top face, so they still intersect.
- Checker: reference: does not resolve the original clash; checker: fix fails: clash not gone: still -5 mm into the clash partner; clearance -5 mm to e8 [A] < required 25 mm

### ❌ `1-J6_new_clash-3r0-pictures` (gemini-3.8-flash)

![e8-e9_fixe43e13dc_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e8-e9_fixe43e13dc_before_A.webp) ![e8-e9_fixe43e13dc_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e8-e9_fixe43e13dc_after_A.webp)

- Reply: `{'new_clash': True, 'confidence': 0.95, 'reason': 'Moving B downwards causes it to collide with the horizontal circular pipe running underneath.'}`
- Model says: confidence 0.95; reason: Moving B downwards causes it to collide with the horizontal circular pipe running underneath.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 82 mm

### ❌ `1-J6_new_clash-3r0-pictures` (gemini-4-carbon)

![e8-e9_fixe43e13dc_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e8-e9_fixe43e13dc_before_A.webp) ![e8-e9_fixe43e13dc_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e8-e9_fixe43e13dc_after_A.webp)

- Reply: `{'new_clash': True, 'confidence': 0.95, 'reason': 'Moving B downward causes it to intersect the horizontal grey pipe directly beneath it, which it previously cleared.'}`
- Model says: confidence 0.95; reason: Moving B downward causes it to intersect the horizontal grey pipe directly beneath it, which it previously cleared.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 82 mm

### ✅ `1-J7_pick_valid-3-pictures` (gemini-4-argon)

![e8-e9_candsc31e2ded_before.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e8-e9_candsc31e2ded_before.webp) ![e8-e9_candsc31e2ded_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e8-e9_candsc31e2ded_cand_1.webp) ![e8-e9_candsc31e2ded_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e8-e9_candsc31e2ded_cand_2.webp)

- Reply: `{'valid': [3], 'confidence': 0.95, 'reason': 'Only solution 3 moves the unlocked element B to create a clear gap from fixed element A without clashing with the slab above.'}`
- Model says: confidence 0.95; reason: Only solution 3 moves the unlocked element B to create a clear gap from fixed element A without clashing with the slab above.
- Checker: valid [3]: all picked right

### ✅ `1-J8_spatial-g0highest-pictures` (gemini-4-carbon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'D', 'confidence': 0.98, 'reason': 'The orange slab D occupies the uppermost elevation, whereas B extends downward below it, C sits near the bottom of B, and column A is underneath B.'}`
- Model says: confidence 0.98; reason: The orange slab D occupies the uppermost elevation, whereas B extends downward below it, C sits near the bottom of B, and column A is underneath B.
- Checker: -

### ❌ `1-J8_spatial-g0highest-pictures` (gemini-4-hydrogen)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/1/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'B', 'confidence': 0.98, 'reason': 'The green element B rises visibly above the top surface and perimeter rim of orange slab D, while red element C and blue column A sit below.'}`
- Model says: confidence 0.98; reason: The green element B rises visibly above the top surface and perimeter rim of orange slab D, while red element C and blue column A sit below.
- Checker: wrong

### ❌ `1-J8_spatial-g2highest-pictures` (gemini-4-carbon)

e7-e6-e4-e1_A.png e7-e6-e4-e1_C.png

- Reply: `{'answer': 'D', 'confidence': 0.85, 'reason': "D rests on top of B above C in the upper half of A, giving it the highest base and centre elevation even though A's top edge extends slightly higher."}`
- Model says: confidence 0.85; reason: D rests on top of B above C in the upper half of A, giving it the highest base and centre elevation even though A's top edge extends slightly higher.
- Checker: wrong

### ✅ `2-J2_who_moves-3-pictures` (gemini-4-neon)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e9-e8_C.webp)

- Reply: `{'mover_letter': 'A', 'confidence': 1, 'reason': 'Element B is marked with a padlock and fixed hatching, so element A is the one that can move to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element B is marked with a padlock and fixed hatching, so element A is the one that can move to resolve the clash.
- Checker: -

### ❌ `2-J3_fix-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 250, 'via_opening': 'Q', 'confidence': 0.95, 'reason': 'Move pipe A up by 250 mm so it passes cleanly through opening Q in beam B.'}`
- Model says: confidence 0.95; reason: Move pipe A up by 250 mm so it passes cleanly through opening Q in beam B.
- Checker: clash not gone: still -16 mm into the clash partner; clearance -16 mm to e1 [B] < required 25 mm

### ✅ `2-J3_fix-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 300, 'via_opening': 'Q', 'confidence': 0.9, 'reason': 'Move pipe A up 300 mm to pass cleanly through opening Q aligned directly above it in beam B, …`
- Model says: confidence 0.90; reason: Move pipe A up 300 mm to pass cleanly through opening Q aligned directly above it in beam B, below the slab.
- Checker: ok

### ❌ `2-J3_fix-3-pictures` (gemini-3.8-flash)

![e9-e8_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e9-e8_A.webp) ![e9-e8_B.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e9-e8_B.webp) ![e9-e8_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e9-e8_C.webp)

- Reply: `{'element': 'A', 'direction': 'down', 'distance_mm': 100, 'via_opening': None, 'confidence': 0.95, 'reason': 'Moving element A down by 100 mm clears the bottom of fixed element B.'}`
- Model says: confidence 0.95; reason: Moving element A down by 100 mm clears the bottom of fixed element B.
- Checker: clearance 0 mm to e8 [B] < required 25 mm

### ❌ `2-J4_opening-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_C.webp)

- Reply: `{'fitting': ['Q'], 'confidence': 1.0, 'reason': 'Opening Q is completely clear of the pipe A, whereas opening P has a collision with the pipe.'}`
- Model says: confidence 1.00; reason: Opening Q is completely clear of the pipe A, whereas opening P has a collision with the pipe.
- Checker: wrong_opening

### ❌ `2-J4_opening-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P'], 'confidence': 0.95, 'reason': 'Opening P is sufficiently large for element A, whereas opening Q is obstructed by a fixed element on the opposite side.'}`
- Model says: confidence 0.95; reason: Opening P is sufficiently large for element A, whereas opening Q is obstructed by a fixed element on the opposite side.
- Checker: wrong_opening

### ✅ `2-J4_opening-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P', 'Q'], 'confidence': 0.95, 'reason': "Both openings P and Q are visibly wider and taller than pipe A's diameter, allowing A to pass through either with a clear gap all round."}`
- Model says: confidence 0.95; reason: Both openings P and Q are visibly wider and taller than pipe A's diameter, allowing A to pass through either with a clear gap all round.
- Checker: -

### ✅ `2-J5_review-0r3-pictures` (gemini-4-hydrogen)

![e1-e4_fix819a50ec_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_fix819a50ec_before_A.webp) ![e1-e4_fix819a50ec_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_fix819a50ec_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.98, 'reason': 'Element B shifted along its axis and still passes directly through the solid section of beam A, so the clash remains.'}`
- Model says: confidence 0.98; reason: Element B shifted along its axis and still passes directly through the solid section of beam A, so the clash remains.
- Checker: reference: does not resolve the original clash; checker: fix fails: clash not gone: still -96 mm into the clash partner; clearance -96 mm to e1 [A] < required 25 mm

### ❌ `2-J5_review-3r0-pictures` (gemini-4-carbon)

![e8-e9_fixc5a05d04_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e8-e9_fixc5a05d04_before_A.webp) ![e8-e9_fixc5a05d04_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e8-e9_fixc5a05d04_after_A.webp)

- Reply: `{'resolved': False, 'confidence': 0.95, 'reason': 'Element B was lowered slightly, but its wireframe outline inside A shows that its upper portion still overlaps with element A.'}`
- Model says: confidence 0.95; reason: Element B was lowered slightly, but its wireframe outline inside A shows that its upper portion still overlaps with element A.
- Checker: reference: resolves the original clash; checker: fix passes: ok

### ✅ `2-J6_new_clash-0r1-pictures` (gemini-4-hydrogen)

![e1-e4_fix87ff6627_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_fix87ff6627_before_A.webp) ![e1-e4_fix87ff6627_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_fix87ff6627_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.95, 'reason': 'Element B moved up and toward the left end of A, remaining well clear of the grey slab below and all other surrounding elements.'}`
- Model says: confidence 0.95; reason: Element B moved up and toward the left end of A, remaining well clear of the grey slab below and all other surrounding elements.
- Checker: reference: no new clash; checker: nothing new within 25 mm; least clearance 50 mm

### ❌ `2-J7_pick_valid-0-pictures` (gemini-4-carbon)

![e1-e4_cands3b64bfef_before.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_cands3b64bfef_before.webp) ![e1-e4_cands3b64bfef_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_cands3b64bfef_cand_1.webp) ![e1-e4_cands3b64bfef_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_cands3b64bfef_cand_2.webp)

- Reply: `{'valid': [2], 'confidence': 0.98, 'reason': 'Only 2 routes pipe B cleanly through opening Q; 1 moves structural beam A, 3 clashes with the existing pipe in P, and 4 clashes with the ceiling slab bel…`
- Model says: confidence 0.98; reason: Only 2 routes pipe B cleanly through opening Q; 1 moves structural beam A, 3 clashes with the existing pipe in P, and 4 clashes with the ceiling slab below A.
- Checker: picked 2, invalid: clash not gone: still -99 mm into the clash partner; clearance -99 mm to e1 [A] < required 25 mm; does not pass through opening o1 [Q]; missed 4, valid (least clearance 50 mm)

### ❌ `2-J7_pick_valid-0-pictures` (gemini-4-hydrogen)

![e1-e4_cands3b64bfef_before.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_cands3b64bfef_before.webp) ![e1-e4_cands3b64bfef_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_cands3b64bfef_cand_1.webp) ![e1-e4_cands3b64bfef_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e1-e4_cands3b64bfef_cand_2.webp)

- Reply: `{'valid': [1], 'confidence': 0.98, 'reason': 'Only solution 1 shifts pipe B cleanly through opening Q in element A with clear gaps all round; solutions 2, 3, and 4 still clash with solid parts of A.'}`
- Model says: confidence 0.98; reason: Only solution 1 shifts pipe B cleanly through opening Q in element A with clear gaps all round; solutions 2, 3, and 4 still clash with solid parts of A.
- Checker: picked 1, invalid: structure stays: the mover is structure; clearance -260 mm to e3 [J] < required 25 mm; new hits: e6 [G]; missed 4, valid (least clearance 50 mm)

### ✅ `2-J7_pick_valid-3-pictures` (gemini-4-argon)

e8-e9_candsd16890f1_before.png e8-e9_candsd16890f1_cand_1.png e8-e9_candsd16890f1_cand_2.png

- Reply: `{'valid': [2], 'confidence': 0.95, 'reason': 'Only solution 2 moves the unlocked element B to provide a clear gap below A without moving locked element A (as in 3) or leaving a clash (as in 1 and 4).…`
- Model says: confidence 0.95; reason: Only solution 2 moves the unlocked element B to provide a clear gap below A without moving locked element A (as in 3) or leaving a clash (as in 1 and 4).
- Checker: valid [2]: all picked right

### ✅ `2-J7_pick_valid-3-pictures` (gemini-4-carbon)

e8-e9_candsd16890f1_before.png e8-e9_candsd16890f1_cand_1.png e8-e9_candsd16890f1_cand_2.png

- Reply: `{'valid': [2], 'confidence': 0.95, 'reason': 'Only solution 2 moves unlocked element B to leave a clear gap from A and surrounding services; 1 has no clear gap, 3 moves fixed element A, and 4 still c…`
- Model says: confidence 0.95; reason: Only solution 2 moves unlocked element B to leave a clear gap from A and surrounding services; 1 has no clear gap, 3 moves fixed element A, and 4 still clashes.
- Checker: valid [2]: all picked right

### ❌ `2-J7_pick_valid-3-pictures` (gemini-4-hydrogen)

e8-e9_candsd16890f1_before.png e8-e9_candsd16890f1_cand_1.png e8-e9_candsd16890f1_cand_2.png

- Reply: `{'valid': [3], 'confidence': 0.85, 'reason': 'Solution 3 lowers B enough to leave a clear gap below fixed A without hitting the slab or pipes below, while 1 leaves B touching or too close to A and 2 …`
- Model says: confidence 0.85; reason: Solution 3 lowers B enough to leave a clear gap below fixed A without hitting the slab or pipes below, while 1 leaves B touching or too close to A and 2 and 4 still clash.
- Checker: missed 2, valid (least clearance 83 mm); picked 3, invalid: locked: e8 [A] must not move

### ✅ `2-J8_spatial-g2order-pictures` (gemini-4-hydrogen)

![e7-e6-e3-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e7-e6-e3-e1_A.webp) ![e7-e6-e3-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e7-e6-e3-e1_C.webp)

- Reply: `{'order': ['C', 'A', 'B'], 'confidence': 0.95, 'reason': 'C is positioned underneath A, A sits near the top of D below B, and the green beam B is highest.'}`
- Model says: confidence 0.95; reason: C is positioned underneath A, A sits near the top of D below B, and the green beam B is highest.
- Checker: -

### ✅ `2-J8_spatial-g2order-pictures` (gemini-4-neon)

![e7-e6-e3-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e7-e6-e3-e1_A.webp) ![e7-e6-e3-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/2/render/e7-e6-e3-e1_C.webp)

- Reply: `{'order': ['C', 'A', 'B'], 'confidence': 0.95, 'reason': 'Both views show teal element C positioned directly underneath red element A, while green beam B sits clearly above A at the top of column D.'}`
- Model says: confidence 0.95; reason: Both views show teal element C positioned directly underneath red element A, while green beam B sits clearly above A at the top of column D.
- Checker: -

### ❌ `3-J2_who_moves-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_C.webp)

- Reply: `{'mover_letter': 'B', 'confidence': 1, 'reason': 'Element A is fixed with a padlock while element B can be moved to resolve the clash.'}`
- Model says: confidence 1.00; reason: Element A is fixed with a padlock while element B can be moved to resolve the clash.
- Checker: wrong_element

### ✅ `3-J3_fix-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_C.webp)

- Reply: `{'element': 'A', 'direction': 'down', 'distance_mm': 500, 'via_opening': None, 'confidence': 1.0, 'reason': 'Moving element A down by 500 mm clears the clash with element B entirely.'}`
- Model says: confidence 1.00; reason: Moving element A down by 500 mm clears the clash with element B entirely.
- Checker: ok

### ✅ `3-J4_opening-0-pictures` (gemini-3.5-flash-lite)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_C.webp)

- Reply: `{'fitting': ['P'], 'confidence': 1.0, 'reason': 'Element A passes completely through the opening P with a clear gap all around.'}`
- Model says: confidence 1.00; reason: Element A passes completely through the opening P with a clear gap all around.
- Checker: -

### ❌ `3-J4_opening-0-pictures` (gemini-3.8-flash)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_C.webp)

- Reply: `{'fitting': [], 'confidence': 1, 'reason': 'Element A is wider than opening P, so it cannot pass through with a clear gap all round.'}`
- Model says: confidence 1.00; reason: Element A is wider than opening P, so it cannot pass through with a clear gap all round.
- Checker: wrong_opening

### ❌ `3-J4_opening-0-pictures` (gemini-4-argon)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_C.webp)

- Reply: `{'fitting': [], 'confidence': 0.99, 'reason': 'Element A is taller than opening P, so it cannot pass through with a clear gap all around.'}`
- Model says: confidence 0.99; reason: Element A is taller than opening P, so it cannot pass through with a clear gap all around.
- Checker: wrong_opening

### ❌ `3-J4_opening-0-pictures` (gemini-4-hydrogen)

![e4-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_A.webp) ![e4-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_B.webp) ![e4-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1_C.webp)

- Reply: `{'fitting': [], 'confidence': 0.98, 'reason': 'Opening P is narrower than element A in width and offset upward, so A clashes with B and cannot pass through with a clear gap all round.'}`
- Model says: confidence 0.98; reason: Opening P is narrower than element A in width and offset upward, so A clashes with B and cannot pass through with a clear gap all round.
- Checker: wrong_opening

### ❌ `3-J6_new_clash-3r4-pictures` (gemini-4-carbon)

e8-e9_fix3967b809_before_A.png e8-e9_fix3967b809_after_A.png

- Reply: `{'new_clash': False, 'confidence': 0.92, 'reason': 'Element B moved upward clear of pipe A into open space without intersecting or touching any surrounding grey building elements.'}`
- Model says: confidence 0.92; reason: Element B moved upward clear of pipe A into open space without intersecting or touching any surrounding grey building elements.
- Checker: reference: new clash; checker: move hits e2 [T] (new, within 25 mm)

### ❌ `3-J7_pick_valid-0-pictures` (gemini-4-carbon)

![e1-e4_candsfaf3279b_before.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e1-e4_candsfaf3279b_before.webp) ![e1-e4_candsfaf3279b_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e1-e4_candsfaf3279b_cand_1.webp) ![e1-e4_candsfaf3279b_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e1-e4_candsfaf3279b_cand_2.webp)

- Reply: `{'valid': [2], 'confidence': 0.97, 'reason': 'Only 2 routes duct B cleanly through opening P with clearance from all elements; 1 hits the fixed pipe, 3 still clashes with A, and 4 moves structural be…`
- Model says: confidence 0.97; reason: Only 2 routes duct B cleanly through opening P with clearance from all elements; 1 hits the fixed pipe, 3 still clashes with A, and 4 moves structural beam A.
- Checker: missed 3, valid (least clearance 50 mm)

### ✅ `3-J7_pick_valid-3-pictures` (gemini-4-hydrogen)

![e8-e9_cands0f73b6ca_before.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e8-e9_cands0f73b6ca_before.webp) ![e8-e9_cands0f73b6ca_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e8-e9_cands0f73b6ca_cand_1.webp) ![e8-e9_cands0f73b6ca_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e8-e9_cands0f73b6ca_cand_2.webp)

- Reply: `{'valid': [1], 'confidence': 0.95, 'reason': 'Only solution 1 moves unfixed element B far enough down to clear fixed pipe A with a gap; solutions 2, 3, and 4 still leave A and B clashing.'}`
- Model says: confidence 0.95; reason: Only solution 1 moves unfixed element B far enough down to clear fixed pipe A with a gap; solutions 2, 3, and 4 still leave A and B clashing.
- Checker: valid [1]: all picked right

### ✅ `3-J8_spatial-g0highest-pictures` (gemini-4-hydrogen)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1-e2-e3_C.webp)

- Reply: `{'answer': 'D', 'confidence': 0.99, 'reason': 'D is the purple horizontal slab at the top of the model, sitting directly above beams A and C and column B in both views.'}`
- Model says: confidence 0.99; reason: D is the purple horizontal slab at the top of the model, sitting directly above beams A and C and column B in both views.
- Checker: -

### ❌ `3-J9_relation-r4-pictures` (gemini-4-carbon)

![e4-e1-e2-e3_A.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1-e2-e3_A.webp) ![e4-e1-e2-e3_C.png](../sample-run/gemini-3.8-flash-7/scenes/3/render/e4-e1-e2-e3_C.webp)

- Reply: `{'relation': 'supports', 'confidence': 0.92, 'reason': 'Beam A sits flush beneath slab D with its top surface directly carrying the underside of the slab.'}`
- Model says: confidence 0.92; reason: Beam A sits flush beneath slab D with its top surface directly carrying the underside of the slab.
- Checker: wrong

### ❌ `3-J9_relation-r5-pictures` (gemini-4-hydrogen)

e7-e6-e1-e2_A.png e7-e6-e1-e2_C.png

- Reply: `{'relation': 'clashes', 'confidence': 0.95, 'reason': 'Pipe A cuts directly through the solid lower volume of beam D where there is no opening.'}`
- Model says: confidence 0.95; reason: Pipe A cuts directly through the solid lower volume of beam D where there is no opening.
- Checker: wrong

### ❌ `4-J4_opening-0-pictures` (gemini-4-argon)

![e3-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e3-e1_A.webp) ![e3-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e3-e1_B.webp) ![e3-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e3-e1_C.webp)

- Reply: `{'fitting': [], 'confidence': 0.99, 'reason': 'Element A is vertically misaligned with opening P, passing below the opening and clashing with the bottom of beam B.'}`
- Model says: confidence 0.99; reason: Element A is vertically misaligned with opening P, passing below the opening and clashing with the bottom of beam B.
- Checker: wrong_opening

### ✅ `4-J5_review-0r3-pictures` (gemini-4-neon)

e1-e3_fixb3f2e4c9_before_A.png e1-e3_fixb3f2e4c9_after_A.png

- Reply: `{'resolved': False, 'confidence': 0.98, 'reason': 'Element B only shifted slightly along its own longitudinal axis and still passes directly through element A, so the clash remains unresolved.'}`
- Model says: confidence 0.98; reason: Element B only shifted slightly along its own longitudinal axis and still passes directly through element A, so the clash remains unresolved.
- Checker: reference: does not resolve the original clash; checker: fix fails: clash not gone: still -205 mm into the clash partner; clearance -205 mm to e1 [A] < required 25 mm

### ❌ `4-J6_new_clash-3r4-pictures` (gemini-4-hydrogen)

e7-e8_fixa90dc249_before_A.png e7-e8_fixa90dc249_after_A.png

- Reply: `{'new_clash': False, 'confidence': 0.9, 'reason': 'B moves straight up above fixed pipe A; since A sits above the thin grey pipe behind it and B remains well clear of the left grey beam, B introduces…`
- Model says: confidence 0.90; reason: B moves straight up above fixed pipe A; since A sits above the thin grey pipe behind it and B remains well clear of the left grey beam, B introduces no new clashes.
- Checker: reference: new clash; checker: move hits e2 [D] (new, within 25 mm)

### ✅ `4-J7_pick_valid-0-pictures` (gemini-4-carbon)

![e1-e3_cands2ce33d8e_before.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e1-e3_cands2ce33d8e_before.webp) ![e1-e3_cands2ce33d8e_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e1-e3_cands2ce33d8e_cand_1.webp) ![e1-e3_cands2ce33d8e_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e1-e3_cands2ce33d8e_cand_2.webp)

- Reply: `{'valid': [3], 'confidence': 0.95, 'reason': "Only solution 3 routes B cleanly through A's opening with clear gaps from A and the adjacent grey tray; 1 hits the grey tray, while 2 and 4 fail to clear…`
- Model says: confidence 0.95; reason: Only solution 3 routes B cleanly through A's opening with clear gaps from A and the adjacent grey tray; 1 hits the grey tray, while 2 and 4 fail to clear A.
- Checker: valid [3]: all picked right

### ✅ `4-J8_spatial-g0highest-pictures` (gemini-4-neon)

![e3-e1-e2-e4_A.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e3-e1-e2-e4_A.webp) ![e3-e1-e2-e4_C.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e3-e1-e2-e4_C.webp)

- Reply: `{'answer': 'B', 'confidence': 0.95, 'reason': 'Across both views, the teal slab B sits at the top, while elements A, C, and D all lie underneath it and shift below its lower edges.'}`
- Model says: confidence 0.95; reason: Across both views, the teal slab B sits at the top, while elements A, C, and D all lie underneath it and shift below its lower edges.
- Checker: -

### ✅ `4-J9_relation-o0-pictures` (gemini-4-neon)

![e3-e1-e2-e4_A.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e3-e1-e2-e4_A.webp) ![e3-e1-e2-e4_C.png](../sample-run/gemini-3.8-flash-7/scenes/4/render/e3-e1-e2-e4_C.webp)

- Reply: `{'passes': False, 'confidence': 0.98, 'reason': 'Element B is the large teal horizontal slab, whereas opening P is a small cutout in purple beam A through which orange duct C passes, not B.'}`
- Model says: confidence 0.98; reason: Element B is the large teal horizontal slab, whereas opening P is a small cutout in purple beam A through which orange duct C passes, not B.
- Checker: -

### ❌ `5-J4_opening-0-pictures` (gemini-4-carbon)

![e3-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e3-e1_A.webp) ![e3-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e3-e1_B.webp) ![e3-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e3-e1_C.webp)

- Reply: `{'fitting': [], 'confidence': 0.98, 'reason': 'Opening P is narrower than element A, so A cannot pass through it with a clear gap.'}`
- Model says: confidence 0.98; reason: Opening P is narrower than element A, so A cannot pass through it with a clear gap.
- Checker: wrong_opening

### ❌ `5-J5_review-0r5-pictures` (gemini-4-hydrogen)

e1-e3_fixde388d32_before_A.png e1-e3_fixde388d32_after_A.png

- Reply: `{'resolved': False, 'confidence': 0.95, 'reason': 'Element B was moved too far northwest and now overlaps the solid part of A on the northwest side of the opening.'}`
- Model says: confidence 0.95; reason: Element B was moved too far northwest and now overlaps the solid part of A on the northwest side of the opening.
- Checker: reference: resolves the original clash; checker: fix fails: clearance -50 mm to e4 [K] < required 25 mm; new hits: e4 [K]

### ❌ `5-J5_review-0r5-pictures` (gemini-4-neon)

e1-e3_fixde388d32_before_A.png e1-e3_fixde388d32_after_A.png

- Reply: `{'resolved': False, 'confidence': 0.95, 'reason': 'Element B moved too far northwest past the opening in A and still overlaps the solid portion of element A on the left side of the opening.'}`
- Model says: confidence 0.95; reason: Element B moved too far northwest past the opening in A and still overlaps the solid portion of element A on the left side of the opening.
- Checker: reference: resolves the original clash; checker: fix fails: clearance -50 mm to e4 [K] < required 25 mm; new hits: e4 [K]

### ❌ `5-J6_new_clash-0r4-pictures` (gemini-4-hydrogen)

![e1-e3-e4_fix7ebd60bd_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e1-e3-e4_fix7ebd60bd_before_A.webp) ![e1-e3-e4_fix7ebd60bd_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e1-e3-e4_fix7ebd60bd_after_A.webp)

- Reply: `{'new_clash': False, 'confidence': 0.9, 'reason': 'A already intersects C in the first view, and after moving southwest A remains clear of the fixed striped element and all other parts.'}`
- Model says: confidence 0.90; reason: A already intersects C in the first view, and after moving southwest A remains clear of the fixed striped element and all other parts.
- Checker: reference: new clash; checker: move hits e5 [T] (new, within 25 mm)

### ✅ `5-J7_pick_valid-3-pictures` (gemini-3.5-flash-lite)

![e7-e8_cands1d7b0edd_before.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e7-e8_cands1d7b0edd_before.webp) ![e7-e8_cands1d7b0edd_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e7-e8_cands1d7b0edd_cand_1.webp) ![e7-e8_cands1d7b0edd_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e7-e8_cands1d7b0edd_cand_2.webp)

- Reply: `{'valid': [4], 'confidence': 1.0, 'reason': 'Solution 4 correctly moves the un-lockable element B to clear the clash while maintaining correct positioning.'}`
- Model says: confidence 1.00; reason: Solution 4 correctly moves the un-lockable element B to clear the clash while maintaining correct positioning.
- Checker: valid [4]: all picked right

### ✅ `5-J7_pick_valid-3-pictures` (gemini-3.8-flash)

![e7-e8_cands1d7b0edd_before.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e7-e8_cands1d7b0edd_before.webp) ![e7-e8_cands1d7b0edd_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e7-e8_cands1d7b0edd_cand_1.webp) ![e7-e8_cands1d7b0edd_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/5/render/e7-e8_cands1d7b0edd_cand_2.webp)

- Reply: `{'valid': [4], 'confidence': 0.95, 'reason': 'Element A is fixed with a padlock and cannot move; in solution 4, element B is moved downwards, successfully resolving the clash with a clear gap.'}`
- Model says: confidence 0.95; reason: Element A is fixed with a padlock and cannot move; in solution 4, element B is moved downwards, successfully resolving the clash with a clear gap.
- Checker: valid [4]: all picked right

### ❌ `6-J3_fix-3-pictures` (gemini-4-carbon)

![e10-e9_A.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_A.webp) ![e10-e9_B.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_B.webp) ![e10-e9_C.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_C.webp)

- Reply: `{'element': 'A', 'direction': 'up', 'distance_mm': 300, 'via_opening': None, 'confidence': 0.95, 'reason': 'Element B is fixed and element A rests on a slab below, so lifting A up by 300 mm clears th…`
- Model says: confidence 0.95; reason: Element B is fixed and element A rests on a slab below, so lifting A up by 300 mm clears the top of B with a 50 mm gap into open space.
- Checker: not allowed: e10 [A] may not move up; clearance -126 mm to e3 [F] < required 25 mm; new hits: e3 [F]

### ❌ `6-J4_opening-0-pictures` (gemini-4-carbon)

![e5-e1_A.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e5-e1_A.webp) ![e5-e1_B.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e5-e1_B.webp) ![e5-e1_C.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e5-e1_C.webp)

- Reply: `{'fitting': [], 'confidence': 0.98, 'reason': 'Element A is wider than opening P and clashes with element B, leaving no clear gap around it.'}`
- Model says: confidence 0.98; reason: Element A is wider than opening P and clashes with element B, leaving no clear gap around it.
- Checker: wrong_opening

### ❌ `6-J5_review-3r2-pictures` (gemini-4-neon)

![e10-e9_fix77a9fe38_before_A.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_fix77a9fe38_before_A.webp) ![e10-e9_fix77a9fe38_after_A.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_fix77a9fe38_after_A.webp)

- Reply: `{'resolved': True, 'confidence': 0.92, 'reason': "Element A has been moved upward so its bottom edge passes cleanly in front of and above element B, with B no longer entering A's side face; they no l…`
- Model says: confidence 0.92; reason: Element A has been moved upward so its bottom edge passes cleanly in front of and above element B, with B no longer entering A's side face; they no longer overlap.
- Checker: reference: does not resolve the original clash; checker: fix fails: not allowed: e10 [A] may not move up; clash not gone: still -115 mm into the clash partner; clearance -115 mm to e9 [B] < required 25 mm

### ✅ `6-J7_pick_valid-3-pictures` (gemini-3.8-flash)

![e10-e9_cands0a8cd6e4_before.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_cands0a8cd6e4_before.webp) ![e10-e9_cands0a8cd6e4_cand_1.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_cands0a8cd6e4_cand_1.webp) ![e10-e9_cands0a8cd6e4_cand_2.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e10-e9_cands0a8cd6e4_cand_2.webp)

- Reply: `{'valid': [4], 'confidence': 0.95, 'reason': 'B is fixed and cannot move (eliminating 2). In 1 and 3, A still clashes with B. In 4, A is lowered sufficiently to provide clear separation without colli…`
- Model says: confidence 0.95; reason: B is fixed and cannot move (eliminating 2). In 1 and 3, A still clashes with B. In 4, A is lowered sufficiently to provide clear separation without colliding with surrounding elements.
- Checker: valid [4]: all picked right

### ❌ `6-J8_spatial-g0between-pictures` (gemini-4-hydrogen)

![e5-e1-e3-e4_A.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e5-e1-e3-e4_A.webp) ![e5-e1-e3-e4_C.png](../sample-run/gemini-3.8-flash-7/scenes/6/render/e5-e1-e3-e4_C.webp)

- Reply: `{'answer': 'none', 'confidence': 0.95, 'reason': 'Both C and D overlap B vertically, as B extends both above and below each of them, so neither is strictly between A and B in height.'}`
- Model says: confidence 0.95; reason: Both C and D overlap B vertically, as B extends both above and below each of them, so neither is strictly between A and B in height.
- Checker: wrong
