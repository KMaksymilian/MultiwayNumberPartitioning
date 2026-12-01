# KK versus the orchestrator

## Paired study

The dedicated runner compares whole-input KK with the hybrid branch on identical generated datasets. It reconstructs the orchestrator outcome at thresholds 0.6 and 4.26 from measured input CV and the corresponding recorded branch result. This avoids solving each input again for every threshold.

The full study uses input sizes 100 and 1,000, group counts 3 and 5, mean 10,000, a one-second MILP solver limit and seed zero. It generates five inputs per target CV. The targets are 0.1–0.5 in steps of 0.1 and 0.6–6.0 in steps of 0.2. Lognormal and gamma use all 33 targets, and uniform uses the five reachable targets. This yields 165 inputs per lognormal or gamma scenario and 25 per uniform scenario, for a total of 1,420.

Each scenario derives its own generator seed from the base seed, distribution, input size and group count. Lognormal samples can have much lower measured CV than their target, while gamma samples at high target CV often contain many values clipped to one. The uniform samples in the paired comparison all had measured CV below `0.6`. [Runner and outputs](experiments.md#paired-kk-versus-orchestrator-comparison)

## Historical report results

These counts come from the supplied report dated 22 November 2026. They refer to that experiment, without rerunning it for this update.

| Policy | Hybrid selected | Better than KK, all inputs | Equal to KK, all inputs | Worse than KK, all inputs |
| --- | ---: | ---: | ---: | ---: |
| Orchestrator, tau=0.6 | 1,094 | 14 | 805 | 601 |
| Orchestrator, tau=4.26 | 167 | 0 | 1,392 | 28 |
| Hybrid on all inputs | 1,420 | 19 | 479 | 922 |

For tau=0.6, 479 of the hybrid-selected cases tie. The other 326 inputs take KK directly, producing the all-input tie total 805. For tau=4.26, 139 hybrid-selected inputs tie and 1,253 take KK directly. This separates selected-branch counts from all-input counts.

The median smoothed ratio $(D_{\mathrm{hybrid}}+1)/(D_{\mathrm{KK}}+1)$ over all inputs was 6.0. The offset includes zero-range results in the comparison. Ratios above one indicate a larger range for the hybrid. The report records 14 zero-range initial candidates that bypassed MILP and zero error-driven KK fallbacks in this study.

| Input setting | KK median | KK p95 | Hybrid median | Hybrid p95 | LP reached its limit |
| --- | ---: | ---: | ---: | ---: | ---: |
| n=100, k=3 | 0.30 ms | 0.44 ms | 60.69 ms | 1,005.83 ms | 46 of 355 |
| n=100, k=5 | 0.39 ms | 0.62 ms | 192.43 ms | 1,010.92 ms | 107 of 355 |
| n=1,000, k=3 | 3.53 ms | 5.76 ms | 1,016.64 ms | 1,043.17 ms | 339 of 355 |
| n=1,000, k=5 | 4.64 ms | 14.21 ms | 1,026.94 ms | 1,075.69 ms | 350 of 355 |

The full comparison took about 16 minutes on the reported Windows 11 system with an AMD processor, Python 3.13, PuLP 4.0.0 and highspy 1.15.1.

The gap generally narrowed at high measured CV. For gamma at `n=1,000`, both methods typically reached range one. In some high-CV instances at `n=100`, a few dominant values left both methods with similarly large ranges. On two gamma inputs at `n=100`, the hybrid achieved range one in cases where KK yielded 479 and 457.

## Mean and standard deviation grid

Chapter 9 also varied the target mean from 1,000 to 10,000 in steps of 1,000, and the target standard deviation from 1,000 to 14,500 in steps of 1,500. It generated five inputs per reachable cell and distribution, with `n=100`, `k=3`, one second per LP solve and seed zero. Each cell reports the median of $(D_{\mathrm{orchestrator}}+1)/(D_{\mathrm{KK}}+1)$. The dashed line in the original figures marks where target standard deviation equals the threshold multiplied by target mean. Routing uses measured CV, so the line need not coincide with a change in measured results.

| Distribution | Inputs | Hybrid selected at 0.6 | Better | Equal | Worse |
| --- | ---: | ---: | ---: | ---: | ---: |
| Lognormal | 500 | 398 | 1 | 44 | 353 |
| Gamma | 500 | 398 | 0 | 211 | 187 |
| Uniform | 100 | 3 | 0 | 0 | 3 |

The outcome columns count only hybrid-selected cases. At threshold `4.26`, the hybrid was selected for 11 lognormal and 51 gamma inputs and matched KK each time. Whole-input KK handled the other inputs, so all 1,100 ranges matched the baseline.

The dedicated runner reproduces the median-ratio workflow. The general plotting utilities use the default threshold and geometric means. [Heatmap commands](experiments.md#mean-and-standard-deviation-heatmaps) · [General plotting workflow](experiments.md#distribution-sweeps-and-plots)

## Interpretation

Most ties at threshold `4.26` came from choosing KK directly. At the default threshold, the hybrid approach increased the range on about 42.3% of all paired inputs. Even when the large-value subproblem was solved optimally, the final range depended on the split and how the remaining values were placed.

The synthetic distributions, two group counts and two input sizes limit generalization. The smoothed ratio is scale-dependent and a median of one can hide individual differences. The per-input comparisons and LP statuses give the context behind each aggregate.
