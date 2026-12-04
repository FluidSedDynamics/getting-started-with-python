---
title: "Alternative: Miniforge (conda)"
---

[Miniforge](https://conda-forge.org/download/) is a minimal installer for **conda** that uses only the free, community-run **conda-forge** channel. Choose it instead of uv if:

- you already know conda and prefer it, or
- you need packages with complicated non-Python parts (GDAL, cartopy, rasterio, some mesh or CFD tools) that are easier to install with conda.

You still use VS Code for editing, as in the [uv instructions](01-uv-and-vscode.md). Do Steps 2 and 3 there (install Git and VS Code), then come back here.

## Install Miniforge

::::{tab-set}
:::{tab-item} macOS
```bash
curl -L -O "https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-$(uname)-$(uname -m).sh"
bash Miniforge3-$(uname)-$(uname -m).sh
```
Accept the defaults and answer **yes** when asked to initialize conda. Close and reopen the terminal.

With Homebrew you can instead run `brew install miniforge`, then `conda init zsh`.
:::
:::{tab-item} Windows
Download the Windows installer from [conda-forge.org/download](https://conda-forge.org/download/) and run it with the default options. Then use **Miniforge Prompt** from the Start menu as your terminal for conda commands.
:::
::::

## Create the lesson environment

From inside the unzipped `getting-started-with-python` folder:

```bash
conda env create -f environment.yml
conda activate pyscience
```

In VS Code, open a notebook, click **Select Kernel → Python Environments...**, and choose **pyscience**.

## Day-to-day conda commands

| Command | What it does |
|---|---|
| `conda create -n myproj python=3.13 numpy scipy pandas matplotlib ipykernel` | make a new environment |
| `conda activate myproj` | switch to it |
| `conda install <package>` | add a package to the active environment |
| `conda env list` | list your environments |
| `conda env export --from-history > environment.yml` | save what you installed so others can recreate it |

```{warning}
Do not run `pip install` and `conda install` in the same environment unless you need to. Use conda first, and use pip only for packages conda does not have.
```
