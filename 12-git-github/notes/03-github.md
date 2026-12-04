---
title: "GitHub: backing up and sharing"
---

So far the history lives only on your computer. Putting the repository on GitHub gives you a backup, lets you work from more than one computer, and lets other people see and contribute to your code.

## Put a project on GitHub

**The easy way, from VS Code.** In the **Source Control** panel, click **Publish Branch** (or **Publish to GitHub**). Choose a **private** or **public** repository, and VS Code creates it on GitHub and uploads your commits.

**The manual way.** On GitHub, click **+** (top right) → **New repository**. Give it the same name as your folder, and leave it **empty**: do not add a README, license, or `.gitignore`, because your project already has them. GitHub then shows the commands to connect your folder to it:

```bash
git remote add origin https://github.com/YOUR-USERNAME/flume-study.git
git push -u origin main
```

`origin` is the usual name for the copy on GitHub. `-u` makes it the default, so from then on, plain `git push` is enough.

### Private or public?

Start **private** while the work is in progress: only you and the people you invite can see it. Make it public when the paper is published, or sooner if your group works in the open. You can change this any time under the repository's **Settings**.

Your advisor may ask you to create the repository inside the group's organization, [FluidSedDynamics](https://github.com/FluidSedDynamics), rather than under your own account, so the code stays with the group after you graduate.

## The everyday cycle

Once the project is on GitHub, the cycle grows by two steps:

```text
git pull                 # 1. get any changes from GitHub first
  ... edit, run, check ...
git add .                # 2. stage
git commit -m "..."      # 3. commit
git push                 # 4. send your commits to GitHub
```

In VS Code, the **Sync Changes** button in the Source Control panel does the pull and the push in one click. The number next to the arrows in the status bar at the bottom shows how many commits are waiting to come down (↓) or go up (↑).

**Pull before you start working**, especially on a project you share or edit on two computers. It saves most conflicts before they start.

## Get a copy of a repository: `git clone`

To work on a repository that is already on GitHub, yours from another computer or someone else's, **clone** it. On the repository's page, click the green **Code** button and copy the URL. Then:

```bash
git clone https://github.com/FluidSedDynamics/getting-started-with-python.git
cd getting-started-with-python
uv sync
```

In VS Code: **File → New Window**, then **Clone Git Repository...** and paste the URL.

A clone is a complete copy, with the whole history. `git pull` keeps it up to date. If you downloaded this site's files as a ZIP in [setup](../../01-setup/notes/01-uv-and-vscode.md), cloning is the better way: one `git pull` brings you every update.

## Working together

### When two people change the same thing: conflicts

Git combines changes automatically when they are to different files, or to different parts of a file. When two people change **the same lines** differently, Git cannot know which one is right. It stops `git pull` with a **merge conflict**, and marks the spot in the file:

```text
<<<<<<< HEAD
n = 0.035     # Big Falls, from tables
=======
n = 0.040     # Big Falls, calibrated to the 2020 flood
>>>>>>> origin/main
```

The top part is your version and the bottom part is theirs. Edit the file to what it should be, delete the marker lines, then `git add` the file and `git commit`. VS Code highlights conflicts and gives buttons to **Accept Current**, **Accept Incoming**, or **Accept Both**, and a merge editor for harder cases.

Conflicts are normal and fixable. Pulling often, committing small changes, and not having two people edit the same notebook at the same time keep them rare.

### Branches and pull requests

A **branch** is a separate line of history, for trying something without disturbing the working version on `main`:

```bash
git switch -c try-new-friction-law      # make a branch and switch to it
  ... edit, commit as usual ...
git push -u origin try-new-friction-law
git switch main                         # back to main, unchanged
```

In VS Code, click the branch name at the bottom left of the window to switch branches or make a new one.

When the work on a branch is ready, open a **pull request** on GitHub: a page that shows all the changes, where others can read them, comment, and approve before the branch is **merged** into `main`. This is how changes to shared group code, and to this site, are reviewed.

To suggest a change to someone else's repository that you cannot push to, **fork** it first (the **Fork** button on GitHub makes your own copy), push a branch to your fork, and open a pull request from there.

```{tip}
Found a mistake on this site? Click the GitHub icon at the top of the page to go to its repository, and open an **Issue** describing it, or a pull request that fixes it.
```

## Practice

1. Publish your `practice-git` project from [the previous page](02-first-repository.md) to GitHub as a **private** repository. Find your commits on the repository's page.
2. Edit the `README.md` directly on GitHub (the pencil icon), and commit there. Then `git pull` on your computer and check that the change arrived.
3. Clone the repository into a second folder. Change the same line of `README.md` in both copies, commit and push one, then pull in the other. Resolve the conflict.

Next: [Notebooks, data, and sharing](04-notebooks-and-data.md).
