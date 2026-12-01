# Orchestrator

## Routing and scope

`orchestrator_partitioning(dataset, k, cv_threshold=0.6, *, time_limit=1.0, metadata=None)` combines KK, pruned MILP and greedy completion. Inputs are non-negative integers, `k>=1`, a finite non-negative CV threshold and a finite positive solver limit. Empty and single-value inputs are handled directly.

For at least two values, the input CV is sample standard deviation divided by the mean. All-zero input uses CV zero. [References](references.md#coefficient-of-variation)

## Steps

1. Calculate the mean, sample standard deviation and CV of the complete input.
2. If `CV <= cv_threshold`, return KK on the complete input.
3. Otherwise split occurrences into `B`, with values at least `mean+stdev`, and the remainder `R`.
4. Call pruned MILP on `B`. This includes the KK/GNP initial candidate and may return immediately if its range is zero. Empty `B` returns empty groups without a solve.
5. Validate the returned groups for `B`. On a solver or validation error, record the reason, clear the optimality flag and use KK on `B`.
6. Run GNP on `R` starting from the existing group sums. Append its returned values to the groups.
7. Validate that the final `k` groups preserve every input occurrence.

## Metadata

| Strategy | Meaning |
| --- | --- |
| `trivial` | Empty or single-value input |
| `kk` | Complete-input KK |
| `lp+gnp` | Reduced MILP path and greedy completion |
| `heuristic+gnp` | Initial zero-range candidate solved the reduced instance without invoking HiGHS |
| `kk+gnp_fallback` | Reduced MILP failed and KK supplied the partial groups |

`lp_scope=large_numbers` identifies the subproblem. `lp_status`, `lp_attempted`, `lp_optimal` and `fallback_reason` explain solver activity. Initial range and load bounds are recorded when pruning prepares a nonempty subproblem. Optimality applies only to `B`. After a successful fallback, the error status still describes the original solver attempt.

## Validity and complexity

`B` and `R` partition the indexed input occurrences. The MILP or fallback produces valid groups for `B`. GNP places each occurrence of `R` once, and its groups are appended to the corresponding partial groups. Thus the composition preserves the input and group count whenever the component calls return and the final check passes. This establishes validity, while optimality of the composition remains unproved.

Let `m=|B|`, and write

- `G(r,k) = O(k+r log(r+1)+r log(k+1))` for GNP.
- `K(r,k) = O(r²+rk log(k+1)+r log(r+1)+k)` for the conservative KK bound.
- `T_solve` for solver work, with exponential worst-case search.

The KK route costs `O(n)+K(n,k)`. A conservative hybrid bound is

$$O(n\log(n+1)+mk+k)+K(m,k)+G(m,k)+G(n-m,k)+T_{solve}.$$

It includes initial heuristics, model construction, greedy completion and validation. An extra fallback KK call is absorbed by the same asymptotic term. Arithmetic costs depend on integer bit length. The extracted subset can still be large, so neither CV routing nor pruning guarantees a polynomial exact search time. Very large values can fail in statistics before the solver's fallback handler is reached.

## Threshold configuration

The application defaults to `0.6`. The comparison runner evaluates `0.6` and `4.26`. Both CLI modes and the Python API accept any finite non-negative threshold. Threshold zero selects the hybrid branch for positive measured CV. [Threshold study](cv_threshold.md)
