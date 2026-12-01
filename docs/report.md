# Multiway Number Partitioning

*Algorithm design and experimental evaluation*

Maksymilian Majewski, Michał Napieralski, Łukasz Przybylski and Filip Sewastianowicz

Theory of Algorithms and Computation · English edition

## Abstract

We study how to partition a list of non-negative integers into groups whose sums are as close as possible. We compare Karmarkar–Karp differencing (KK), Greedy Number Partitioning (GNP), a mixed-integer linear program (MILP), and a hybrid that routes inputs according to their coefficient of variation. In the original study of 1,420 synthetic inputs, the hybrid improved on KK 19 times when both routes were evaluated on every input. An empirically fitted routing threshold reduced regressions chiefly by selecting KK more often. A second study found that KK and GNP handled much larger integer magnitudes than the numerical solver. The repository provides reproducible experiment runners, CSV benchmarking and a Windows lab executable.

## 1. Problem and evaluation metrics

The input is a sequence of non-negative integers and a positive group count `k`. Every input occurrence is assigned exactly once, including duplicates. A group may be empty. Let `S_j` be the sum of group `j` and let `T` be the total of the input.

We minimize the range `D = max(S_j) − min(S_j)` and use `D/T` to compare quality across input scales. A zero total gives relative range zero. For literature guarantees, we also report makespan, which is the largest group sum, with optimum denoted by `OPT_M`. With three or more groups, the two objectives can select different partitions. For example, on `[8, 8, 8, 11, 13, 17]`, group sums `[19, 21, 25]` give range 6 and makespan 25, while `[17, 24, 24]` give range 7 and makespan 24. [Problem definition](problem.md) · [Korf, 2010](https://doi.org/10.1609/socs.v1i1.18172)

## 2. Algorithms and implementation

**Karmarkar–Karp.** Each input value initially occupies one group in its own partial partition. The algorithm repeatedly removes the two partial partitions with the largest ranges from a heap. It merges groups in opposite order by sum, then reinserts the merged partition. Pairing opposite ranks bounds the merged range by the larger of the two prior ranges. Thus the final range is at most the largest input value. The worst-case analysis also accounts for copying membership lists during merges. [Algorithm and proof](kk.md)

**Greedy Number Partitioning.** The algorithm processes inputs in descending order and assigns each to a group with the smallest current sum using a min-heap. It can start with preloaded groups. Starting from empty groups, adding a value increases the range to at most the larger of that value and the previous range, giving the same additive bound as KK. For each of these two methods, the range bound implies a makespan of at most `(2 − 1/k) OPT_M`. [Algorithm and proof](gnp.md)

**Mixed-integer programming.** Binary variables assign each indexed occurrence to a single group. Two continuous variables bound the group sums from above and below. Minimizing the difference between the bounds gives the smallest possible range in the exact model. PuLP builds the model and HiGHS searches it under a one-second default solver budget. The application validates assignments and records whether optimality was established. [Model and solver status](lp.md)

**Pruning.** The pruned model initializes from the better available KK or GNP candidate. A zero-range candidate immediately solves the modeled instance. Otherwise, its range bounds the objective and restricts each group sum. Ordering group sums in non-increasing order prunes equivalent label permutations and retains an optimal assignment. [Bounds and symmetry](pruning.md)

**Orchestrator.** The coefficient of variation (CV) is the sample standard deviation divided by the mean. At or below the threshold, the orchestrator runs KK on the whole input. Above the threshold, it partitions values at least as large as the mean plus one sample standard deviation with pruned MILP. If the reduced solve fails, KK partitions that subset. GNP then fills the existing groups with the remaining values. A solver proof applies to the reduced instance, and the final balance depends on the completion step. [Routing and complexity](orchestrator.md)

## 3. Experimental protocol

The studies sampled lognormal, gamma and uniform distributions. Samples were rounded to positive integers, so measured CV could differ from the target. Each study used seed zero and a one-second LP budget. The paired comparison ran on Windows 11 with Python 3.13, PuLP 4.0.0 and HiGHS 1.15.1.

| Study | Sampling plan |
| --- | --- |
| CV threshold selection | 100 values per input, 3 or 5 groups, 10 inputs per reachable target CV, mean 10,000. |
| Paired comparison | 100 or 1,000 values, 3 or 5 groups, 5 inputs per reachable target CV from 0.1 to 6.0, mean 10,000. |
| Parameter grid | 100 values, 3 groups, 5 inputs per reachable cell, mean 1,000–10,000 and standard deviation 1,000–14,500. |

Each dataset was solved with KK and with the hybrid route. The orchestrator outcome at any threshold could then be reconstructed from measured CV. This kept inputs paired across thresholds. We compared ranges directly and used the smoothed ratio `q = (D_candidate + 1)/(D_KK + 1)` to include perfect partitions.

The threshold study chose the value that minimized mean regret, where regret was excess relative range over the better measured route on each input. It assessed the choice with held-out folds and bootstrap resampling. The minimax analysis minimized the worst scenario's mean regret. The heatmap study summarized each grid cell using the median smoothed ratio. [Full experimental protocol](experiments.md)

## 4. Results

**Paired comparison.** Results below are relative to whole-input KK on all 1,420 datasets. The equal column includes inputs that routed directly to KK.

| Policy | Hybrid selected | Smaller range | Equal range | Larger range |
| --- | ---: | ---: | ---: | ---: |
| Hybrid on every input | 1,420 | 19 | 479 | 922 |
| Orchestrator at 0.6 | 1,094 | 14 | 805 | 601 |
| Orchestrator at 4.26 | 167 | 0 | 1,392 | 28 |

At the default threshold of 0.6, the orchestrator increased the range on 42.3% of all inputs. Raising the threshold to 4.26 reduced this to 2.0% and removed the improvements in this sample. The hybrid improved two gamma cases from KK ranges of 479 and 457 to a range of one. Across all paired inputs, the median hybrid-to-KK smoothed range ratio was 6.0. [Paired study details](kk_vs_orchestrator.md)

| Values | Groups | Median KK | Median hybrid |
| ---: | ---: | ---: | ---: |
| 100 | 3 | 0.30 ms | 60.69 ms |
| 100 | 5 | 0.39 ms | 192.43 ms |
| 1,000 | 3 | 3.53 ms | 1,016.64 ms |
| 1,000 | 5 | 4.64 ms | 1,026.94 ms |

**Threshold and heatmaps.** The minimax threshold was 4.26, with worst-scenario mean regret of `3.3e-6` in the threshold study. At 0.6 in the independent 1,100-input parameter grid, the orchestrator gave a worse range on 543 of the 799 inputs that took the hybrid route. At 4.26, it matched KK's range on all 1,100. These results tie the performance gain of the higher threshold to less frequent hybrid routing. [Threshold study](cv_threshold.md) · [Heatmap grid](kk_vs_orchestrator.md#mean-and-standard-deviation-grid)

## 5. Scalability and numerical limits

The scaling study varied input count up to 100,000 at six-digit scale, and digit length up to 16,384 at 1,000 values. It used two distribution families, five inputs per setting and group counts of 3 and 5. It recorded medians only where at least three runs succeeded and excluded failed runs and error-triggered fallbacks from the plotted curves.

| Setting | Observed outcome |
| --- | --- |
| 100,000 values at six-digit scale | KK took about 1 s and GNP about 30 ms. |
| 1,000 values at 16,384-digit scale | KK took about 9–12 ms and GNP about 1.4–1.6 ms. |
| Large MILP coefficients | Errors appeared at 9–12 digits, depending on the input family. Failures dominated by 15–18 digits. |
| Orchestrator at very large magnitudes | Input statistics failed at 512 digits in the tested scenarios. |

KK and GNP retain exact integer sums. HiGHS uses double-precision coefficients, and the orchestrator's statistics can overflow before it selects a route. Those limits depend on input scale, shape and the settings of the experiments. The large-digit results come from the research harness, where integers are generated in memory. [Full scaling study](scaling.md)

## 6. Conclusions and reproducibility

KK offered the best overall balance of speed and range on the tested synthetic datasets. The hybrid can improve individual inputs, but CV alone provided a weak signal for selecting those inputs. The fitted threshold mainly preserved KK's outcomes. Follow-up work could compare alternative completion methods, add features such as the largest item's share of total load, evaluate real workloads, and use exact enumeration for a small-instance reference.

The reported measurements come from the project report dated 22 November 2026. They describe the sampled distributions and solver setup. Fixed seeds reproduce generated inputs, while solver time limits and hardware can change timings and time-limited outcomes. The source supports threshold tuning, paired comparisons, heatmaps and scaling. The CLI default remains 0.6, and the benchmark and Windows lab modes accept the fitted value explicitly.

To reproduce the work, use the locked environment and retain JSON or CSV output alongside the source revision, configuration and observed solver statuses. [Repository and quick start](../README.md) · [Experiment commands](experiments.md) · [Bibliography](references.md)

## Selected references

- Majewski, M., Napieralski, M., Przybylski, Ł. and Sewastianowicz, F. (2026). *Multiway Number Partitioning*, Theory of Algorithms and Computation project report, version 2. Original protocol and measurements, 22 November 2026.
- Karmarkar, N. and Karp, R. M. (1982). *The Differencing Method of Set Partitioning*. University of California, Berkeley. [Technical report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1983/Archive/CSD-83-113.pdf)
- Graham, R. L. (1969). *Bounds on Multiprocessing Timing Anomalies*. SIAM Journal on Applied Mathematics, 17(2), 416–429. [Paper](https://doi.org/10.1137/0117039)
- Korf, R. E. (2010). *Objective Functions for Multi-Way Number Partitioning*. Symposium on Combinatorial Search, 1(1), 71–72. [Paper](https://doi.org/10.1609/socs.v1i1.18172)
- Moffitt, M. D. (2013). *Search Strategies for Optimal Multi-Way Number Partitioning*. IJCAI, 623–629. [Paper](https://www.ijcai.org/Proceedings/13/Papers/099.pdf)
