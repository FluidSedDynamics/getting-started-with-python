---
title: Troubleshooting setup
---

## `uv: command not found` (or "not recognized" on Windows)

The installer added uv to your PATH, but terminals that were already open do not know that yet. **Close every terminal, including VS Code, and reopen.** If it still fails on a Mac, run `source $HOME/.local/bin/env`. On Windows, sign out and back in.

## VS Code does not show `.venv` when I select a kernel

- Make sure you ran `uv sync` **inside the lesson folder** and that a `.venv` folder now exists there.
- Make sure you opened the **folder** in VS Code (**File → Open Folder**), not just a single notebook file.
- In **Select Kernel**, choose **Python Environments...** (not "Jupyter Kernel..."). If `.venv` is still missing, choose **Select Another Kernel → Python Environments → Enter interpreter path** and point it to:
  - macOS/Linux: `.venv/bin/python`
  - Windows: `.venv\Scripts\python.exe`
- Reload VS Code with **Cmd/Ctrl + Shift + P → Developer: Reload Window**.

## `ModuleNotFoundError: No module named 'numpy'`

The notebook is connected to a different Python than the one where the packages are installed. Check the kernel name in the top-right corner of the notebook and switch it to `.venv` (or `pyscience` if you use Miniforge).

## I already have Anaconda installed

You do not need to uninstall it, but keep it from taking over:

- If your terminal prompt starts with `(base)`, conda is activating itself in every terminal. Turn that off with:

  ```bash
  conda config --set auto_activate_base false
  ```

- In VS Code, select the `.venv` kernel, not `base` or anything under `anaconda3`.

If you want to remove Anaconda completely, follow [Anaconda's uninstall instructions](https://www.anaconda.com/docs/getting-started/anaconda/uninstall).

## Windows: "running scripts is disabled on this system"

PowerShell blocks scripts by default. Run this once in PowerShell, then try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Still stuck?

Copy the **full** error message, along with what you ran and whether you are on a Mac or Windows, and send it to a labmate or post it in the group channel. The last line of an error usually says what went wrong, and the lines above it say where.
