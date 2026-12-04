---
title: Notebooks, data, and sharing
---

Git was made for plain-text code. Notebooks and data files need a little extra care.

## Notebooks in Git

A notebook (`.ipynb`) is a text file in a format called JSON. It holds your code and Markdown, and also every **output**: printed numbers, tables, and figures stored as long blocks of encoded text. That causes two problems:

- **Noisy diffs.** Rerun one cell and the stored output changes, so the diff shows hundreds of changed lines even if you changed no code.
- **Conflicts that are hard to fix.** Two people editing the same notebook can produce a conflict inside the JSON, which is miserable to repair by hand.

Habits that keep this under control:

1. **See diffs the readable way.** VS Code shows the changes in a notebook cell by cell, with the outputs, when you click it in the Source Control panel. Use that, not the raw diff.
2. **Clear outputs before committing work in progress.** Click **Clear All Outputs** in the notebook toolbar, save, then commit. The code and Markdown are what matter; anyone can rerun it to get the outputs.
3. **Keep outputs when they are the point**, for example a finished analysis you want others to read on GitHub without running it. This site keeps the outputs of its worked notebooks so they display on the web.
4. **One person per notebook at a time.** If two people need to work on the same analysis, split it into two notebooks, or put the shared code in a `.py` file ([module 06](../../06-python-files/python-files.md)), which Git merges easily.

To strip outputs automatically every time you commit, use [`nbstripout`](https://github.com/kynan/nbstripout):

```bash
uv add --dev nbstripout
uv run nbstripout --install
```

After that, Git stores every notebook without outputs, while the copy in your folder keeps them.

## Data in Git

| Data | What to do |
|---|---|
| small text files (CSV, up to a few MB) that the analysis needs | commit them, in `data/raw/` |
| large files, or many images | do **not** commit them: store them elsewhere and say where in the README |
| files your code makes (`data/processed/`, `figures/`) | list them in `.gitignore` |
| anything confidential, or that you do not have the right to share | never commit it |

GitHub warns about files over 50 MB and rejects files over 100 MB, and every version of every file stays in the history forever. A 2 GB folder of flume photos does not belong in Git, even if you delete it later.

Where to keep large data instead:

- **During the project:** your university's research storage or a shared drive, with the path or download instructions in the README.
- **When you publish:** a data repository that gives it a DOI, such as [HydroShare](https://www.hydroshare.org/) (for water data), [Zenodo](https://zenodo.org/), or your university's repository. Then your code can download it, as the notebooks on this site do.

[Git LFS](https://git-lfs.com/) (Large File Storage) is another option for big files that must live with the code, but GitHub's free storage for it is limited.

## Sharing your code with a paper

When the paper is accepted, make the code citable, so readers can find, run, and credit it:

1. **Clean up the repository.** The README explains what each notebook does and how to run it (`uv sync`, then run the notebooks in order). Check that it runs from a fresh clone.
2. **Add a license.** Without one, nobody may legally reuse your code. [MIT](https://choosealicense.com/licenses/mit/) is a common choice for code, and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for text and figures. On GitHub, **Add file → Create new file**, name it `LICENSE`, and pick a template.
3. **Make the repository public.**
4. **Archive it with a DOI.** Connect your GitHub account to [Zenodo](https://zenodo.org/), switch on the repository there, and then create a **release** on GitHub (**Releases → Draft a new release**, tag `v1.0`). Zenodo archives that version and gives it a DOI to cite in the paper's data and code availability statement.

The `uv.lock` file in your repository records the exact version of every package, so someone can rebuild your environment years later with `uv sync`.

## Practice: put your case study on GitHub

Bring everything together with the [Big Falls case study](../../10-case-study-big-falls/case-study-big-falls.md) report you wrote:

1. Make a new project with `uv init --package big-falls` and add the packages you need with `uv add`.
2. Lay it out as in [Organizing a project](../../11-good-habits/notes/01-project-structure.md): the data in `data/raw/`, your functions in `src/big_falls/`, your report notebook in `notebooks/`.
3. Write a README and a `.gitignore`, and commit in small steps with clear messages.
4. Publish it to GitHub as a private repository, and invite your advisor as a collaborator (**Settings → Collaborators**).
5. Ask a labmate to clone it, run `uv sync`, and run your notebook. If anything fails for them, fix it, commit, and push.

When step 5 works, you have a reproducible analysis: the skill this whole site has been building toward.
