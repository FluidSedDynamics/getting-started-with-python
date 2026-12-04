---
title: "01 Set up your computer"
---

# Set up your computer

By the end of this module you will have Python running on your own computer, opened a notebook in VS Code, and checked that everything works.

## Learning goals

- Install **uv** (manages Python and packages) and **VS Code** (where you write and run code)
- Create the lesson environment with one command
- Open a notebook, select the right kernel, and run it

## Which option should I pick?

| Option | Pick it if... | Install size |
|---|---|---|
| **[uv + VS Code](notes/01-uv-and-vscode.md)** (recommended) | You are setting up your own laptop. This is what the group uses. | small (~100 MB plus packages) |
| **[Miniforge + VS Code](notes/02-miniforge.md)** | You already know conda, or you later need geospatial packages (GDAL, cartopy, rasterio) that are easier to install with conda | medium |
| **[Google Colab](notes/03-colab.md)** | You need to start *right now*, or are on a computer where you cannot install software | none |

```{note}
**What about Anaconda?** In the past we used the full Anaconda distribution. You no longer need it. It is several gigabytes, installs hundreds of packages you will not use, and Anaconda's terms of service changed in 2024 in ways that affect many universities. If Anaconda is already installed, you can leave it alone. See [Troubleshooting](notes/04-troubleshooting.md) for how to keep it from getting in the way.
```

## The pieces, in plain language

- **Python** is the language and the program that runs your code.
- **Packages** (NumPy, pandas, ...) add tools to Python. You install them.
- **An environment** is a folder holding one Python plus a set of packages for one project. Keeping a separate environment for each project means that updating packages for one project cannot break another.
- **uv** creates environments and installs packages, quickly.
- **VS Code** is the editor where you open notebooks and `.py` files and run them.
- **A kernel** is the Python that a notebook is connected to. In VS Code you pick it in the top-right corner of a notebook.

## Steps

1. [Install uv and VS Code, and create the lesson environment](notes/01-uv-and-vscode.md)
2. [Run the check-install notebook](completed/check_install.ipynb)
3. If anything goes wrong, see [Troubleshooting](notes/04-troubleshooting.md)
