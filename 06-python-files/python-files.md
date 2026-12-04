---
title: "06 Working with .py files"
---

# Working with .py files

Notebooks are great for exploring data and explaining your work. But the functions you write once and use everywhere, such as a Manning solver, a unit converter, or a figure style, belong in plain Python files (`.py`). From there, any notebook, script, or project can **import** them.

## Learning goals

- Know when to use a notebook and when to use a `.py` file
- Write and run a Python **script**, from VS Code and from the terminal
- Use `# %%` cells to explore inside a `.py` file
- Put your functions in a **module** and import them into notebooks and scripts
- Reuse your functions across **many projects** by turning them into a small package

## Lessons

1. [Scripts: writing and running .py files](notes/01-scripts.md)
2. [Modules: storing functions and importing them](notes/02-modules.md)
3. [Reusing your code across projects](notes/03-reuse-across-projects.md)

## Example files

Everything in this module is in two folders you can open and run in VS Code:

| Folder | What is in it |
|---|---|
| [`example-project/`](https://github.com/FluidSedDynamics/getting-started-with-python/tree/main/06-python-files/example-project) | `hydraulics.py` (a module of functions), `manning_table.py` (a script that uses it), `explore_cells.py` (a `.py` file with cells), and `using_hydraulics.ipynb` (a notebook that imports it) |
| [`rivertools/`](https://github.com/FluidSedDynamics/getting-started-with-python/tree/main/06-python-files/rivertools) | the same functions packaged so they can be installed into any project |

## Notebook or .py file?

| Use a **notebook** for... | Use a **.py file** for... |
|---|---|
| exploring a new data set | functions you will reuse |
| a worked analysis with equations, figures, and explanation | processing that runs the same way every time (for example, all files from an experiment) |
| homework and reports | long-running jobs, or anything run on a cluster |
| teaching and sharing results | code you want to track cleanly in Git |

Most projects use both: **functions live in `.py` files, and notebooks import them** to do the analysis.
