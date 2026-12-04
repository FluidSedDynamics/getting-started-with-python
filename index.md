---
title: Python for Water and Earth Science
subtitle: Getting going with Python, Jupyter notebooks, and VS Code
# Authors are listed here, not in myst.yml, so they show on the home page only.
authors:
  - name: Kyle Strom
    url: https://strom.cee.vt.edu/
    affiliations:
      - vt
  - name: Tom Ashley
  - name: Fluid & Sediment Dynamics Group
    url: https://strom.cee.vt.edu/
    affiliations:
      - vt
affiliations:
  - id: vt
    name: Virginia Tech
    department: Civil and Environmental Engineering
---

This site gets new students in our group up and running with **scientific Python**. We use Python to process field and lab data, make figures for papers, and solve the equations behind our theory and models. We do not build apps. Everything here is aimed at doing science.

You will learn to:

- install Python on your own computer and run Jupyter notebooks in **VS Code**
- write notebooks that mix code, text, and **LaTeX math**, the same math you write in papers
- use the core tools: **NumPy**, **Matplotlib**, **pandas**, and **SciPy**
- make figures that drop straight into a LaTeX manuscript
- keep your work under version control with **Git and GitHub**

## How to use this site

Work through the modules in order. Most modules have three parts:

| Part | What it is |
|---|---|
| **Notes** | Short reading on this site |
| **Notebook** | A worked notebook you can read here, then download or open in Colab and run yourself |
| **Practice** | Exercises to check that it stuck |

Each module's notebook comes in two versions. The *student version* has blanks for you to fill in. The *completed version* (the one shown on this site) has the answers and outputs.

```{tip}
Type the code yourself instead of copying and pasting it. It is slower, but you will remember it.
```

## The modules

| # | Module | You will be able to... |
|---|---|---|
| 00 | [Why code?](00-why-code/why-code.md) | explain what Python does for field, lab, and theory work |
| 01 | [Set up your computer](01-setup/setup.md) | run a notebook on your own machine with uv and VS Code |
| 02 | [Jupyter notebooks in VS Code](02-jupyter-vscode/jupyter-vscode.md) | write Markdown and LaTeX math, and run cells |
| 03 | [Python basics](03-python-basics/python-basics.md) | use variables, functions, lists, and loops |
| 04 | [NumPy](04-numpy/numpy.md) | do math on whole arrays of data at once |
| 05 | [Plotting with Matplotlib](05-plotting/plotting.md) | make clear, labeled plots |
| 06 | [Working with .py files](06-python-files/python-files.md) | write and run scripts, and import your own functions in any project |
| 07 | [Figures for papers](07-figures-for-papers/figures-for-papers.md) | make figures sized and styled for a LaTeX manuscript |
| 08 | [Pandas](08-pandas/pandas.md) | load, clean, and analyze USGS gage data |
| 09 | [SciPy](09-scipy/scipy.md) | integrate, solve equations, and fit curves |
| 10 | [Case study: will Big Falls flood?](10-case-study-big-falls/case-study-big-falls.md) | put it all together on a real question |
| 11 | [Good habits](11-good-habits/good-habits.md) | organize projects and read error messages |
| 12 | [Git and GitHub](12-git-github/git-github.md) | track your work and share it |

## Getting the files

The fastest way to get everything is to download this repository:

1. Go to the [GitHub repository](https://github.com/FluidSedDynamics/getting-started-with-python).
2. Click the green **Code** button, then **Download ZIP**, and unzip it somewhere sensible, such as your `Documents` folder. (The unzipped folder is named `getting-started-with-python-main`. You can rename it to `getting-started-with-python`.).

Once you reach [module 12](12-git-github/git-github.md) you will learn the better way, `git clone`.

## Where to go next

After this site, the course [Modeling of Environmental Flows](https://kstrm.github.io/modeling-environmental-flows/) uses the same tools to solve ODEs and PDEs for rivers and estuaries.

## Who made this

```{image} images/fsd-emblem.png
:alt: The Fluid & Sediment Dynamics Group emblem. Sand, gravel, and flocs move between a riverbed and the water column, ringed by equations for settling velocity, the law of the wall, the Shields number, floc density, and Exner sediment conservation.
:width: 300px
:align: center
```

This site is written and maintained by the [Fluid & Sediment Dynamics Group](https://strom.cee.vt.edu/) in the Department of Civil and Environmental Engineering at Virginia Tech. We study sediment transport, environmental hydraulics, and geomorphology. Our emblem was drawn with Matplotlib, using the same tools this site teaches ([`tools/make_logo.py`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/tools/make_logo.py)). Kyle Strom is the primary author and Tom Ashley the secondary author, and other members of the group have contributed.

Found a mistake, or something that did not work on your computer? [Open an issue](https://github.com/FluidSedDynamics/getting-started-with-python/issues) on GitHub, or tell us in person.

## How to cite

If these materials helped your research or teaching, please cite them:

> Strom, K., Ashley, T., and the Fluid & Sediment Dynamics Group (2026). *Python for Water and Earth Science*. Virginia Tech. https://fluidseddynamics.github.io/getting-started-with-python/

On GitHub, the **Cite this repository** button in the right-hand sidebar gives the same citation in APA and BibTeX formats.
