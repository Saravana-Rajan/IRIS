# Partial Gemini 4 runs, compared with gemini-4-argon on the same questions

These models answered only part of the 298 picture questions before Vertex AI's per-project token quota for them ran out. Their raw accuracy is not comparable with the complete runs (they answered a different, smaller subset), so each one is compared with **gemini-4-argon** on exactly the questions both answered.

| Model | Shared picture questions | Model accuracy [95% Wilson CI] | gemini-4-argon on the same questions | Δ (model − ref) [95% bootstrap CI] | Only model right | Only ref right | McNemar p (exact) |
| --- | --: | --: | --: | --: | --: | --: | --: |
| **gemini-4-carbon** | 124 | 81.5% [74–87] | 79.0% | +2.4 pts [-2.4, +8.1] | 7 | 4 | 0.549 |
| **gemini-4-hydrogen** | 79 | 63.3% [52–73] | 73.4% | -10.1 pts [-22.8, +1.3] | 7 | 15 | 0.134 |
| **gemini-4-neon** | 23 | 91.3% [73–98] | 78.3% | +13.0 pts [-4.3, +30.4] | 4 | 1 | 0.375 |

A difference is only meaningful when its bootstrap CI excludes 0 and the McNemar p is below 0.05.
Complete models (ranked in leaderboard.md): gemini-3.5-flash-lite, gemini-3.8-flash, gemini-4-argon.
