"""Helpers for making figures for papers. Use with the paper.mplstyle style.

    import matplotlib.pyplot as plt
    import paperfig                      # also makes the fonts in fonts/ available

    plt.style.use('paper.mplstyle')
    fig, axs = plt.subplots(1, 2, figsize=paperfig.size('double', aspect=0.4))
    paperfig.label_panels(axs)
"""

import logging
import string
from pathlib import Path

import numpy as np
from matplotlib import font_manager

# Embedding some fonts in a PDF makes the fontTools library print harmless
# warnings about font timestamps. Hide them.
logging.getLogger("fontTools").setLevel(logging.ERROR)

FONT_DIR = Path(__file__).resolve().parent / "fonts"


def add_fonts(folder=FONT_DIR):
    """Make every font file (.otf, .ttf) in a folder available to Matplotlib.

    Runs automatically on `import paperfig` for the fonts/ folder next to this
    file, which holds Latin Modern Sans, the font paper.mplstyle uses.
    Returns the names of the font families added.
    """
    files = [f for f in sorted(Path(folder).glob("*")) if f.suffix.lower() in (".otf", ".ttf")]
    for f in files:
        font_manager.fontManager.addfont(f)
    added = {str(f) for f in files}
    return sorted({e.name for e in font_manager.fontManager.ttflist if e.fname in added})


if FONT_DIR.is_dir():
    add_fonts()

# Widths [in] of common LaTeX layouts. Check your journal's author guidelines,
# or print \the\columnwidth and \the\textwidth in your LaTeX document
# (the answer is in pt; divide by 72.27 to get inches).
WIDTHS = {
    "single": 3.5,      # one column of a two-column journal
    "onehalf": 5.0,     # 1.5 columns
    "double": 7.0,      # full page width of a two-column journal
    "thesis": 6.0,      # full text width of a one-column document with 1.25 in margins
}

PT_PER_INCH = 72.27     # TeX points per inch


def size(width="single", aspect=0.75):
    """Figure size (width, height) in inches.

    Parameters
    ----------
    width : str or float
        A name from WIDTHS ('single', 'onehalf', 'double', 'thesis'),
        or a width in inches.
    aspect : float
        Height divided by width.
    """
    w = WIDTHS[width] if isinstance(width, str) else float(width)
    return (w, w * aspect)


def pt_to_in(pt):
    """Convert TeX points (e.g. from \\the\\columnwidth) to inches."""
    return pt / PT_PER_INCH


def label_panels(axs, fmt="({})", **kwargs):
    """Label panels (a), (b), (c), ... just above the top-left corner of each axes.

    The label is placed as a left-aligned axes title, so it never covers data
    and the layout makes room for it.

    Parameters
    ----------
    axs : array of Axes
        For example the axs returned by plt.subplots.
    fmt : str
        Format for each label; '{}' is replaced by the letter.
        For example fmt='({}) Cross-section' gives '(a) Cross-section'.
    """
    for ax, letter in zip(np.ravel(axs), string.ascii_lowercase):
        ax.set_title(fmt.format(letter), loc="left", **kwargs)
