---
title: Reusing your code across projects
---

Sooner or later you will want the same functions, such as your hydraulics module, a sediment transport formula, or the group's figure style, in your thesis project, a class project, and a paper. There are three ways to do that, from simplest to most robust.

## Option 1: copy the file

Copy `hydraulics.py` into the new project's folder and import it as usual.

- **Good:** nothing to learn, and it always works.
- **Bad:** when you fix a bug in one copy, the others keep the bug. Fine for a one-off. Painful after the third copy.

## Option 2: make it a package and install it (recommended)

A **package** is a folder of modules plus a `pyproject.toml` file that tells Python its name and what it needs. Once you **install** the package into a project's environment, you can `import` it from any notebook or script in that project, no matter which folder they are in.

### What a package looks like

The example package [`rivertools`](https://github.com/FluidSedDynamics/getting-started-with-python/tree/main/06-python-files/rivertools) holds the same hydraulics functions plus unit conversions:

```text
rivertools/
├── pyproject.toml          # name, version, and dependencies
├── README.md
└── src/
    └── rivertools/         # the package: this is the name you import
        ├── __init__.py     # makes the folder a package
        ├── hydraulics.py
        └── units.py
```

```{literalinclude} ../rivertools/pyproject.toml
:language: toml
:caption: rivertools/pyproject.toml
```

```{literalinclude} ../rivertools/src/rivertools/__init__.py
:language: python
:caption: rivertools/src/rivertools/__init__.py
```

The `__init__.py` file decides what `import rivertools` gives you. Here, the hydraulics functions are available directly (`rivertools.manning_velocity`), and the conversions are in a submodule (`rivertools.units.cfs_to_cms`).

### Create your own package

uv can set up the folders and `pyproject.toml` for you. From the folder where you keep your projects:

```bash
uv init --lib mytools
```

This makes `mytools/pyproject.toml` and `mytools/src/mytools/__init__.py`, and also starts a Git repository in the folder, ready for [module 12](../../12-git-github/git-github.md). Put your modules (`.py` files) in `mytools/src/mytools/`. If your functions need other packages, add them from inside the `mytools` folder, for example `uv add numpy scipy`.

### Install it into another project

From **inside the project that will use it** (for example your thesis folder), add the package by its path:

```bash
uv add --editable ../mytools
```

`--editable` means the project uses your package's source files directly, so **changes you make to `mytools` show up right away** in every project that installed it. (In a notebook, use `%autoreload 2` or restart the kernel.)

Now, from any notebook or script in that project:

```python
import mytools
```

For example, to try the `rivertools` package from this site in a new project:

```bash
uv init my-thesis
cd my-thesis
uv add --editable ../getting-started-with-python/06-python-files/rivertools
uv run python -c "import rivertools as rt; print(rt.manning_velocity(2.0, 0.0005))"
```

````{admonition} Using Miniforge (conda) instead of uv?
:class: note
Activate the environment for the project that will use the package, then install it with pip:

```bash
conda activate pyscience
pip install -e ../mytools
```
````

## Option 3: put the package on GitHub

When you want labmates, or a reviewer, to use your functions, put the package folder in its own GitHub repository ([module 12](../../12-git-github/git-github.md)). Anyone can then install it directly:

```bash
uv add git+https://github.com/YOUR-USERNAME/mytools
```

They get the version on GitHub, and running `uv sync --upgrade-package mytools` later picks up any updates you have pushed.

## Practice

1. Create a package with `uv init --lib mytools` next to this repository's folder.
2. Move the `shields_number` function you wrote in the [last lesson](02-modules.md) into `mytools/src/mytools/sediment.py`.
3. In a new project (`uv init try-mytools`), install it with `uv add --editable ../mytools`, and call `mytools.sediment.shields_number(...)` from a notebook.
4. Change the docstring in `sediment.py`, and check that the notebook sees the change after a kernel restart.
