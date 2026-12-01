# Implementation architecture

The application is a collection of Python scripts. The main entry point is [src/main.py](../src/main.py). Its imports are resolved from `src/`. For interactive use from the repository root, add `src` to `sys.path` before importing the modules.

| Module | Responsibility |
| --- | --- |
| [main.py](../src/main.py) | Parse options, choose a mode, configure algorithms and export benchmark CSV. |
| [dataset_io.py](../src/dataset_io.py) and [partition_validation.py](../src/partition_validation.py) | Stream and validate datasets, then check group counts and occurrence multiplicities. |
| [lab_output.py](../src/lab_output.py) | Read lab input, validate each partition and replace the completed output file. |
| [algorithm_kk.py](../src/algorithm_kk.py) | Merge partial partitions using a heap and retain group memberships. |
| [algorithm_gnp.py](../src/algorithm_gnp.py) | Place values in descending order using a heap of group sums. |
| [algorithm_lp.py](../src/algorithm_lp.py) | Build and optionally prune the MILP, call HiGHS and validate assignments. |
| [orchestrator.py](../src/orchestrator.py) | Calculate input statistics, choose the route and combine the partial results. |
| [testing.py](../src/testing.py) | Load benchmark inputs, validate partitions and calculate timings and quality metrics. |
| [dataset_generator.py](../src/dataset_generator.py) and [distributions.py](../src/distributions.py) | Generate seeded inputs, fit distribution parameters to target CV and measure sample CV. |
| [experiments.py](../src/experiments.py) and [plots.py](../src/plots.py) | Run mean–standard deviation grids and CV sweeps, then plot the results. |
| [kk_vs_orchestrator.py](../src/kk_vs_orchestrator.py) | Run the paired comparison and write its JSON and generated Markdown. |
| [experiments_cv.py](../src/experiments_cv.py) | Reuse paired outcomes to fit and validate a routing threshold. |
| [heatmaps.py](../src/heatmaps.py) and [scaling.py](../src/scaling.py) | Benchmark a parameter grid and measure performance against input count and digit length with a per-run worker timeout. |

## Data flow

Inputs are lists of integers and partitions are lists of groups. KK and LP take an input list and a group count. GNP takes an input list and the existing group sums. It returns only the added values, which the orchestrator appends to the corresponding groups.

Benchmark and lab modes share a streaming input reader. In benchmark mode, the runner times each algorithm on a copy of the input, then validates the group count and all memberships before computing metrics. The mean pairwise difference is calculated from sorted group sums in $O(k\log k)$ time. CSV exports add the input hash, runtime versions and solver metadata. A failed benchmark exits with an error.

In lab mode, the writer validates every result before replacing the output. It preserves the input value order on the dataset line and applies a separate ordering to the groups for display.

## Dependencies and delivery

[pyproject.toml](../pyproject.toml) specifies Python 3.13 or newer, PuLP 4.0.0 or newer, and highspy 1.15.1 or newer. Matplotlib is available through the optional `plots` extra. CI tests the [locked environment](../uv.lock) on Windows and Linux. The Windows executable packages the main CLI. [Build instructions](../lab/BUILD.md)

See the [experimental protocol](experiments.md) for the runners and output formats.
