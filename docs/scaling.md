# Scaling with input size and digit count

The results below come from chapter 10 of the TAiO report dated 22 November 2026. [Run the scaling experiments](experiments.md#scaling-with-input-count-and-digit-length)

## Protocol

The study compared KK, GNP, basic LP, pruned LP, the hybrid route with threshold zero, and the orchestrator with threshold `4.26`. It generated uniform values with exactly $c$ digits and lognormal values with target CV 5 and target mean $5\times10^{c-1}$.

| Sweep | Fixed setting | Range |
| --- | --- | --- |
| Input length $n$ | Six-digit values or six-digit target mean | 10 to 100,000 values. Basic and pruned LP stopped at 2,000 values, and the forced hybrid stopped at 10,000. |
| Digit count $c$ | 1,000 values | 3 to 16,384 digits. |

The study used $k\in\{3,5\}$, five inputs per point, seed zero, a one-second HiGHS limit and a 60-second external timeout per run. It plotted medians and interquartile ranges for points with at least three successful runs. Failed runs and error-driven LP fallbacks were excluded from the plotted series. The reported charts show $k=3$.

Quality was measured as $\log_{10}((D+1)/T)$ for total $T$. Lower values indicate closer group sums relative to the input total. For a perfect partition, the value is $-\log_{10}T$.

## Findings

- At 100,000 values, KK took about 1 s and GNP about 30 ms. Log–log fits for $n\geq1{,}000$ gave runtime exponents of 1.23–1.29 for KK and 0.96–1.06 for GNP. These describe the reported measurements.
- For uniform data, KK reached range at most 1 around $n=500$. GNP's relative ranges were four to five orders of magnitude larger in that sweep. As input size increased, time-limited pruned LP often returned the quality of its KK starting point.
- At 16,384 digits and $n=1{,}000$, KK took about 9–12 ms and GNP about 1.4–1.6 ms. From roughly nine digits onward, the plots reported nearly flat relative ranges for KK and GNP as the digit count increased.
- LP time limits were common from roughly $n=20$–50 for whole-input models and $n=100$–500 for the hybrid. At high digit counts, the MILP encountered coefficient and solver limitations. The orchestrator also failed when its floating-point CV calculation overflowed.

| Method | Observed limit on uniform data | Observed limit on lognormal data |
| --- | --- | --- |
| Basic LP | First errors at 9 digits. All runs failed from 18. | First errors at 12 digits. All runs failed from 15. |
| Pruned LP | Six of ten runs failed at 15 digits. All failed from 18. | All runs failed from 15 digits. |
| Forced hybrid | Five of ten runs fell back to KK at 15 digits. All fell back from 18. | All runs fell back from 15 digits. |
| Orchestrator at `4.26` | CV calculation failed from 512 digits. | Fallbacks occurred from 15 digits when the hybrid route ran. CV calculation failed from 512. |
| KK and GNP | Completed through 16,384 digits. | Completed through 16,384 digits. |

These are observed limits from the research harness. The reported digit counts describe the generated values or the target mean, depending on the distribution. Python's decimal string conversion limit and the CLI's benchmark metrics add separate constraints for text-file runs. [Numerical assumptions](problem.md#integer-size-and-numerical-precision)
