# Pruning in the MILP subproblem

The orchestrator calls `algorithm_lp(B, k, pruning=True)` for the extracted large-value array `B`. All preparation and bounds in this note are calculated only for `B`. A standalone call defaults to `pruning=False`.

## Initial feasible range

Run KK on `B`. If its range is positive, also run GNP from zero loads and retain the candidate with smaller range `U`. Sort its groups by descending load so the initial assignment matches the model's label convention. Occurrence queues map repeated values to separate assignment variables.

If `U=0`, return this partition immediately with `HeuristicOptimal`, `lp_optimal=True` and `lp_attempted=False`. A non-negative range cannot improve on zero. Otherwise pass the candidate as a warm start and add

$$H-L\leq U.$$

At least one known feasible candidate satisfies this bound, so it preserves an optimum of the exact mathematical subproblem. The report credits a consultation with Dr Rafał Górak for the design of the initial solution and pruning. [References](references.md#optimization-objectives-and-pruning)

## Group-load bounds

Let `T=sum(B)`. If a partition has range at most `U`, its smallest load `s` satisfies `T <= ks+(k-1)U`, and its largest load `M` satisfies `T >= kM-(k-1)U`. Therefore every integer group load obeys

$$\max\left(0,\left\lceil\frac{T-(k-1)U}{k}\right\rceil\right)
\leq S_j \leq
\left\lfloor\frac{T+(k-1)U}{k}\right\rfloor.$$

The implementation calculates the rounded bounds with integer arithmetic. These inequalities follow from the range cutoff and remove no partition that could improve the initial candidate under exact arithmetic.

## Symmetry reduction

All groups have the same role. Relabel any feasible partition so that

$$S_0\geq S_1\geq\cdots\geq S_{k-1}.$$

Adding `k-1` inequalities retains at least one labeling of each partition and its objective value. Equal loads may still have interchangeable labels, so this reduces symmetry without removing every equivalent assignment.

Moffitt's 2013 paper describes ordering subset sums in section 4.4, page 627. He also discusses drawbacks of increasing-sum order in his recursive makespan algorithm and uses another symmetry rule there. His discussion documents the technique's use in multiway partitioning. The relabeling argument above justifies our constraints, while their performance in this MILP must be measured empirically. [Moffitt, section 4.4](https://www.ijcai.org/Proceedings/13/Papers/099.pdf#page=5)

## Guarantees and limits

The range cutoff, load bounds and load order retain an optimum of the modeled subset. The completed partition also depends on the greedy placement of the remaining values. Solver tolerances and floating-point coefficient conversion apply. The model remains combinatorial and keeps its configured time limit. Warm-start preparation costs KK and, when needed, GNP time.

See the [MILP model](lp.md) and [orchestrator](orchestrator.md) for feasibility checks and fallback behavior.
