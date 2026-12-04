---
title: What Git is, and setting it up
---

## Git and GitHub

**Git** keeps the history of a project folder. Each time you reach a point worth keeping, you take a snapshot called a **commit**, with a short message saying what changed. Later you can see every change, who made it and why, and go back to any earlier version. It replaces folders full of `analysis_v2_final_REALLY.ipynb`.

**GitHub** is a website that stores a copy of your Git project, called a **repository** (or repo). It gives you a backup, a way to work with other people on the same code, and a place to share your code with the world. This site is a GitHub repository: [FluidSedDynamics/getting-started-with-python](https://github.com/FluidSedDynamics/getting-started-with-python).

Git runs on your computer and works without the internet. GitHub is one of several sites that host Git repositories (GitLab and Bitbucket are others).

### What it is good for in research

- **A safety net.** Try a risky change: if it does not work, go back.
- **A lab notebook for your code.** Which version of the analysis made the figures in the paper you submitted in March? The history knows.
- **Working together.** You and your advisor can both edit the same project and merge the changes.
- **Sharing.** Journals and funders increasingly ask for code. A public GitHub repository, archived with a DOI, is the usual way to provide it ([Notebooks, data, and sharing](04-notebooks-and-data.md)).

## One-time setup

### 1. Install Git

You did this in [setup](../../01-setup/notes/01-uv-and-vscode.md). Check it in a terminal:

```bash
git --version
```

### 2. Tell Git who you are

Every commit records an author. Set your name and email once on each computer:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@university.edu"
git config --global init.defaultBranch main
git config --global pull.rebase false
```

Use the same email as your GitHub account. The third line names the main line of history `main`, which is what GitHub expects. The last line tells `git pull` to **merge** when your commits and someone else's have both moved on; without it, newer versions of Git stop and ask you to choose.

### 3. Make a GitHub account

Sign up at [github.com](https://github.com). Choose a username you will be happy to put on a CV. Students can also get free extra features through [GitHub Education](https://education.github.com/).

To join the group's organization, [FluidSedDynamics](https://github.com/FluidSedDynamics), send your username to your advisor.

### 4. Connect VS Code to GitHub

The easiest way to sign in is through VS Code: click the **Accounts** icon (the person at the bottom of the left sidebar) and choose **Sign in with GitHub**. A browser window opens to approve it. After that, VS Code handles the login whenever it talks to GitHub.

```{tip}
GitHub no longer accepts your password for Git in the terminal. If you want to push from the terminal too, install the [GitHub CLI](https://cli.github.com/) and run `gh auth login` once: it sets up the login for you.
```

## Three places your files live

It helps to know the three places Git keeps track of:

| Place | What it holds | How things move there |
|---|---|---|
| **Working folder** | your files, as you edit them | you save a file |
| **Staging area** | the changes you have picked for the next commit | `git add` |
| **Repository** (history) | every commit ever made | `git commit` |

Then, with GitHub, a fourth: the **remote**, the copy of the repository on GitHub. `git push` sends your commits there, and `git pull` brings other people's commits to you.

The staging area lets you commit some changes and not others. For example, commit the fixed function now, but not the half-finished notebook.

Next: [Your first repository](02-first-repository.md).
