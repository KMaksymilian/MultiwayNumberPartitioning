# Greedy Number Partitioning

`algorithm_gnp(to_insert, sums)` processes values in descending order and assigns each one to the currently least-loaded group. A min-heap of `(load, index)` pairs resolves equal loads by the smaller group index.

1. Create an empty result list for each supplied initial load.
2. Heapify the initial load/index pairs.
3. Sort values descending.
4. Pop the least-loaded group, append the next value, update the load and push it back.
5. Return the lists of newly assigned values.

The function reads `sums` to initialize the heap and returns only the newly assigned values. This lets the orchestrator fill groups that already contain large numbers. A nonempty input with no groups raises an error. The analysis below assumes non-negative values.

## Correctness

Each iteration removes one unprocessed occurrence and appends it to exactly one list. The heap always has one pair per group, with that group's current load. Therefore all occurrences are preserved and each selection uses a least-loaded group. After `n` iterations the function terminates.

For `[8,7,6,5,4]`, two initially empty groups receive `[8,5,4]` and `[7,6]`, with sums 17 and 13.

## Quality and cost

For zero initial loads, adding a value `x` to a least-loaded group can increase the current range to at most `max(previous_range, x)`. Induction gives `D <= a_max`. The same load argument used for [KK](kk.md) yields `M <= (2-1/k) OPT_M` for makespan. Descending order is the standard LPT rule, for which Graham's stronger makespan upper bound is `4/3-1/(3k)`.

The makespan guarantee assumes zero initial loads. For the orchestrator's completion step, the insertion argument bounds the final range by the larger of the initial range and the largest inserted value.

For `n` inserted values and `k` groups, time is `O(k+n log(n+1)+n log(k+1))`, including heap construction and sorting. Space is `O(n+k)`, excluding storage for the input integer objects. See [references](references.md) for Graham's work and the scope of its guarantee.
