---
title: Your first repository
---

This page works through the everyday cycle of Git on your own computer: **change, check, stage, commit**. Each step is shown in the terminal and in VS Code. Use whichever you like; they do the same thing.

## Start a repository

If you made your project with `uv init --package` ([Organizing a project](../../11-good-habits/notes/01-project-structure.md)), it is already a Git repository. You can tell because it has a hidden `.git` folder, which holds the whole history. (Never edit or delete `.git` by hand.)

For any other folder, start one with:

```bash
cd my-project
git init
```

In VS Code: open the folder, click the **Source Control** icon in the left sidebar (three dots joined by lines), and click **Initialize Repository**.

## Check what has changed: `git status`

`git status` is the command you will type most. It tells you what has changed since the last commit:

```bash
git status
```

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore
	.python-version
	README.md
	data/
	pyproject.toml
	src/
```

**Untracked** files are ones Git has never saved. Git reminds you what to do next: `git add`.

In VS Code, the **Source Control** panel shows the same list. The letters next to each file mean **U** untracked, **M** modified, **A** added, and **D** deleted.

## Choose what goes in a commit: `git add`

```bash
git add README.md src/            # add particular files or folders
git add .                         # or add everything that changed
```

In VS Code, hover over a file in the Source Control panel and click **+** (Stage Changes). To stage everything, click **+** next to the word **Changes**.

## Save a snapshot: `git commit`

```bash
git commit -m "Start flume study project"
```

In VS Code, type the message in the box at the top of the Source Control panel and click **Commit**.

### Write a good message

The message is for the person reading the history later. Write it as a short command saying what the commit does:

| Not useful | Useful |
|---|---|
| `update` | `Add Manning normal-depth solver` |
| `fixed stuff` | `Fix unit conversion in discharge (cfs to m^3/s)` |
| `asdf` | `Make Figure 3 two columns wide for JGR` |

**Commit often**, each time one piece of work is done and the code runs. Small commits with clear messages make the history useful. One huge commit at the end of the week does not.

## See the changes and the history

**What exactly changed?** `git diff` shows the lines removed (`-`) and added (`+`) since the last commit:

```bash
git diff
```

```text
diff --git a/src/flume_study/hydraulics.py b/src/flume_study/hydraulics.py
--- a/src/flume_study/hydraulics.py
+++ b/src/flume_study/hydraulics.py
@@ -4,4 +4,4 @@ def manning_Q(H, W, S, n):
     A = W * H
     R_h = A / (W + 2 * H)
-    return A * R_h**(2/3) * S**0.5
+    return A * R_h**(2/3) * S**0.5 / n
```

In VS Code, click a changed file in the Source Control panel to see the old and new versions side by side. **Check the diff before every commit**: it is the easiest way to catch a mistake, or a change you did not mean to make.

**What happened before?** `git log` lists the commits, newest first:

```bash
git log --oneline
```

```text
d5bb4e6 Fix Manning function: divide by n
670fdfd Start flume study project
```

The code at the start of each line (`d5bb4e6`) is the commit's ID. In VS Code, the history is in the **Timeline** view at the bottom of the Explorer, for whichever file is open.

## Undo things

| You want to | Command |
|---|---|
| throw away changes to a file since the last commit | `git restore file.py` |
| unstage a file (keep the changes, take it out of the next commit) | `git restore --staged file.py` |
| fix the message of the last commit, before pushing it | `git commit --amend -m "Better message"` |
| undo an old commit, by adding a new commit that reverses it | `git revert d5bb4e6` |
| look at a file as it was in an old commit | `git show 670fdfd:src/flume_study/hydraulics.py` |

`git restore file.py` really does throw your changes away: they were never committed, so Git cannot get them back. Everything that **was** committed is safe, which is the best reason to commit often.

## Tell Git what to ignore: `.gitignore`

Some files should never be committed: the environment (`.venv/`), files Python makes as it runs (`__pycache__/`), and anything your code can remake. List them in a file named `.gitignore` at the top of the project, one pattern per line:

```text
# Made by uv and Python
.venv/
__pycache__/

# Remade by the code
data/processed/
figures/

# Operating-system clutter
.DS_Store
Thumbs.db
```

`uv init` writes a `.gitignore` with the first lines already. Ignored files no longer show up in `git status`. See [this site's `.gitignore`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/.gitignore) for another example.

```{warning}
**Never commit passwords, API keys, or tokens.** Once something is in the history, deleting the file does not remove it, and a public repository is searched for keys by bots within minutes. Keep secrets in a file listed in `.gitignore`.
```

## Practice

1. Make a project with `uv init --package practice-git`, and look at it with `git status`.
2. Commit everything with the message `Start project`.
3. Add a function to a `.py` file in `src/practice_git/`. Look at the change with `git diff`, then commit it.
4. Break the function on purpose, and save the file. Use `git restore` to get the working version back.
5. Look at your history with `git log --oneline`, and in VS Code's Timeline.

Next: [GitHub: backing up and sharing](03-github.md).
