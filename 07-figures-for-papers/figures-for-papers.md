---
title: "07 Figures for papers"
---

# Figures for papers

Make figures that go straight into a LaTeX paper or thesis at their natural size, with fonts that suit the paper and nothing to fix by hand.

## Learning goals

- Size a figure to your manuscript's column or page width, so it drops into LaTeX without scaling
- Use the group's Matplotlib style file for consistent fonts (9 pt Latin Modern Sans), ticks, and colors
- Switch the font to Computer Modern (serif) or Helvetica in one line, when a paper or journal needs it
- Save vector PDFs with embedded fonts, and know when to use PNG instead
- Build multi-panel figures with shared axes and (a), (b) labels, using colors everyone can read
- Include figures in LaTeX with `\includegraphics`, `\label`, and `\ref`

## Notebooks

Work through these in order.

| Notebook (worked version) | Student version (with blanks) |
|---|---|
| [Journal-ready figures](completed/01_journal_figures.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/07-figures-for-papers/notebooks/01_journal_figures.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/07-figures-for-papers/notebooks/01_journal_figures.ipynb) |
| [Multi-panel figures](completed/02_multipanel_figures.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/07-figures-for-papers/notebooks/02_multipanel_figures.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/07-figures-for-papers/notebooks/02_multipanel_figures.ipynb) |

Then read [Putting figures in LaTeX](notes/01-figures-in-latex.md).

## The group's figure files

A few small files do all the work. Copy them, **including the `fonts/` folder**, into your own projects (or put them in your own package, as in [module 06](../06-python-files/notes/03-reuse-across-projects.md)):

| File | What it does |
|---|---|
| [`paper.mplstyle`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/07-figures-for-papers/completed/paper.mplstyle) | Matplotlib style: 9 pt Latin Modern Sans text and math, inward ticks, thin lines, embedded fonts, a color-blind-friendly palette. Use with `plt.style.use('paper.mplstyle')`. |
| [`paperfig.py`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/07-figures-for-papers/completed/paperfig.py) | `paperfig.size('single')` and friends for figure sizes, `paperfig.pt_to_in()`, and `paperfig.label_panels(axs)` for (a), (b), ... labels. Importing it also makes the fonts in `fonts/` available to Matplotlib. |
| [`paper-serif.mplstyle`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/07-figures-for-papers/completed/paper-serif.mplstyle), [`paper-helvetica.mplstyle`](https://github.com/FluidSedDynamics/getting-started-with-python/blob/main/07-figures-for-papers/completed/paper-helvetica.mplstyle) | Font add-ons: `plt.style.use(['paper.mplstyle', 'paper-serif.mplstyle'])` for Computer Modern (serif), or `'paper-helvetica.mplstyle'` for Helvetica/Arial |
| [`fonts/`](https://github.com/FluidSedDynamics/getting-started-with-python/tree/main/07-figures-for-papers/completed/fonts) | Latin Modern Sans, the sans-serif Computer Modern, free to share under the GUST Font License |

Matplotlib can also load a style straight from the web, which is handy on Colab. (The font then falls back to Matplotlib's default unless `paperfig.py` and the `fonts/` folder are there too; the notebooks download them for you.)

```python
plt.style.use('https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/07-figures-for-papers/completed/paper.mplstyle')
```

## Further reading

- [Ten simple rules for better figures](https://doi.org/10.1371/journal.pcbi.1003833) (Rougier, Droettboom & Bourne, *PLoS Comput. Biol.*, 2014)
- [Matplotlib: customizing with style sheets and rcParams](https://matplotlib.org/stable/users/explain/customizing.html)
- [Okabe–Ito color-blind-friendly palette](https://jfly.uni-koeln.de/color/)
