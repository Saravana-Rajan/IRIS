# Guessability audit — `server/runs/frontier-complete`

Models: gemini-3.5-flash-lite, gemini-3.8-flash, gemini-4-argon. Unparsed / failed replies count as wrong (as in score.py).

## 1. Chance and majority baselines per job

Chance = mean over base questions of P(uniform random schema-valid answer is right). Majority = always giving the most common truth answer of each question format within the job.

| Job | n questions | Chance | Majority baseline | Most common answer (per format) | Chance basis |
|---|---|---|---|---|---|
| J1_sort | 56 | 42% | 50% | `sort` {"answer": "a"} 14/28; `binary` {"clash": true} 14/28 | 1/3 options (28); yes/no (28) |
| J2_who_moves | 14 | 50% | 86% | `who_moves` {"mover_letter": "A"} 12/14 | 1/2 options (14) |
| J3_fix | 14 | – | – | n/a: exact truth fix is one of many passing fixes | n/a: free-form move (element, direction, mm, opening) graded by geometry; many fixes pass (14) |
| J4_opening | 7 | 38% | 71% | `opening` {"fitting": ["P"]} 5/7 | 1/2 subsets (4); 1/4 subsets (2); 1/8 subsets (1) |
| J5_review | 28 | 50% | 50% | `resolves_original` {"resolved": true} 14/28 | yes/no (28) |
| J6_new_clash | 28 | 50% | 50% | `new_clash` {"new_clash": false} 14/28 | yes/no (28) |
| J7_pick_valid | 14 | 6% | 29% | `pick_valid` {"valid": [4]} 4/14 | 1/16 subsets (14) |
| J8_spatial | 65 | 23% | 34% | `between` {"answer": "none"} 8/21; `highest` {"answer": "D"} 9/21; `order` {"order": ["C", "D", "B", "A"]} 3/21; `north` {"answer": "C"} 2/2 | 1/3 options (21); 1/4 options (20); 1/24 orderings (16); 1/6 orderings (5) |
| J9_relation | 72 | 18% | 29% | `relation` {"relation": "clashes"} 14/65; `passes_opening` {"passes": false} 7/7 | 1/7 options (65); yes/no (7) |

## 2. Accuracy by mode and vision lift (per model x job)

Cells: accuracy [Wilson 95% CI] n. Lift = pictures − no_image, paired on the same base question [bootstrap 95% CI]. † = this model's no_image CI lower bound is above chance.

| Model | Job | pictures | no_image | swapped | pictures_text | Vision lift |
|---|---|---|---|---|---|---|
| gemini-3.5-flash-lite | J1_sort | 59% [46%, 71%] n=56 | 36% [24%, 49%] n=56 | 40% [12%, 77%] n=5 | 100% [57%, 100%] n=5 | +23% [+2%, +45%] n=56 |
| gemini-3.5-flash-lite | J2_who_moves | 64% [39%, 84%] n=14 | 86% [60%, 96%] n=14 † | 100% [57%, 100%] n=5 | 100% [57%, 100%] n=5 | -21% [-50%, +7%] n=14 |
| gemini-3.5-flash-lite | J3_fix | 7% [1%, 31%] n=14 | 0% [0%, 22%] n=14 | 0% [0%, 43%] n=5 | 0% [0%, 43%] n=5 | +7% [+0%, +21%] n=14 |
| gemini-3.5-flash-lite | J4_opening | 43% [16%, 75%] n=7 | 0% [0%, 35%] n=7 | 40% [12%, 77%] n=5 | 20% [4%, 62%] n=5 | +43% [+14%, +71%] n=7 |
| gemini-3.5-flash-lite | J5_review | 50% [33%, 67%] n=28 | 50% [33%, 67%] n=28 | 60% [23%, 88%] n=5 | 60% [23%, 88%] n=5 | +0% [-29%, +29%] n=28 |
| gemini-3.5-flash-lite | J6_new_clash | 54% [36%, 70%] n=28 | 50% [33%, 67%] n=28 | 60% [23%, 88%] n=5 | 60% [23%, 88%] n=5 | +4% [+0%, +11%] n=28 |
| gemini-3.5-flash-lite | J7_pick_valid | 7% [1%, 31%] n=14 | 0% [0%, 22%] n=14 | 20% [4%, 62%] n=5 | 20% [4%, 62%] n=5 | +7% [+0%, +21%] n=14 |
| gemini-3.5-flash-lite | J8_spatial | 54% [42%, 65%] n=65 | 23% [15%, 35%] n=65 | 20% [4%, 62%] n=5 | 80% [38%, 96%] n=5 | +31% [+14%, +46%] n=65 |
| gemini-3.5-flash-lite | J9_relation | 38% [27%, 49%] n=72 | 26% [18%, 38%] n=72 | 20% [4%, 62%] n=5 | 80% [38%, 96%] n=5 | +11% [-1%, +22%] n=72 |
| gemini-3.8-flash | J1_sort | 77% [64%, 86%] n=56 | 34% [23%, 47%] n=56 | 0% [0%, 43%] n=5 | 100% [57%, 100%] n=5 | +43% [+29%, +59%] n=56 |
| gemini-3.8-flash | J2_who_moves | 100% [78%, 100%] n=14 | 71% [45%, 88%] n=14 | 0% [0%, 43%] n=5 | 100% [57%, 100%] n=5 | +29% [+7%, +50%] n=14 |
| gemini-3.8-flash | J3_fix | 71% [45%, 88%] n=14 | 29% [12%, 55%] n=14 | 20% [4%, 62%] n=5 | 80% [38%, 96%] n=5 | +43% [+7%, +79%] n=14 |
| gemini-3.8-flash | J4_opening | 29% [8%, 64%] n=7 | 14% [3%, 51%] n=7 | 0% [0%, 43%] n=5 | 80% [38%, 96%] n=5 | +14% [+0%, +43%] n=7 |
| gemini-3.8-flash | J5_review | 50% [33%, 67%] n=28 | 43% [27%, 61%] n=28 | 40% [12%, 77%] n=5 | 40% [12%, 77%] n=5 | +7% [-29%, +39%] n=28 |
| gemini-3.8-flash | J6_new_clash | 71% [53%, 85%] n=28 | 50% [33%, 67%] n=28 | 20% [4%, 62%] n=5 | 60% [23%, 88%] n=5 | +21% [-4%, +43%] n=28 |
| gemini-3.8-flash | J7_pick_valid | 14% [4%, 40%] n=14 | 7% [1%, 31%] n=14 | 0% [0%, 43%] n=5 | 40% [12%, 77%] n=5 | +7% [-14%, +29%] n=14 |
| gemini-3.8-flash | J8_spatial | 58% [46%, 70%] n=65 | 22% [13%, 33%] n=65 | 20% [4%, 62%] n=5 | 100% [57%, 100%] n=5 | +37% [+23%, +51%] n=65 |
| gemini-3.8-flash | J9_relation | 56% [44%, 66%] n=72 | 22% [14%, 33%] n=72 | 0% [0%, 43%] n=5 | 80% [38%, 96%] n=5 | +33% [+21%, +47%] n=72 |
| gemini-4-argon | J1_sort | 100% [94%, 100%] n=56 | 38% [26%, 51%] n=56 | 0% [0%, 43%] n=5 | 100% [57%, 100%] n=5 | +62% [+50%, +75%] n=56 |
| gemini-4-argon | J2_who_moves | 100% [78%, 100%] n=14 | 71% [45%, 88%] n=14 | 0% [0%, 43%] n=5 | 100% [57%, 100%] n=5 | +29% [+7%, +57%] n=14 |
| gemini-4-argon | J3_fix | 64% [39%, 84%] n=14 | 14% [4%, 40%] n=14 | 20% [4%, 62%] n=5 | 80% [38%, 96%] n=5 | +50% [+21%, +79%] n=14 |
| gemini-4-argon | J4_opening | 43% [16%, 75%] n=7 | 57% [25%, 84%] n=7 | 0% [0%, 43%] n=5 | 100% [57%, 100%] n=5 | -14% [-71%, +71%] n=7 |
| gemini-4-argon | J5_review | 64% [46%, 79%] n=28 | 46% [30%, 64%] n=28 | 40% [12%, 77%] n=5 | 40% [12%, 77%] n=5 | +18% [-11%, +43%] n=28 |
| gemini-4-argon | J6_new_clash | 71% [53%, 85%] n=28 | 43% [27%, 61%] n=28 | 40% [12%, 77%] n=5 | 60% [23%, 88%] n=5 | +29% [+4%, +54%] n=28 |
| gemini-4-argon | J7_pick_valid | 43% [21%, 67%] n=14 | 7% [1%, 31%] n=14 | 20% [4%, 62%] n=5 | 40% [12%, 77%] n=5 | +36% [+14%, +64%] n=14 |
| gemini-4-argon | J8_spatial | 62% [49%, 72%] n=65 | 17% [10%, 28%] n=65 | 40% [12%, 77%] n=5 | 100% [57%, 100%] n=5 | +45% [+28%, +60%] n=65 |
| gemini-4-argon | J9_relation | 67% [55%, 76%] n=72 | 21% [13%, 32%] n=72 | 0% [0%, 43%] n=5 | 80% [38%, 96%] n=5 | +46% [+32%, +60%] n=72 |

## 3. Blind-guessable flag

Flagged if pooled no_image accuracy (all models) has Wilson lower bound > chance, or majority baseline ≥ 60%. For checker-graded jobs (chance n/a) a 10% floor stands in for chance.

| Job | Chance | Majority | no_image pooled | Blind-guessable | Why |
|---|---|---|---|---|---|
| J1_sort | 42% | 50% | 36% [29%, 43%] n=168 | no | – |
| J2_who_moves | 50% | 86% | 76% [61%, 87%] n=42 | **YES** | no_image CI low 61% > chance 50%; majority baseline 86% >= 60% |
| J3_fix | – | – | 14% [7%, 28%] n=42 | no | – |
| J4_opening | 38% | 71% | 24% [11%, 45%] n=21 | **YES** | majority baseline 71% >= 60% |
| J5_review | 50% | 50% | 46% [36%, 57%] n=84 | no | – |
| J6_new_clash | 50% | 50% | 48% [37%, 58%] n=84 | no | – |
| J7_pick_valid | 6% | 29% | 5% [1%, 16%] n=42 | no | – |
| J8_spatial | 23% | 34% | 21% [15%, 27%] n=195 | no | – |
| J9_relation | 18% | 29% | 23% [18%, 29%] n=216 | **YES** | no_image CI low 18% > chance 18% |

## 4. Vision-required subset

Jobs: J1_sort, J3_fix, J5_review, J6_new_clash, J7_pick_valid, J8_spatial

| Model | pictures on subset | no_image on subset |
|---|---|---|
| gemini-3.5-flash-lite | 48% [42%, 55%] n=205 | 31% [25%, 37%] n=205 |
| gemini-3.8-flash | 62% [55%, 68%] n=205 | 31% [25%, 38%] n=205 |
| gemini-4-argon | 73% [66%, 78%] n=205 | 29% [23%, 36%] n=205 |
