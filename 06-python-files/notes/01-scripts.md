---
title: "Scripts: writing and running .py files"
---

A **script** is a plain text file ending in `.py` that Python runs from top to bottom. There are no cells and no outputs saved in the file. Whatever the script prints shows up in the terminal, and figures are saved to files.

## Make a script

In VS Code, choose **File → New File...**, pick **Python File**, and save it with a name ending in `.py`. Use lowercase letters and underscores, with no spaces: `manning_table.py`, not `Manning Table.py`.

Here is the example script from this module, [`example-project/manning_table.py`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/06-python-files/example-project/manning_table.py):

```{literalinclude} ../example-project/manning_table.py
:language: python
```

## Run a script

**From VS Code:** open the file and click the **Run** button (▷) at the top right of the editor. VS Code runs it with the interpreter shown in the bottom-right corner of the window, so make sure that says `.venv` (click it to change).

**From the terminal:** with uv, this always uses the project's environment, so you do not have to activate anything:

```bash
uv run python 06-python-files/example-project/manning_table.py
```

You can also first activate the environment and then use plain `python`:

::::{tab-set}
:::{tab-item} macOS / Linux
```bash
source .venv/bin/activate
python 06-python-files/example-project/manning_table.py
```
:::
:::{tab-item} Windows
```powershell
.venv\Scripts\activate
python 06-python-files\example-project\manning_table.py
```
:::
:::{tab-item} Miniforge
```bash
conda activate pyscience
python 06-python-files/example-project/manning_table.py
```
:::
::::

The output looks like this:

```text
   H [m]  U [m/s]  Q [m^3/s]     Fr
    0.50     0.40         44   0.18
    1.00     0.64        141   0.20
    ...
Saved .../example-project/output/manning_depth_discharge.pdf
```

## Three habits for scripts

**1. Put inputs at the top.** Anyone, including you in six months, should be able to open the file and see right away what can be changed.

**2. Build file paths from the script's own location.** A script runs in the folder you start it from, not the folder it lives in. So a plain `'data/file.csv'` breaks if you run the script from somewhere else. Instead:

```python
from pathlib import Path
HERE = Path(__file__).parent          # the folder this script is in
data = HERE / 'data' / 'file.csv'
```

**3. Put the work in a `main()` function, and call it under `if __name__ == "__main__":`.**

```python
def main():
    ...

if __name__ == "__main__":
    main()
```

The code under that `if` runs when you run the file, but **not** when another file imports it. This lets one file be both a script and a module. You will see why that matters in the [next lesson](02-modules.md).

## Explore with cells in a .py file

VS Code treats any line starting with `# %%` as the start of a cell. A **Run Cell** link appears above each cell, and running it sends the code to an **Interactive Window** that works like a notebook, with plots and all. You get notebook-style exploration in a file that is plain Python, which also makes for clean diffs in Git.

```{literalinclude} ../example-project/explore_cells.py
:language: python
```

```{tip}
**Shift + Enter** runs the current cell in a `.py` file, just as in a notebook. You can also select a few lines and press **Shift + Enter** to run only those.
```

## Practice

1. In the `example-project` folder, change `n` in `manning_table.py` to `0.05`. Run the script again from the terminal and compare the table.
2. Write a script `froude_check.py` that loops over a few depths and velocities and prints whether each flow is subcritical or supercritical. Run it with `uv run python`.
3. Run `explore_cells.py` one cell at a time in the Interactive Window.
