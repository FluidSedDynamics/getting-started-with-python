---
title: "03 Python basics"
---

# Python basics

Python from zero: a calculator, then variables, functions, and loops. Every example is a calculation you will actually do, such as discharge, shear stress, or the Froude number.

## Learning goals

- Use Python as a calculator, and store values in variables with sensible names
- Print results with units using f-strings
- Write your own functions with default arguments and docstrings, and import functions from NumPy
- Use lists, dictionaries, `for` loops, and `if` statements

## Notebooks

Work through these in order.

| Notebook (worked version) | Student version (with blanks) |
|---|---|
| [Python as a calculator: discharge at Big Falls](completed/01_calculator_and_variables.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/03-python-basics/notebooks/01_calculator_and_variables.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/03-python-basics/notebooks/01_calculator_and_variables.ipynb) |
| [Functions: discharge, shear stress, and Manning velocity](completed/02_functions.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/03-python-basics/notebooks/02_functions.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/03-python-basics/notebooks/02_functions.ipynb) |
| [Lists, dictionaries, loops, and decisions: the Froude number](completed/03_lists_loops_decisions.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/03-python-basics/notebooks/03_lists_loops_decisions.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/03-python-basics/notebooks/03_lists_loops_decisions.ipynb) |

If you downloaded the whole repository, the student versions are in this module's `notebooks/` folder. Work in those, and check your answers against the worked versions linked above.

## Coming from MATLAB?

The biggest differences: indexing starts at **0** not 1, slices `a[1:4]` *exclude* the end, powers are `**` not `^`, blocks are set by **indentation** instead of `end`, and math functions live in NumPy (`np.sin`, not `sin`).
