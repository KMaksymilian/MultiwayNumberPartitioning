# Multiway Karmarkar–Karp differencing

## Representation and procedure

`algorithm_kk(numbers, k)` stores a partial partition as `k` groups with cached sums. Initially one group contains a single input value and the other groups are empty. A max-priority heap, implemented by reversing Python's comparison, orders partial partitions by their load range.

1. Remove the two partial partitions with the largest ranges.
2. Reverse one partition's sorted group order.
3. Merge corresponding groups, pairing large loads with small loads.
4. Sort the merged groups by sum, update the cached range and reinsert the partial partition.
5. Repeat until one partition remains, then return its `k` lists.

The function rejects negative values and `k<1`. Empty input produces `k` empty groups. For `[8,7,6,5,4]` and `k=2`, KK produces loads 14 and 16, while loads 15 and 15 are feasible.

## Validity and termination

Each merge reduces the number of partial partitions by one, so a nonempty instance performs exactly `n-1` merges. Initially each input occurrence belongs to one group. Merging copies its membership into the surviving structure and removes the consumed structure from the active heap. Thus the active partitions preserve exactly the input occurrences, and the final structure is a valid partition.

## Quality bound

For sorted load vectors `x_1 <= ... <= x_k` and `y_1 <= ... <= y_k`, merged loads are `z_i = x_i + y_(k+1-i)`. For `i<j`, the difference is `p-q` where `p=x_j-x_i` and `q=y_(k+1-i)-y_(k+1-j)` are non-negative. Consequently,

$$|z_j-z_i| \leq \max(p,q) \leq \max(D_x,D_y).$$

The merged range is at most the larger parent range. Initial ranges are bounded by the largest item `a_max`, so the final range satisfies `D <= a_max`.

Let `M` be the final maximum load and `OPT_M` the minimum achievable maximum load. Every other group has load at least `M-a_max`, hence

$$M \leq T/k + (k-1)a_{max}/k.$$

Using `OPT_M >= T/k` and `OPT_M >= a_max` yields the makespan bound `M <= (2-1/k) OPT_M`. The worst-case guarantee for range here is the additive bound `D <= a_max`.

The report cites tighter upper bounds for the makespan of largest differencing, including `7/6` for two groups and `4/3-1/(3k)` for the multiway method. [References](references.md#differencing-and-greedy-assignment)

## Implementation cost

Creating the `n` structures costs `O(nk)`. Heap operations cost `O(n log(n+1))` in total, and sorting `k` groups at each merge costs `O(nk log(k+1))`. If `L` is the number of references copied by `list.extend` across all merges, total cost is

$$O(nk + n\log(n+1) + nk\log(k+1) + L).$$

The conservative bound `L=O(n²)` gives a quadratic worst-case upper bound for fixed `k`. Storage is `O(nk+n)` references and group objects, with integer storage additionally depending on bit length.
