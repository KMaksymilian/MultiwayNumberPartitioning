# Build the Windows executable

Use 64-bit Windows, 64-bit Python 3.13 with the Windows Python launcher, and an internet connection to install dependencies. Open PowerShell in the repository root.

## Prepare the environment

```powershell
py -3.13 --version
py -3.13 -m pip install uv
py -3.13 -m uv sync --locked --python 3.13
py -3.13 -m uv pip install --python .\.venv\Scripts\python.exe pyinstaller==6.22.0
```

## Package and verify

```powershell
& .\.venv\Scripts\python.exe -m PyInstaller --noconfirm --onefile --name MultiwayNumberPartitioning --collect-all pulp --collect-all highspy --copy-metadata pulp --copy-metadata highspy src/main.py
.\dist\MultiwayNumberPartitioning.exe --help
.\dist\MultiwayNumberPartitioning.exe --lab --algorithm orchestrator --dataset .\lab\TAiOlab.txt -k 5 --cv-threshold 0.55
.\dist\MultiwayNumberPartitioning.exe --lab --algorithm lp --dataset .\lab\TAiOlab.txt -k 5 --time-limit 1
```

PyInstaller writes `dist\MultiwayNumberPartitioning.exe`. The executable bundles Python, the application and the PuLP and HiGHS dependencies. The explicit LP command exercises the bundled solver. Both lab commands above write `lab\TAiOlab_output.txt`, so the last successful run determines the file contents.

Copy the executable and the desired dataset to a writable folder to run them on another 64-bit Windows computer. Research scripts and plotting tools run separately from Python source. [Lab usage](README.md) · [Experiment commands](../docs/experiments.md)
