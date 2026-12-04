---
title: "12 Git and GitHub"
---

# Git and GitHub

Git keeps the full history of your project, so you can always see what changed and go back. GitHub puts that history online, as a backup and a place to work with others and share your code. Together they are how research code is kept, shared, and published.

You can do everything in this module from VS Code's **Source Control** panel, and every page also shows the terminal commands.

## Learning goals

- Explain what version control is, and what Git and GitHub are
- Set up Git, a GitHub account, and VS Code's connection to it
- Check, stage, and commit changes, read the history, and undo mistakes
- Write a `.gitignore`, and keep secrets out of the history
- Push a project to GitHub, clone a repository, pull changes, and resolve a merge conflict
- Use branches and pull requests to work with others
- Handle notebooks and data files in Git, and archive code with a DOI when you publish

## Lessons

1. [What Git is, and setting it up](notes/01-git-setup.md)
2. [Your first repository](notes/02-first-repository.md)
3. [GitHub: backing up and sharing](notes/03-github.md)
4. [Notebooks, data, and sharing](notes/04-notebooks-and-data.md), ending with the final project: put your Big Falls case study on GitHub

## Quick reference

| You want to | Terminal | VS Code Source Control panel |
|---|---|---|
| start tracking a folder | `git init` | **Initialize Repository** |
| see what changed | `git status`, `git diff` | the list of changes; click a file for its diff |
| stage changes | `git add file` or `git add .` | **+** next to a file, or next to **Changes** |
| commit | `git commit -m "message"` | type the message, click **Commit** |
| see the history | `git log --oneline` | **Timeline** view, in the Explorer |
| throw away uncommitted changes to a file | `git restore file` | **Discard Changes** (curved arrow) next to a file |
| get a copy of a repository | `git clone URL` | **Clone Git Repository...** |
| get changes from GitHub | `git pull` | **Sync Changes** |
| send commits to GitHub | `git push` | **Sync Changes** |
| make and switch to a branch | `git switch -c name` | the branch name, bottom left |

## Further reading

- [GitHub Docs: Get started](https://docs.github.com/en/get-started)
- [Using Git source control in VS Code](https://code.visualstudio.com/docs/sourcecontrol/overview)
- [Pro Git](https://git-scm.com/book/en/v2), the free book, for when you want to go deeper
- Software Carpentry: [Version control with Git](https://swcarpentry.github.io/git-novice/)
