---
title: Putting figures in LaTeX
---

## Keep figures in their own folder

```text
my-paper/
├── main.tex
├── references.bib
└── figures/
    ├── rating_curve.pdf
    └── field_data.pdf
```

Have your notebooks or scripts save figures directly into `figures/` (for example `fig.savefig('../my-paper/figures/rating_curve.pdf')`). Then rerunning the analysis updates the paper, and you never copy files by hand. If you write on Overleaf, upload the PDFs to a `figures` folder there, or link Overleaf to a GitHub repository ([module 12](../../12-git-github/git-github.md)).

## Include a figure at its natural size

Because the figure was made at the right width, include it **without** a `width=` option:

```latex
\usepackage{graphicx}   % in the preamble

\begin{figure}
  \centering
  \includegraphics{figures/rating_curve.pdf}
  \caption{Stage--discharge measurements at the New River at Radford, VA (USGS 03171000), 1939--2022.}
  \label{fig:rating}
\end{figure}
```

For a figure that spans both columns of a two-column journal, use `figure*`:

```latex
\begin{figure*}
  \centering
  \includegraphics{figures/field_data.pdf}
  \caption{(a) Cross-section of Sinking Creek. (b) USGS field measurements at Radford, colored by year.}
  \label{fig:field}
\end{figure*}
```

Refer to figures by label, never by number: `as shown in Figure~\ref{fig:rating}` or `Figure~\ref{fig:field}b`. The `~` keeps "Figure" and its number on the same line.

## Find your column and text widths

Put this line anywhere in the body of your document and compile:

```latex
column: \the\columnwidth, text: \the\textwidth
```

The PDF then shows the widths in points (pt). Divide by 72.27 to get inches, or use `paperfig.pt_to_in()`:

```python
fig, ax = plt.subplots(figsize=paperfig.size(paperfig.pt_to_in(243.9)))
```

Delete the line once you have the numbers.

```{warning}
If LaTeX reports **`Overfull \hbox`** at the line of an `\includegraphics`, the figure is wider than the column. For example, a 3.5 in figure in a 3.375 in column overflows by 9 pt. Remake the figure at the column width rather than adding `width=\columnwidth`, which would shrink the fonts.
```

## A checklist before a figure goes in a paper

- Made at the final width, and included without scaling
- Every axis has a quantity **and units**, with symbols matching the text
- Tick labels are readable and do not overlap (check log axes!)
- Lines can be told apart in grayscale (line styles or markers, not only color)
- Panels labeled (a), (b), ... and each label is mentioned in the caption
- Saved as PDF (or PNG at 300 dpi or more for images)
- The caption says what is plotted, where, and when, so the figure can be understood without the text
- The code that made it is saved, so you can remake it after the reviews come back
