# The partitioning problem

Given a sequence of non-negative integers $A=(a_1,\ldots,a_n)$ and an integer $k\geq1$, assign every occurrence to one of $k$ groups $P_1,\ldots,P_k$. Occurrences of the same value are separate items. A group can be empty, with sum zero.

Let $S_j$ be the sum of group $j$ and let $T=\sum_i a_i$. The objective is to minimize the **range** $D=\max_j S_j-\min_j S_j$. For example, `[10, 20, 30, 40, 50, 60]` can be split into `[10, 60]`, `[20, 50]` and `[30, 40]`, giving sums of 70 and range zero. Multiway number partitioning is NP-hard.

## Quality metrics

The primary quality metric is $D$. Experiments also report relative range $D/T$, taken as zero when $T=0$. Some comparisons use a smoothed ratio of ranges so they can include perfect partitions.

For theoretical guarantees, the report also considers the **makespan** $M=\max_j S_j$ and its smallest achievable value $\mathrm{OPT}_M$. For three or more groups, minimizing makespan and minimizing range can yield different solutions. For `[8, 8, 8, 11, 13, 17]`, sums `[19, 21, 25]` give range 6 and makespan 25, while `[17, 24, 24]` give range 7 and makespan 24. [References](references.md#optimization-objectives-and-pruning)

The orchestrator uses the coefficient of variation of **input values** for routing. The file benchmark also reports the coefficient of variation of **output group sums** as a quality metric. Both use the sample standard deviation.

## Integer size and numerical precision

KK and GNP use Python integers for sums and comparisons. Those operations get more expensive as the integers grow. List operations copy references, with a cost that depends on the number of items copied. Complexity bounds in the algorithm notes count arithmetic and comparisons as constant-cost operations unless stated otherwise.

HiGHS uses double-precision floating-point coefficients. Above $2^{53}$, some integers cannot be represented exactly, and numerical tolerances can matter at smaller magnitudes. The application reconstructs assignments using the original integers. The orchestrator's statistics also use floating-point values and can overflow before routing on very large inputs. Python's decimal string conversion limit can independently affect reading and writing very long integers through the CLI. [Reported scaling results](scaling.md)
