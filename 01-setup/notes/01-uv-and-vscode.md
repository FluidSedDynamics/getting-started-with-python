---
title: Install uv and VS Code
---

This is the recommended setup. It takes about 15 minutes.

You will type a few commands in a **terminal**. On a Mac, open the **Terminal** app. On Windows, open **PowerShell** from the Start menu. Copy each command, paste it, and press Enter.

## Step 1: Install uv

[uv](https://docs.astral.sh/uv/) installs Python and Python packages. You do *not* need to install Python separately, because uv does that for you.

::::{tab-set}
:::{tab-item} macOS
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
If you use [Homebrew](https://brew.sh), `brew install uv` works too.
:::
:::{tab-item} Windows
In PowerShell:
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```
Or, with winget: `winget install --id=astral-sh.uv -e`
:::
:::{tab-item} Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
:::
::::

**Close the terminal and open a new one**, then check that it worked:

```bash
uv --version
```

You should see something like `uv 0.9.x`. If you get `command not found`, see [Troubleshooting](04-troubleshooting.md).

## Step 2: Install Git

VS Code uses Git, and you will learn it in [module 11](../../11-git-github/git-github.md). Install it now so it is ready.

::::{tab-set}
:::{tab-item} macOS
```bash
xcode-select --install
```
Click **Install** in the window that pops up. If it says the tools are already installed, you are done.
:::
:::{tab-item} Windows
Download and run [Git for Windows](https://git-scm.com/downloads/win). The default options are fine.
:::
::::

## Step 3: Install VS Code and two extensions

1. Download and install [VS Code](https://code.visualstudio.com/).
2. Open VS Code, click the **Extensions** icon in the left sidebar (four squares), and install:
   - **Python** (by Microsoft)
   - **Jupyter** (by Microsoft)

## Step 4: Get the lesson files and create the environment

1. Download the lesson files: on the [GitHub repository](https://github.com/FluidSedDynamics/getting-started-with-python), click **Code → Download ZIP**, and unzip it into your `Documents` folder. The unzipped folder is named `getting-started-with-python-main`. You can rename it to `getting-started-with-python`.
   (If you already know Git: `git clone https://github.com/FluidSedDynamics/getting-started-with-python.git`.)
2. In VS Code, choose **File → Open Folder...** and open the `getting-started-with-python` folder.
3. Open VS Code's built-in terminal with **Terminal → New Terminal**. It starts inside the folder you opened.
4. Run:

   ```bash
   uv sync
   ```

   uv reads the file `pyproject.toml`, downloads Python 3.13 if you do not have it, creates an environment in a hidden folder named `.venv`, and installs NumPy, SciPy, pandas, Matplotlib, and Jupyter into it. The first run takes a minute or two. Later runs take seconds.

## Step 5: Open a notebook and select the kernel

1. In the VS Code file explorer, open `01-setup/completed/check_install.ipynb`.
2. Click **Select Kernel** in the top-right corner, then **Python Environments...**, and choose the one marked **.venv** (`Python 3.13 (.venv)`).
3. Click **Run All** at the top.

If every cell runs and you see a plot at the bottom, **you are set up.** 🎉

```{tip}
VS Code remembers the kernel for each notebook. For any notebook inside this folder, choose the `.venv` environment.
```

## Using uv for your own projects

For your own research or class projects, give each project its own folder and environment:

```bash
uv init my-project            # make a new project folder
cd my-project
uv add numpy scipy pandas matplotlib ipykernel   # add packages to it
```

Then open `my-project` in VS Code and select its `.venv` kernel. Other commands you will use:

| Command | What it does |
|---|---|
| `uv add <package>` | install a package into this project (and record it in `pyproject.toml`) |
| `uv remove <package>` | uninstall it |
| `uv sync` | make the environment match `pyproject.toml` (after downloading someone else's project) |
| `uv run python script.py` | run a script with this project's environment |
| `uv run jupyter lab` | open JupyterLab in the browser, if you prefer it to VS Code |
| `uv self update` | update uv itself |

```{note}
Because `pyproject.toml` (and the `uv.lock` file uv creates) records exactly what a project needs, a labmate can recreate your environment with a single `uv sync`. That makes your analysis reproducible.
```
