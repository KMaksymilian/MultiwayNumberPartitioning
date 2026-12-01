# Command-line reference

Run commands from the repository root after setting up the locked Python environment. The input file requirements are in the [format guide](../examples/format_guide.md).

## Benchmark

```sh
uv run --frozen python src/main.py --algorithm all --dataset examples/unit_tests_dataset -k 4 --repeats 2 --csv results/benchmark.csv
uv run --frozen python src/main.py --algorithm orchestrator --dataset examples/unbalanced_dataset -k 8 --cv-threshold 4.26 --time-limit 1
```

In benchmark mode, `all` skips standalone LP when any instance has more than 100 values. Selecting `lp` explicitly for such a file fails. This cutoff applies to file benchmarking of standalone LP. The orchestrator can still call LP on its extracted subset.

| Option | Default | Behavior |
| --- | --- | --- |
| `--algorithm` | `all` | Select `kk`, `gnp`, `lp`, `orchestrator` or `all`. |
| `--dataset` | `examples/unit_tests_dataset` | Read a dataset file. Relative paths start at the working directory. |
| `-k` | `4` | Request a positive number of groups. |
| `--repeats` | `3` | Set the positive number of benchmark runs per instance. |
| `--cv-threshold` | `0.6` | Set the orchestrator's finite, non-negative routing threshold. Values above one are accepted in both modes. |
| `--time-limit` | `1.0` | Set the finite positive HiGHS limit in seconds for standalone LP or the orchestrator's LP call. Total runtime includes model preparation and result validation. |
| `--csv` | | Save per-run rows. A completed benchmark replaces the destination, which must differ from the input path. |
| `--generate` | | Regenerate the standard example datasets and exit. |
| `--seed` | `0` | Seed standard dataset generation. |
| `--lab` | | Export partitions using one explicit algorithm. Incompatible with `--generate` and `--csv`. |
| `--help` | | List the available options. |

## Generate the standard datasets

```sh
uv run --frozen python src/main.py --generate --seed 0
```

This command replaces the following files in `examples/`.

| File | Instances | Values per instance |
| --- | ---: | --- |
| `unit_tests_dataset` | 10 | 10 |
| `stress_tests_dataset` | 12 | 10, 100, 1,000 or 10,000 |
| `unbalanced_dataset` | 10 | 100 |
| `difficult_datasets` | 3 | 1,000,000 |

For the unbalanced and difficult datasets, each value has a 90% chance of coming from the range 1–1,000 and a 10% chance of coming from the range 2,000–20,000. For target-CV generators and the paired studies, see [experiments](experiments.md).

## Export partitions

```sh
uv run --frozen python src/main.py --lab --algorithm orchestrator --dataset lab/TAiOlab.txt -k 5 --cv-threshold 0.55
```

Lab mode solves each instance once and writes `<input-stem>_output.txt` beside the input. See the [lab guide](../lab/README.md) for the output format and the Windows executable.

## Run the regression tests

```sh
uv sync --locked --extra plots
uv run --frozen --extra plots python -m unittest discover -s tests -v
```
