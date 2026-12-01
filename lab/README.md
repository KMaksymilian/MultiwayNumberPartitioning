# Windows lab guide

The bundled `MultiwayNumberPartitioning.exe` runs on 64-bit Windows with no separate Python installation. Open PowerShell in the repository root.

```powershell
.\lab\MultiwayNumberPartitioning.exe --lab --algorithm orchestrator --dataset .\lab\TAiOlab.txt -k 5 --cv-threshold 0.55
```

The command solves both instances in `TAiOlab.txt` and creates `TAiOlab_output.txt` in the same folder. A successful rerun replaces the output. To write elsewhere, copy the input to a writable folder and pass its path to `--dataset`.

Choose one algorithm with `--algorithm` (`kk`, `gnp`, `lp` or `orchestrator`) and use `-k` for the group count. CV thresholds are finite and non-negative, so the report's `4.26` is accepted. The default is `0.6`. The sample command uses `0.55` to demonstrate the hybrid path. `--time-limit` controls the HiGHS solver budget in seconds, with a default of one second.

## Input and output

The [input format](../examples/format_guide.md) uses one dataset per line after the instance count.

The output header contains the instance count and the number of groups. For the sample command, the header is `2 5`. A blank line separates the header and each instance block. Each block contains the following lines.

1. The input total followed by the original values in their input order.
2. Exactly `k` lines, each with a group sum followed by the group's values in descending order. The group lines are ordered lexicographically by their value lists, largest first. An empty group is written as `0`.
3. The range, which is the largest group sum minus the smallest.

The file is replaced after every partition passes validation. A failed run preserves a previous output file.

To package the executable from source, see [Windows build instructions](BUILD.md).
