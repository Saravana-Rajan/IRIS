# Iris VisionBench leaderboard

Source: `server/runs/frontier-complete` · 3 model(s) · accuracy in % with 95% bootstrap CI (seeded, 2000 resamples).

## Findings

- **gemini-4-argon** has the highest picture accuracy, 71.8% (95% CI 67–77%). Its lead over every other model is significant (exact McNemar on paired items, Holm-adjusted p<0.05).
- **Opening selection** is the hardest category (mean picture accuracy 38.1%; lowest for 2 of 3 models). The easiest is Element selection (88.1%); per-category n is small, so read the ordering as indicative, not ranked.
- **Seeing vs reasoning gap:** adding the measured facts as text changes accuracy by +19.3 pts on average over paired questions; the gain is significant (95% CI excludes 0) for gemini-4-argon, gemini-3.8-flash. Given the geometry in words, these models mostly answer correctly, so much of the error is in reading the picture, not in reasoning.
- **Pictures matter:** vision lift (pictures − no image, paired) is +14.8 pts to +41.9 pts, significant for every model. Swapping in the wrong scene's picture lowers accuracy by 31.9 pts on average (significant for 2 of 3), confirming the answers depend on the image.
- **Overconfidence:** All models are significantly overconfident on pictures — mean stated confidence exceeds accuracy by +23.5 pts to +52.0 pts (bootstrap CI above 0); 27.5%–53.7% of answers are confidently wrong (confidence ≥ 0.8 and incorrect).
- **Cost:** gemini-3.5-flash-lite is the cheapest per correct picture answer at $0.0031 vs $0.0162 for gemini-4-argon (5.3× cheaper); its accuracy is 25.5 pts behind gemini-4-argon, a significant gap (Holm p<0.001).

## Leaderboard (sorted by pictures accuracy)

| Model | Pictures [95% CI] | No image | Swapped | Pictures + text | Vision lift | ECE | Conf. wrong | $ / question | $ / correct | Median latency | n |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| **gemini-4-argon** | 71.8% [67–77] | 29.9% | 17.8% | 77.8% | +41.9* | 0.235 | 27.5% | $0.0117 | $0.0162 | 12.3 s | 298 |
| **gemini-3.8-flash** | 61.4% [56–67] | 30.5% | 11.1% | 75.6% | +30.9* | 0.348 | 38.3% | $0.0150 | $0.0245 | 19.2 s | 298 |
| **gemini-3.5-flash-lite** | 46.3% [41–52] | 31.5% | 40.0% | 57.8% | +14.8* | 0.520 | 53.7% | $0.0014 | $0.0031 | 6.2 s | 298 |

*Pictures / No image / Swapped / Pictures + text* = accuracy of the same base questions asked with the rendered views, with no image, with another scene's views, and with views plus measured facts. Control-mode n per model: no image [298], swapped [45], pictures + text [45]. *Vision lift* = pictures − no image in points, paired on the questions asked in both modes (* = 95% CI excludes 0). *ECE* = expected calibration error on pictures (5 equal-width buckets; 0 is perfect). *Conf. wrong* = share of picture answers with confidence ≥ 0.8 that are wrong. Cost and latency are per picture-mode call (from the run cache); *$ / correct* = total picture cost ÷ correct picture answers. *n* = picture questions.

## Accuracy by category (pictures mode)

| Model | Clash identification | Relationship understanding | Element selection | Spatial reasoning | Opening selection | Movement estimation | Resolution validity | New clash detection |
| --- | --: | --: | --: | --: | --: | --: | --: | --: |
| **gemini-4-argon** | 100.0% (56) | 66.7% (72) | 100.0% (14) | 61.5% (65) | 42.9% (7) | 64.3% (14) | 57.1% (42) | 71.4% (28) |
| **gemini-3.8-flash** | 76.8% (56) | 55.6% (72) | 100.0% (14) | 58.5% (65) | 28.6% (7) | 71.4% (14) | 38.1% (42) | 71.4% (28) |
| **gemini-3.5-flash-lite** | 58.9% (56) | 37.5% (72) | 64.3% (14) | 53.8% (65) | 42.9% (7) | 7.1% (14) | 35.7% (42) | 53.6% (28) |
| *Mean of models* | 78.6% | 53.2% | 88.1% | 57.9% | 38.1% | 47.6% | 43.7% | 65.5% |

Cells: accuracy (n questions). An item scored under two categories counts in both.

## Pairwise significance vs the top model (pictures, paired items)

| Model | Paired n | Only gemini-4-argon right | Only model right | Δ (gemini-4-argon − model) [95% CI] | McNemar p (exact) | Holm-adjusted p |
| --- | --: | --: | --: | --: | --: | --: |
| gemini-3.8-flash | 298 | 53 | 22 | +10.4 pts [+4.7, +16.1] | <0.001 | <0.001 * |
| gemini-3.5-flash-lite | 298 | 105 | 29 | +25.5 pts [+18.5, +32.6] | <0.001 | <0.001 * |

Exact two-sided McNemar test on discordant pairs of the same picture items; * = significant at α=0.05 after Holm correction across the 2 comparisons.

## Cost and calibration detail

| Model | Mean confidence | Accuracy | Overconfidence [95% CI] | Confidently wrong | Calls (all modes) | Total $ (all modes) |
| --- | --: | --: | --: | --: | --: | --: |
| gemini-4-argon | 95.3% | 71.8% | +23.5 pts [+18.4, +28.4] | 82 / 298 | 686 | $5.16 |
| gemini-3.8-flash | 96.2% | 61.4% | +34.8 pts [+29.2, +40.1] | 114 / 298 | 686 | $7.98 |
| gemini-3.5-flash-lite | 98.4% | 46.3% | +52.0 pts [+46.6, +57.6] | 160 / 298 | 686 | $0.62 |

Charts: `accuracy_by_model.png`, `category_heatmap.png`, `calibration.png` (SVG alongside).
