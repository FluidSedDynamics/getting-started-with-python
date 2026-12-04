---
title: Markdown and LaTeX quick reference
---

## Markdown

| You type | You get |
|---|---|
| `# Heading 1`, `## Heading 2` | headings |
| `**bold**`, `*italic*` | **bold**, *italic* |
| `` `code` `` | `code` |
| `[text](https://...)` | a link |
| `![caption](figures/photo.jpg)` | an image |
| `- item` or `1. item` | lists |
| `> quote` | a block quote |

Tables:

```text
| Site       | Q [m^3/s] |
|------------|-----------|
| New River  | 66        |
| Sinking Ck | 2.4       |
```

## LaTeX math

Inline: `$Q = UHW$` → $Q = UHW$

Display:

```latex
$$
\frac{\partial c}{\partial t} + \nabla \cdot (\mathbf{u} c) = \nabla \cdot (K \nabla c) - w_s \frac{\partial c}{\partial z}
$$
```

$$
\frac{\partial c}{\partial t} + \nabla \cdot (\mathbf{u} c) = \nabla \cdot (K \nabla c) - w_s \frac{\partial c}{\partial z}
$$

Aligned equations:

```latex
$$
\begin{aligned}
q_* &= 8\,(\tau_* - \tau_{*c})^{3/2} \\
\tau_{*c} &\approx 0.047
\end{aligned}
$$
```

| Want | Type | Get |
|---|---|---|
| Greek | `\rho, \tau, \theta, \Delta` | $\rho, \tau, \theta, \Delta$ |
| Sub/superscripts | `R_h^{2/3}`, `\tau_{*c}` | $R_h^{2/3}$, $\tau_{*c}$ |
| Fractions | `\frac{a}{b}` | $\frac{a}{b}$ |
| Units (upright) | `9.81~\mathrm{m\,s^{-2}}` | $9.81~\mathrm{m\,s^{-2}}$ |
| Words in math | `Q_\text{bankfull}` | $Q_\text{bankfull}$ |
| Averages | `\overline{u}`, `\langle u \rangle` | $\overline{u}$, $\langle u \rangle$ |
| Derivatives | `\frac{dU}{dx}`, `\partial_t` | $\frac{dU}{dx}$, $\partial_t$ |
| Approx / prop. | `\approx`, `\propto`, `\sim` | $\approx$, $\propto$, $\sim$ |

## Differences from LaTeX in a paper

Notebooks render math with MathJax, not a full LaTeX installation. So:

- **No packages:** `\SI{}{}` from `siunitx` does not work. Write units with `\mathrm{}`.
- **No equation numbers or `\label`/`\ref`** in VS Code or Jupyter. (This website does support them.)
- `\newcommand` works, but only from the cell where it is defined onward.
- Use `$$...$$` for display math. `\begin{equation}` also works, but its numbering will not.

## More references

- [LaTeX mathematics (Wikibooks)](https://en.wikibooks.org/wiki/LaTeX/Mathematics)
- [LaTeX math cheat sheet for undergraduates (PDF)](https://tug.ctan.org/info/undergradmath/undergradmath.pdf)
- [Markdown guide](https://www.markdownguide.org/basic-syntax/)
