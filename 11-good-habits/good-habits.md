---
title: "11 Good habits"
---

# Good habits

The habits on this page will save you more time than any single function: organizing a project so it still makes sense in a year, writing paths that work on any computer, reading error messages, and writing code other people can follow. There is also a quick reference for switching from MATLAB.

For scripts, modules, and packages, see [06 Working with .py files](../06-python-files/python-files.md).

## Learning goals

- Organize a project folder (raw data, processed data, notebooks, functions, figures) and start one with uv
- Use relative paths and `pathlib` so code runs on anyone's computer, and process a folder of data files in a loop
- Read tracebacks, recognize the most common errors, and find bugs that raise no error at all
- Ask for help in a way that gets you an answer
- Write code with clear names, no magic numbers, and comments that explain why
- Translate MATLAB code to Python

## Lessons

1. [Organizing a project](notes/01-project-structure.md)
2. Notebook: [Files and paths](completed/01_files_and_paths.ipynb)
3. Notebook: [Errors and debugging](completed/02_errors_and_debugging.ipynb)
4. [Writing code others can read](notes/03-readable-code.md)
5. [Coming from MATLAB](notes/02-matlab-to-python.md): a quick reference

| Notebook (worked version) | Student version (with blanks) |
|---|---|
| [Files and paths](completed/01_files_and_paths.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/11-good-habits/notebooks/01_files_and_paths.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/11-good-habits/notebooks/01_files_and_paths.ipynb) |
| [Errors and debugging](completed/02_errors_and_debugging.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/11-good-habits/notebooks/02_errors_and_debugging.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/11-good-habits/notebooks/02_errors_and_debugging.ipynb) |

If you downloaded the whole repository, the student versions are in this module's `notebooks/` folder.

## A checklist for every project

- [ ] Its own folder, made with `uv init --package`, with a README
- [ ] Raw data in `data/raw/`, never edited by hand
- [ ] Every processed file and figure made by code
- [ ] Relative paths only
- [ ] Functions used in more than one place live in `src/`
- [ ] Notebooks numbered in the order they run, and each one runs with **Restart and Run All**
- [ ] Units written down for every variable and data column
- [ ] Tracked with Git ([module 12](../12-git-github/git-github.md))

## Further reading

- Wilson, G., et al. (2017). [Good enough practices in scientific computing](https://doi.org/10.1371/journal.pcbi.1005510). *PLOS Computational Biology* 13(6): e1005510.
- [NumPy for MATLAB users](https://numpy.org/doc/stable/user/numpy-for-matlab-users.html)
- [The Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
