# Mixed-integer linear partitioning model

The function `algorithm_lp(A, k, *, time_limit=1.0, metadata=None, pruning=False)` builds the assignment model with PuLP 4 and solves it with HiGHS through highspy. Binary assignments make the model a mixed-integer linear program (MILP), named LP in the code and CLI.

## Variables and constraints

Let `a_i` be the `i`th input occurrence. Define `x_ij=1` when it belongs to group `j`, and zero otherwise. Continuous non-negative variables `H` and `L` bound all group sums. The basic model is

$$\begin{aligned}
\min\quad & H-L\\
\sum_{j=1}^{k}x_{ij}&=1 && i=1,\ldots,n,\\
H&\geq\sum_i a_i x_{ij} && j=1,\ldots,k,\\
L&\leq\sum_i a_i x_{ij} && j=1,\ldots,k,\\
x_{ij}&\in\{0,1\},\quad H,L\geq0.
\end{aligned}$$

For a fixed assignment, lowering `H` to the largest group sum and raising `L` to the smallest minimizes the objective. The basic model has `nk` binary variables, two continuous variables and `n+2k` constraints, excluding variable domains. Empty groups are allowed.

## Procedure

1. Validate `k`, non-negative input and a positive finite solver time limit. Empty input returns `k` empty groups.
2. With pruning enabled, build an initial partition and return it immediately if it has range zero.
3. Create assignments and group-sum expressions, enforce membership and load bounds, and set the objective. Apply the warm start and additional constraints when pruning is enabled. [Pruning constraints](pruning.md)
4. Call HiGHS with one thread, random seed zero and the configured time limit.
5. Require a feasible solution. Check each assignment is within `10^-5` of zero or one and each occurrence has exactly one selected destination.
6. Reconstruct the groups and verify that the input multiset is preserved.

HiGHS uses LP relaxations to bound the integer objective, then refines the search with branching, cutting planes and heuristics. The basic model has a weak relaxation. Assigning every variable the value `1/k` gives all groups the same sum and a relaxed objective of zero.

## Why the mathematical model is correct

The membership equations and binary domains assign each indexed occurrence to exactly one labeled group. Conversely, every labeled partition gives such an assignment and feasible load bounds, for example `H=T` and `L=0`. Repeated values remain separate through their indices.

For any feasible assignment, `H-L` is at least its actual range. Equality is feasible by choosing the actual largest and smallest group sums. Minimizing over all assignments therefore gives the smallest possible range. For `[8,7,6,5,4]` and `k=2`, groups `[8,7]` and `[6,5,4]` attain range zero and prove optimality.

These statements concern the mathematical model. Numerical solver execution uses [floating-point coefficients](problem.md#integer-size-and-numerical-precision).

## Status and scope

| Result | Application behavior |
| --- | --- |
| `Optimal` with a validated feasible solution | Return groups and set `lp_optimal=True` |
| `TimeLimit` with a validated feasible solution | Return groups and keep `lp_optimal=False` |
| No feasible solution | Raise an error containing the solver status |
| Non-integral, incomplete or invalid assignment | Raise an error |
| `HeuristicOptimal` in the pruned path | Return a zero-range initial solution without constructing or solving the MILP |
| `NotRun` | No solver status has been obtained, including empty input |

PuLP 4 returns solve statistics accessed through `result.status` and `result.has_solution`. The implementation checks both feasibility and assignments. A fallback in the orchestrator records the reason and clears any optimality flag. The standalone function raises an error instead.

Optimality covers the supplied array. In the orchestrator this is only the extracted large-value subset. A perfect subset partition can still lead to an imperfect completed partition.

## Computational cost

The basic model, assignment readout and final sort-based membership check cost `O(nk+n log(n+1))`, assuming constant-cost integer operations and model insertion. The solver searches a combinatorial space with `k^n` possible assignments and has exponential worst-case behavior. Its memory includes the `O(nk)` model and search data.

The solver time limit applies to the search. Model construction, interface work and readout add overhead to the total call. If the limit is reached, a feasible incumbent can be returned with optimality still unproved. Pruning adds heuristic preparation and preserves an upper range bound for the modeled subset.

## Quality and illustrative measurements

The minimum range is at most the largest item $a_{\max}$, since KK supplies a feasible partition with that bound. For an optimal-range partition, every group sum is at least $M-a_{\max}$. Summing these bounds gives $M\leq T/k+(k-1)a_{\max}/k$, and therefore $M\leq(2-1/k)\mathrm{OPT}_M$. A feasible time-limited incumbent has the measured range of its returned groups, with any quality claim depending on what the solver established. [Problem and quality metrics](problem.md#quality-metrics)

Chapter 4 of the report includes these single runs on uniform integers from 1 to 1,000. The table gives no seed or raw results and is illustrative.

| Values | Groups | LP elapsed time | LP optimality proved | LP range | KK range |
| ---: | ---: | ---: | --- | ---: | ---: |
| 30 | 3 | 0.44 s | Yes | 0 | 2 |
| 100 | 5 | 1.05 s | No | 2 | 1 |
| 300 | 10 | 1.32 s | No | 503 | 1 |
| 1,000 | 20 | 2.76 s | No | 1,438 | 1 |

These are elapsed times for individual method calls. The current CLI applies its 100-value cutoff to standalone LP file benchmarks. [Command-line reference](cli.md#benchmark)
