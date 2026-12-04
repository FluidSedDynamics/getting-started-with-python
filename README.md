# Python for Water and Earth Science

Getting going with Python, Jupyter notebooks, and VS Code for river, fluid, and sediment science.

**Read the site: [fluidseddynamics.github.io/getting-started-with-python](https://fluidseddynamics.github.io/getting-started-with-python/)**

This repository replaces [kstrm/Starting-out-with-python](https://github.com/kstrm/Starting-out-with-python).

## Quick start

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and [VS Code](https://code.visualstudio.com/) (with the Python and Jupyter extensions).
2. Get this repository (**Code → Download ZIP**, or `git clone`), then open the folder in VS Code.
3. In VS Code's terminal, run:

   ```bash
   uv sync
   ```

4. Open `01-setup/completed/check_install.ipynb`, select the `.venv` kernel, and click **Run All**.

Prefer conda? `conda env create -f environment.yml` with [Miniforge](https://conda-forge.org/download/). Full instructions are in [module 01](01-setup/setup.md).

## Layout

Each module folder (`00-why-code` ... `12-git-github`) can contain:

- `<module-name>.md` (for example `setup.md`): the module's overview page
- `notes/`: lesson notes in Markdown
- `notebooks/`: student versions of the notebooks (with blanks)
- `completed/`: worked notebooks with outputs (these are shown on the site)
- `exercises/`: practice problems

## Editing notebooks

Edit and run the **completed** notebook in `<module>/completed/`. In any code cell that students should fill in themselves, make the first line `# Solution` (comment lines right after it are kept as hints). Then regenerate the student versions:

```bash
uv run python tools/make_student_versions.py
```

CI fails if the student versions in `notebooks/` are out of date.

## Building the site locally

```bash
npm install -g mystmd   # needs Node.js
myst start              # live preview at http://localhost:3000
```

The site is built and published to GitHub Pages automatically on every push to `main` (see `.github/workflows/deploy.yml`). The **Test notebooks** workflow reruns every completed notebook on Linux, macOS, and Windows.

## Who made this

Written and maintained by the [Fluid & Sediment Dynamics Group](https://strom.cee.vt.edu/) at Virginia Tech. Kyle Strom is the primary author and Tom Ashley the secondary author, and other members of the group have contributed.

## How to cite

Strom, K., Ashley, T., and the Fluid & Sediment Dynamics Group (2026). *Python for Water and Earth Science*. Virginia Tech. https://fluidseddynamics.github.io/getting-started-with-python/

See [CITATION.cff](CITATION.cff), or use **Cite this repository** on GitHub for APA and BibTeX.

## License

- **Code and notebooks:** [MIT](LICENSE)
- **Lesson notes, exercise text, and figures:** [CC BY-NC 4.0](LICENSE-CONTENT)
