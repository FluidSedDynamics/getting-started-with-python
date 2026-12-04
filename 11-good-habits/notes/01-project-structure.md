---
title: Organizing a project
---

A research project collects data, code, figures, and writing for months or years. A clear layout means you can find things, someone else can run your analysis, and you can redo every figure when a reviewer asks for one change.

## A layout that works

Start every new project, for example a thesis chapter or a set of experiments, in its own folder:

```text
my-thesis/
├── README.md             what this project is, and how to run it
├── pyproject.toml        the packages this project needs (made by uv)
├── uv.lock               their exact versions (made by uv)
├── data/
│   ├── raw/              data as you received or measured it: never edit these
│   └── processed/        files your code makes from the raw data
├── notebooks/
│   ├── 01_explore_flume_runs.ipynb
│   └── 02_fit_rating_curve.ipynb
├── src/
│   └── my_thesis/        your functions: import my_thesis.hydraulics
│       ├── __init__.py
│       └── hydraulics.py
├── scripts/
│   └── process_all_runs.py
├── figures/              figures your code makes
└── paper/                the LaTeX for the paper
```

The ideas behind it:

- **Raw data is read-only.** Never edit a raw file by hand, not even to fix one bad value. Fix it in code, so the fix is written down and can be undone.
- **Everything else can be remade by code.** `data/processed/` and `figures/` contain only files that your code writes. If you deleted them, rerunning the code would bring them back.
- **Functions live in `src/`; notebooks use them.** As in [module 06](../../06-python-files/python-files.md), code you use in more than one notebook goes in a `.py` file.
- **Number notebooks in the order they run.** `01_`, `02_`, ... tells the next reader where to start.

## Make it with uv

```bash
uv init --package my-thesis
cd my-thesis
uv add numpy scipy pandas matplotlib ipykernel
mkdir -p data/raw data/processed notebooks scripts figures
```

`uv init --package` makes `pyproject.toml`, a `README.md`, a `.gitignore`, the `src/my_thesis/` folder, and a Git repository ([module 12](../../12-git-github/git-github.md)). Because the project is a **package**, uv installs `src/my_thesis` into the project's environment. So any notebook or script in the project can run

```python
from my_thesis.hydraulics import manning_Q
```

no matter which folder it is in, with no `sys.path` tricks.

(On Windows PowerShell, make the folders with `mkdir data/raw, data/processed, notebooks, scripts, figures`.)

## Name files so they sort and never break

- **No spaces or special characters.** Use lowercase letters, numbers, `_` and `-`: `flume_run_03.csv`, not `Flume run #3 (final).csv`.
- **Dates as YYYY-MM-DD**, so they sort in time order: `2025-06-14_cross_section.csv`.
- **Pad numbers with zeros**, so `run_10` comes after `run_09`, not after `run_1`.
- **Never `final`, `final2`, `final_really`.** Version control ([module 12](../../12-git-github/git-github.md)) keeps the history for you.

## Write a README

A `README.md` at the top of the project answers the questions someone new (including you, in a year) will ask:

```markdown
# Bed load in the 1.2 m flume

Experiments on gravel transport, summer 2025.

## Data
- data/raw/flume_runs.csv: one row per run (slope, discharge, depth). Measured by ...
- data/raw/photos/: bed photos, one folder per run.

## How to run
1. `uv sync`
2. Run the notebooks in order: 01_ ... 03_.
3. `uv run python scripts/make_figures.py` writes all paper figures to figures/.
```

Write down the **units of every column** and **where the data came from**. Those are the two things nobody can recover later.

## Before you share a notebook

1. **Restart and run all** (in VS Code, **Restart** then **Run All** at the top of the notebook). A notebook that only works when cells are run in a particular order, or that depends on a variable you deleted, will fail for everyone else.
2. Check that every path is **relative**, not a path on your computer like `C:\Users\you\Desktop\...`. See the [paths notebook](../completed/01_files_and_paths.ipynb).
3. Check that the packages it needs are in `pyproject.toml` (`uv add` them if not).
4. If someone else will run it, try it from a fresh copy: clone or download the project into a new folder, `uv sync`, and run it there.
