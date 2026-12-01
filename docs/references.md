# References

## Differencing and greedy assignment

Karmarkar, N. and Karp, R. M., *The Differencing Method of Set Partitioning*, Berkeley technical report. This is the original source for the differencing heuristic. [Berkeley report PDF](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1983/Archive/CSD-83-113.pdf)

Fischetti, M. and Martello, S. (1987), *Worst-case analysis of the differencing method for the partition problem*, Mathematical Programming 37, 117–120. The report cites this for the two-way differencing makespan ratio `7/6`. [Publication](https://doi.org/10.1007/BF02591687)

Michiels, W., Korst, J., Aarts, E. and van Leeuwen, J. (2007), *Performance ratios of the Karmarkar–Karp differencing method*, Journal of Combinatorial Optimization 13, 19–32. The report cites this for multiway makespan analysis, including the upper bound `4/3-1/(3k)`. [Publication](https://doi.org/10.1007/s10878-006-9010-z)

Graham, R. L. (1966), *Bounds for Certain Multiprocessing Anomalies*, Bell System Technical Journal 45(9), 1563–1581. This provides the list-scheduling context for maximum-load analysis. [Author-archive PDF](https://mathweb.ucsd.edu/~ronspubs/66_04_multiprocessing.pdf)

Graham, R. L. (1969), *Bounds on Multiprocessing Timing Anomalies*, SIAM Journal on Applied Mathematics 17(2), 416–429. The report uses the descending-order LPT makespan guarantee `4/3-1/(3k)` for initially empty groups. [Author-archive PDF](https://fanchung.ucsd.edu/ron/papers/69_02_multiprocessing.pdf)

## Optimization objectives and pruning

Land, A. H. and Doig, A. G. (1960), *An Automatic Method of Solving Discrete Programming Problems*, Econometrica 28(3), 497–520. This supplies the classical branch-and-bound framework used to explain the solver's search conceptually. HiGHS contains a modern mixed-integer solver with additional techniques. [Publication](https://doi.org/10.2307/1910129)

Korf, R. E. (2010), *Objective Functions for Multi-Way Number Partitioning*, Proceedings of the Symposium on Combinatorial Search 1(1), 71–72. This supports distinguishing minimum range, minimum maximum sum and maximum minimum sum for three or more groups. [Publication](https://doi.org/10.1609/socs.v1i1.18172)

Moffitt, M. D. (2013), *Search Strategies for Optimal Multi-Way Number Partitioning*, IJCAI 2013, 623–629. Section 4.4, page 627, discusses ordering subset sums to reduce symmetric solutions. It also explains disadvantages of that ordering in the author's recursive algorithm and adopts a different rule there. Our load-order constraints are justified separately by interchangeable group labels. [PDF, section 4.4](https://www.ijcai.org/Proceedings/13/Papers/099.pdf#page=5)

Dr Rafał Górak, personal consultation on introducing an initial solution for the LP model and adding pruning.

Korf, R. E. (1998), *A Complete Anytime Algorithm for Number Partitioning*, Artificial Intelligence 106(2), 181–203. The report cites complete Karmarkar–Karp search as a possible exact baseline for future work. [Publication](https://doi.org/10.1016/S0004-3702(98)00086-1)

## Coefficient of variation

Reed, G. F., Lynn, F. and Meade, B. D. (2002), *Use of Coefficient of Variation in Assessing Variability of Quantitative Assays*, Clinical and Diagnostic Laboratory Immunology 9(6), 1235–1239. Page 1235 defines CV as standard deviation divided by the mean. [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC130103/)

## Project report

Majewski, M., Napieralski, M., Przybylski, Ł. and Sewastianowicz, F. (22 November 2026), *Multiway Number Partitioning*, Theory of Algorithms and Computation project report, version 2. Chapters 4 and 8–10 contain the original charts, settings and measurements summarized in the English edition. [English project report](report.md)
