# Selecting the CV threshold

Chapter 8 of the TAiO report studies a fixed CV threshold. [Run the study](experiments.md#cv-threshold-selection)

## Decision rule

The orchestrator selects KK for `CV <= tau` and the hybrid branch otherwise. Once both branch outcomes have been recorded for an input, their costs can be reused for any threshold. Threshold zero is a hybrid-forcing setting for positive CV inputs, while constant inputs still take KK. The public orchestrator rejects infinite thresholds. The analysis utilities use infinity only as a boundary when evaluating stored records.

## Cost and regret

The default per-input cost is normalized range, with optional time weight `lambda` in seconds-based units,

$$c(x)=D(x)/T(x)+\lambda t(x).$$

The configurable metric can also be raw `D`. An oracle selecting the cheaper measured branch has cost `min(c_KK,c_H)`. For `N` inputs, mean regret is

$$R(\tau)=\frac1N\sum_x\left[c_\tau(x)-\min(c_{KK}(x),c_H(x))\right].$$

The oracle is the cheaper of the two measured routes for each input. Its cost is constant across thresholds, so minimizing regret also minimizes mean measured cost on the same records. The time weight specifies the tradeoff between balance and elapsed time.

## Study procedure

1. Generate paired branch records with target and measured CV, raw/normalized range and elapsed time.
2. Form candidate thresholds from zero, midpoints between consecutive distinct measured CVs and the maximum observed CV.
3. Sort records by measured CV and build prefix sums. Each threshold divides records into a KK prefix and hybrid suffix. Sorting costs `O(N log N)` and `Q` threshold lookups add `O(Q log N)`.
4. Choose the middle candidate among those attaining the minimum within the implemented relative tolerance. This is a deterministic tie rule. Generalization must be assessed separately.
5. Shuffle record indices with the configured seed and use five folds by default. Fit on training folds and evaluate regret on the held-out fold. Compare against threshold 0.6, always-KK and always-hybrid policies. Here fold count is separate from partition group count `k`.
6. Resample records with replacement and evaluate the original candidate grid on each resample. Empirical quantiles give a nominal 95% interval for the threshold and pointwise bands for the regret curve.
7. For multiple scenarios, evaluate the same candidate grid and choose the threshold minimizing the largest scenario mean regret. The pooled mean-cost threshold and this minimax threshold are distinct analyses.

## Reported results

The report dated 22 November 2026 records the following results for `n=100`, mean 10,000, ten datasets per requested CV, three distribution families and a one-second solver limit.

| Scenario | Selected threshold | 95% bootstrap interval | Test regret | Regret at 0.6 | Always KK | Always hybrid |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| Lognormal, k=3 | 4.50 | [3.93, 4.59] | 3.3e-6 | 2.8e-4 | 3.3e-6 | 7.3e-4 |
| Gamma, k=3 | 2.73 | [2.30, 3.86] | 5.0e-7 | 7.5e-5 | 4.8e-7 | 4.7e-4 |
| Uniform, k=3 | 0.60 | [0.56, 0.60] | 3.5e-5 | ≈0 | ≈0 | 2.4e-3 |
| Lognormal, k=5 | 4.50 | [3.39, 4.59] | 0 | 4.5e-4 | ≈0 | 8.5e-4 |
| Gamma, k=5 | 2.67 | [2.41, 2.87] | 2.9e-7 | 9.7e-5 | 2.9e-7 | 3.6e-4 |
| Uniform, k=5 | 0.60 | [0.56, 0.60] | 1.2e-5 | ≈0 | ≈0 | 2.7e-4 |
| Pooled | 4.26 | [3.86, 4.26] | 9.4e-7 | 2.1e-4 | 9.4e-7 | 6.6e-4 |

The minimax threshold was also `4.26`, with a worst-scenario mean regret of `3.3e-6`. The lognormal and gamma thresholds lie near the top of their observed CV ranges, routing most sampled inputs through KK. Uniform CVs span a narrow range, and always-KK regret is near zero. The overlapping intervals across group counts provide little evidence that the preferred threshold differs between `k=3` and `k=5`.

The CLI default is `0.6`. Use `--cv-threshold 4.26` to evaluate the reported alternative. The lab example uses `0.55` to demonstrate the hybrid route. [Command-line reference](cli.md#benchmark) · [Paired comparison](kk_vs_orchestrator.md)
