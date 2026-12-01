# Experiments and reproduction

## Questions and shared conventions

The experiments ask whether input variability predicts when the hybrid branch improves on KK, whether a threshold can be selected empirically, and how runtime and quality change with input count and integer length. All results concern non-negative integer inputs and the range objective.

For group loads `S_j`, total `T`, and `k` groups, the raw quality measure is `D = max(S_j) - min(S_j)`. The CLI also reports `D/T`, mean pairwise absolute load difference divided by `T`, and the sample CV of the group loads. These three normalized metrics are zero for an all-zero dataset. The group-load CV is different from the input CV used by the orchestrator.

In per-dataset console output, `Max Diff` means raw `D`. In the final CLI comparison table, the same label means the mean normalized `D/T`. CSV uses explicit `standardized_max_difference` and `standardized_avg_difference` fields. `experiments.run_algorithm` also returns raw `max_diff` and normalized `std_max`.

Paired comparison uses `q = (D_candidate + 1)/(D_KK + 1)`. Values below 1 favor the candidate. Adding 1 makes zero ranges comparable, but makes this ratio depend on the scale of the integers. It is not an approximation factor relative to the true optimum. `experiments.py` averages log ratios and reports their geometric mean. The dedicated `heatmaps.py` uses median ratios per cell. These aggregations answer different questions.

Times use `time.perf_counter`. CLI measurements include algorithm execution and its internal validation, while the benchmark's final validation and metric calculation follow the timer. The general experiment wrapper and scaling worker also stop their timers before their external validation and metric calculation. The orchestrator's own final validation remains inside its algorithm call. Interpret small timing differences with these boundaries in mind. The solver's time limit excludes Python model construction and result processing. It is not a hard wall-clock limit for the application.

## File benchmarks

```powershell
uv run --frozen python src/main.py --algorithm all --dataset examples/unit_tests_dataset -k 4 --repeats 3 --time-limit 1 --cv-threshold 0.6 --csv results/comparison.csv
```

Every algorithm receives copies of the same input datasets. The CSV contains a row per dataset, algorithm and repetition, with size, `k`, elapsed time, normalized quality, strategy, LP scope and status, optimality and fallback reason. It also records the input SHA-256, versions and configuration. Benchmark errors abort the run, and the CSV is written after successful completion. The seed option does not regenerate an existing input file during benchmarking.

## Distribution sweeps and plots

`dataset_generator.py` chooses continuous distribution parameters for a requested mean `mu` and target CV `v`, then maps samples to integers using `max(1, round(value))`.

| Distribution | Parameters |
| --- | --- |
| Lognormal | `sigma² = log(1 + v²)`, normal-location parameter `log(mu) - sigma²/2` |
| Gamma | shape `1/v²`, scale `mu*v²` |
| Uniform | endpoints `mu ± sqrt(3)*v*mu`, with target `v <= 1/sqrt(3)` |

The uniform restriction is on the population distribution. A finite sample's CV can exceed that value. CV itself is unbounded by 1. Sampling, rounding and clipping change measured CV. Gamma distributions at high target CV generate many samples clipped to 1, and finite lognormal samples may underrepresent the tail. Report measured mean and CV alongside targets.

The reusable API has no standalone experiment CLI. Start an interactive Python session from the repository root and use its functions.

```powershell
uv run --frozen --extra plots python
```

```python
import sys
sys.path.insert(0, "src")
from experiments import run_cv_sweep, run_mu_sigma_grid
from plots import plot_quality_vs_cv, plot_mu_sigma_heatmap
sweep = run_cv_sweep(cvs=[0.3, 0.6, 1.0, 2.0], n=100, k=4,
                     num_datasets=5, distribution="lognormal", seed=0)
plot_quality_vs_cv(sweep, show=False, save_path="quality_vs_cv.png")
grid = run_mu_sigma_grid(means=[1000, 5000], stds=[1000, 2500],
                        n=100, k=4, num_datasets=3,
                        distribution="lognormal", seed=0)
plot_mu_sigma_heatmap(grid, show=False, save_path="quality_grid.png")
```

This API uses the default orchestrator threshold 0.6. `run_cv_sweeps` and `run_mu_sigma_grids` repeat the experiment across distributions. Generator diagnostics in `testing.py` compare target and measured CV. API results stay in memory unless explicitly saved.

## CV threshold selection

The study runs KK and a threshold-zero orchestrator once per input, then evaluates thresholds from the saved branch costs. Threshold zero selects the hybrid branch for positive measured CV. A constant dataset has CV zero and still selects KK.

The script's default study uses `k=4`, mean 10,000, `n=100`, targets 0.1–3.0 by 0.1 and ten datasets per target. Uniform targets above its population limit are skipped. It uses five folds and 200 bootstrap samples, and prints its results.

```powershell
uv run --frozen python src/experiments_cv.py
```

To reproduce the configuration described in report chapter 8, run the following in the same interactive Python setup used above.

```python
import json
from pathlib import Path
from experiments_cv import run_threshold_study, print_threshold_study
study = run_threshold_study(ks=(3, 5), n=100, num_datasets=10,
                            time_limit=1, seed=0)
print_threshold_study(study)
Path("results").mkdir(exist_ok=True)
Path("results/threshold-study.json").write_text(json.dumps(study, indent=2), encoding="utf-8")
```

This command preserves raw branch records and analyses. The simple script entry point does not automatically write JSON. See [threshold selection](cv_threshold.md) for formulas and interpretation.

## Paired KK versus orchestrator comparison

```powershell
uv run --frozen python src/kk_vs_orchestrator.py --quick --seed 0
uv run --frozen python src/kk_vs_orchestrator.py --seed 0
uv run --frozen python src/kk_vs_orchestrator.py --report-only
```

These are separate runs. Use `--quick --report-only` to rebuild the quick report. Results are saved under `src/results/kk_vs_orchestrator/`, with quick results in its `quick` subdirectory. Files are `results.json` and `report.md`. A repeated run replaces these files.

Full settings are lognormal, gamma and uniform, `n` in {100, 1000}, `k` in {3, 5}, mean 10,000, five datasets per target, and one-second solver limits. Targets are 0.1–0.5 by 0.1 and 0.6–6.0 by 0.2. There are 33 targets for each unbounded-CV family and five uniform targets, producing 1,420 datasets. Thresholds 0.6 and 4.26 are evaluated on the same recorded branch outcomes.

Seeds depend on the experiment seed, distribution, `n` and `k`. Each scenario advances its generator over target CVs and repetitions. Changing one scenario does not change others, but inserting targets within a scenario changes its later draws. The records include measured CV, extracted count, count of ones, branch ranges, relative ranges, times, solver status, strategy and fallback reason.

## Mean and standard deviation heatmaps

```powershell
uv run --frozen --extra plots python src/heatmaps.py --quick --n 100 --k 3 --plots
uv run --frozen --extra plots python src/heatmaps.py --seed 0 --n 100 --k 3 --plots
uv run --frozen --extra plots python src/heatmaps.py --report-only --n 100 --k 3 --plots
```

Full settings use means 1,000–10,000 by 1,000, standard deviations 1,000–14,500 by 1,500, the three distribution families and five repetitions. Unreachable uniform cells are skipped. The target CV is `std/mean`, but branch selection uses measured CV. Thresholds are 0, 0.6 and 4.26. At least three usable paired records are required for a median cell. Here usable means both branches returned successfully, so a successful hybrid fallback can remain in the cell.

Each dataset has a seed incorporating its distribution, `n`, `k`, mean, standard deviation and repetition. Worker processes enforce the 60-second external timeout imported from `scaling.py`. Results are saved in `src/results/heatmaps/n100_k3/`, with a `quick` subdirectory when requested. Each directory contains JSON, Markdown and optional `heatmap_<distribution>_tau<threshold>.png` figures. The heatmap color is based on the logarithm of median `q` with a common color scale.

## Scaling with input count and digit length

```powershell
uv run --frozen --extra plots python src/scaling.py --quick --plots
uv run --frozen --extra plots python src/scaling.py --seed 0 --plots
uv run --frozen --extra plots python src/scaling.py --report-only --plots
```

Full size settings use `n` in {10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000}, six-digit scale, `k` in {3, 5} and five repetitions. Standalone LP variants stop at `n=2000`, and forced LP+GNP stops at `n=10000` in this size study.

The digit-length study uses `n=1000`, the same group counts and repetitions, and digit parameters {3, 6, 9, 12, 15, 18, 24, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384}. It applies all algorithms at each digit setting.

Uniform datasets are sampled as exact integers of the specified digit length. The lognormal scenario has target CV 5 and mean scale `5*10^(digits-1)`. It samples a mean-one floating-point lognormal, converts it to a rational, scales by an integer, and adds low-order integer randomness. Its outputs are exact integers, while the high-order distribution is based on floating-point sampling. The digit parameter describes the mean scale in this scenario, not the exact length of every value.

The methods are KK, GNP, basic LP, pruned LP, threshold-zero LP+GNP and an orchestrator with threshold 4.26. The JSON preserves legacy algorithm identifiers so existing results can be regenerated. The CLI default remains 0.6. One worker process executes runs and is terminated and recreated after a 60-second timeout.

The output is `src/results/scaling/results.json`, `report.md` and optional time/quality PNGs. Quick results use `quick/`. Records include run status, time, strategy, LP status and optimality, settings, measured CV, log total and quality. Exact `d` is stored only below `10^18`, otherwise it is `null` and logarithmic fields describe quality.

Quality plots show `log10((D+1)/T)`. The zero-range floor is `-log10(T)`. A one-unit range is approximately 0.301 above this floor. Lines show medians and shaded regions show the 25th–75th percentile. The current summary excludes failed runs and successful `kk+gnp_fallback` runs, and requires at least three remaining runs. Consequently, these curves describe conditional successful execution. Inspect counts and raw statuses to assess the complete deployed orchestrator.

## Reproducibility and interpretation

Retain the commit, lockfile, command or API settings, input files or generation seed, raw JSON/CSV, environment, solver statuses and exclusions. Generated CSV and `results/` directories are ignored by Git. Back up outputs before repeating a run. Record CPU model and operating system in addition to package versions.

Fixed random seeds preserve generated inputs for a fixed procedure. Time-limited MILP outcomes and timings can still change with hardware and system load. Repeated datasets estimate variation across inputs, and do not by themselves measure repeated timing variability of one input. A proxy assembled from stored branch times also omits some routing overhead of a separately executed orchestrator.

The [project report](report.md) attributes its full-run measurements to the original TAiO study. The commands above generate fresh results and preserve their settings and environment.
