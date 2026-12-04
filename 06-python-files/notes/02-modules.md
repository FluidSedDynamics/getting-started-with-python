---
title: "Modules: storing functions and importing them"
---

Any `.py` file is a **module**: other Python code can import it, the same way you import NumPy. Storing your functions in a module means you:

- write each function **once**, and fix bugs in one place,
- keep notebooks short and focused on the analysis,
- can test and track your functions properly in Git.

## A module of hydraulics functions

[`example-project/hydraulics.py`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/06-python-files/example-project/hydraulics.py) holds the functions from [module 03](../../03-python-basics/python-basics.md), cleaned up:

```{literalinclude} ../example-project/hydraulics.py
:language: python
```

Things to notice:

- **A docstring at the top** says what the module is for and what units it uses.
- **Every function has a docstring.** That is what shows up when you hover over the function in VS Code or type `help(hy.manning_velocity)`.
- **Constants** (`G`, `RHO`) are defined once, in capitals, and used as defaults.
- **Only definitions run when the file is imported.** The quick check at the bottom is under `if __name__ == "__main__":`, so it runs only when you run `hydraulics.py` itself.

## Import it

Any script or notebook **in the same folder** can import the module by its file name, without the `.py`:

```python
import hydraulics as hy               # use as hy.manning_velocity(...)
from hydraulics import froude, G      # or import just a few names
```

The example script `manning_table.py` does exactly this. So does the notebook [Using your own module in a notebook](../example-project/using_hydraulics.ipynb).

```{important}
**Edited your module but the notebook still uses the old version?** Python imports each module only once per session. Either restart the kernel, or put these two lines at the top of the notebook and run them first:

    %load_ext autoreload
    %autoreload 2

After that, the notebook picks up your changes every time you run a cell.
```

## What if the module is in a different folder?

Python looks for modules in the folder of the script you are running (or the notebook's folder), and in the packages installed in your environment. It does **not** look in other folders of your project.

For a single project, the simplest arrangement is to keep the notebooks and modules side by side:

```text
my-project/
├── pyproject.toml
├── data/
├── hydraulics.py
├── sediment.py
├── 01_explore_data.ipynb
└── 02_flood_frequency.ipynb
```

If you want your functions in their own folder, or want to use them from **several projects**, make them into a small package. That is the [next lesson](03-reuse-across-projects.md).

```{warning}
You will find advice online to add folders to `sys.path` inside your code, for example `sys.path.append('../my_functions')`. It works, but it breaks as soon as someone runs the code from a different folder or on a different computer. Use a package instead.
```

## Practice

1. Open `using_hydraulics.ipynb` in VS Code and run it.
2. Add a function `shields_number(tau_b, D, rho_s=2650)` to `hydraulics.py` that returns $\tau_* = \tau_b / [(\rho_s - \rho) g D]$, with a docstring. Without restarting the kernel, call it from the notebook.
3. Move your `discharge` and `manning_velocity` functions from the [module 03 notebooks](../../03-python-basics/python-basics.md) into a new file `my_hydraulics.py`, and import them from a new notebook in the same folder.
