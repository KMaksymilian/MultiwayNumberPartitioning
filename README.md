# Multiway Number Partitioning

**An experimental comparison of greedy scheduling, differencing and mixed-integer optimization.** Given a list of non-negative integers, partition it into `k` groups with the smallest possible gap between the largest and smallest group sums. Applications include balancing task loads and distributing resources across interchangeable groups.

The project implements Karmarkar–Karp (KK), Greedy Number Partitioning (GNP), a PuLP/HiGHS mixed-integer model and a hybrid that routes by input variability. The benchmark can export per-run results with input hashes and solver status. A Windows executable exports the actual partition.

## What we found

On 1,420 seeded synthetic inputs, the hybrid improved the range over KK in 19 cases when both methods were run on every input. The default CV threshold selected the hybrid often enough to increase the range in 601 cases. A fitted threshold of `4.26` reduced that count to 28, chiefly by selecting KK more often. For 1,000-value inputs, KK ran in a few milliseconds while the median hybrid run took about one second.

These are measurements from the original TAiO study. The report documents the test protocol, tradeoffs and numerical limits. [Read the report](docs/report.md) · [Download the PDF](docs/report.pdf) · [Reproduce the experiments](docs/experiments.md)

## Run from source

Install Python 3.13 or newer and uv. Run these commands from the repository root.

```sh
uv sync --locked
uv run --frozen python src/main.py --algorithm all --dataset examples/unit_tests_dataset -k 4
```

By default, the benchmark runs each algorithm three times per dataset. Add `--csv results/benchmark.csv` to save per-run timings, quality metrics and solver status. See the [command-line guide](docs/cli.md) and [input file format](examples/format_guide.md).

## Run the Windows lab executable

From the repository root in PowerShell, run the bundled executable with the sample input.

```powershell
.\lab\MultiwayNumberPartitioning.exe --lab --algorithm orchestrator --dataset .\lab\TAiOlab.txt -k 5 --cv-threshold 0.55
```

The executable bundles Python and writes `lab/TAiOlab_output.txt` alongside the input. A successful rerun replaces the output file. The [Windows lab guide](lab/README.md) explains the output format and links to the build instructions.

## Algorithms

| Method | Implementation |
| --- | --- |
| [Karmarkar–Karp](docs/kk.md) | Merge the two partial partitions with the largest ranges, pairing their groups in opposite sum order. |
| [Greedy Number Partitioning](docs/gnp.md) | Assign values in descending order to the least-loaded group. |
| [Mixed-integer linear programming](docs/lp.md) | Minimize the range using binary assignments and a configurable HiGHS time limit. |
| [Orchestrator](docs/orchestrator.md) | Use KK when the measured coefficient of variation is at most `0.6` by default. Otherwise, partition large values with pruned LP, fall back to KK for that subset if needed, and place the remainder with GNP. |

## Documentation

Start with the [documentation index](docs/README.md) for proof sketches, implementation details and lab output. The original course project was authored by Maksymilian Majewski, Michał Napieralski, Łukasz Przybylski and Filip Sewastianowicz.
