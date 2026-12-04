---
title: "Coming from MATLAB"
---

If you know MATLAB, you already know how to think in arrays, and most of it carries over to NumPy. This page lists the equivalents, and then the differences that trip people up.

All the Python below assumes

```python
import numpy as np
import matplotlib.pyplot as plt
```

## Equivalents

### Making arrays

| MATLAB | Python (NumPy) |
|---|---|
| `a = [1 2 3]` | `a = np.array([1, 2, 3])` |
| `A = [1 2; 3 4]` | `A = np.array([[1, 2], [3, 4]])` |
| `0:0.1:1` | `np.arange(0, 1.1, 0.1)`, or better `np.linspace(0, 1, 11)` |
| `linspace(0, 1, 11)` | `np.linspace(0, 1, 11)` |
| `zeros(3, 4)`, `ones(3, 4)` | `np.zeros((3, 4))`, `np.ones((3, 4))` (note the extra parentheses) |
| `NaN(3, 1)` | `np.full(3, np.nan)` |
| `[X, Y] = meshgrid(x, y)` | `X, Y = np.meshgrid(x, y)` |
| `rand(3)` | `rng = np.random.default_rng(); rng.random((3, 3))` |

### Size and indexing

| MATLAB | Python (NumPy) |
|---|---|
| `a(1)` | `a[0]` (counting starts at **0**) |
| `a(end)` | `a[-1]` |
| `a(2:4)` | `a[1:4]` (the end of a slice is **not** included) |
| `a(end-2:end)` | `a[-3:]` |
| `A(2, 3)` | `A[1, 2]` |
| `A(:, 1)` | `A[:, 0]` |
| `length(a)` | `len(a)` |
| `numel(A)` | `A.size` |
| `size(A)` | `A.shape` |
| `A(:)` | `A.ravel()` (MATLAB goes down columns, NumPy along rows) |
| `A'` | `A.T` |
| `a(a > 5)` | `a[a > 5]` |
| `find(a > 5)` | `np.flatnonzero(a > 5)` or `np.where(a > 5)[0]` |
| `isempty(a)` | `a.size == 0` |

### Math

| MATLAB | Python (NumPy) |
|---|---|
| `A .* B`, `A ./ B`, `A .^ 2` | `A * B`, `A / B`, `A**2` (element by element is the default) |
| `A * B` (matrix product) | `A @ B` |
| `A \ b` | `np.linalg.solve(A, b)` |
| `sum(a)`, `mean(a)`, `max(a)` | `np.sum(a)`, `np.mean(a)`, `np.max(a)`, or `a.sum()`, ... |
| `sum(A, 1)` (down columns) | `np.sum(A, axis=0)` |
| `cumsum(a)`, `diff(a)` | `np.cumsum(a)`, `np.diff(a)` |
| `log(x)`, `log10(x)`, `exp(x)` | `np.log(x)`, `np.log10(x)`, `np.exp(x)` |
| `pi`, `Inf`, `NaN` | `np.pi`, `np.inf`, `np.nan` |
| `isnan(a)` | `np.isnan(a)` |
| `mean(a, 'omitnan')` | `np.nanmean(a)` |
| `round(x, 2)` | `np.round(x, 2)` |
| `mod(a, b)` | `a % b` |

### Control flow and functions

| MATLAB | Python |
|---|---|
| `for i = 1:n ... end` | `for i in range(n):` (gives 0 to n-1), then an indented block |
| `if x > 0 ... elseif ... else ... end` | `if x > 0:` / `elif ...:` / `else:` |
| `while ... end` | `while ...:` |
| `x ~= y`, `~a` | `x != y`, `not a` (or `~a` for a boolean array) |
| `a && b`, `a \|\| b` | `a and b`, `a or b` (`&` and `\|` for boolean arrays) |
| `function y = f(x) ... end` in `f.m` | `def f(x):` ... `return y`, anywhere; many per file |
| `f = @(x) x.^2` | `f = lambda x: x**2` (or a normal `def`) |
| `% comment` | `# comment` |
| `disp(x)` | `print(x)` |
| `fprintf('Q = %.1f\n', Q)` | `print(f'Q = {Q:.1f}')` |
| `num2str(x)` | `str(x)`, or an f-string |

### Data and files

| MATLAB | Python |
|---|---|
| cell array `{1, 'a', [2 3]}` | list `[1, 'a', [2, 3]]` |
| struct `s.Q = 5` | dictionary `s = {'Q': 5}`, then `s['Q']` |
| table, `readtable('f.csv')` | pandas DataFrame, `pd.read_csv('f.csv')` ([module 08](../../08-pandas/pandas.md)) |
| `load('f.mat')` | `scipy.io.loadmat('f.mat')` returns a dictionary |
| `save('f.mat', 'x')` | `scipy.io.savemat('f.mat', {'x': x})`, or `np.save('x.npy', x)` |
| `datetime`, `datenum` | `pd.to_datetime(...)` |

### Plotting

| MATLAB | Python (Matplotlib) |
|---|---|
| `figure; plot(x, y, 'r--')` | `fig, ax = plt.subplots()`, then `ax.plot(x, y, 'r--')` |
| `hold on` | not needed: every `ax.plot` adds to the same axes |
| `xlabel`, `ylabel`, `title` | `ax.set_xlabel`, `ax.set_ylabel`, `ax.set_title` |
| `legend('a', 'b')` | `ax.plot(..., label='a')`, then `ax.legend()` |
| `subplot(2, 1, 1)` | `fig, axs = plt.subplots(2, 1)`, then `axs[0]` |
| `semilogy`, `loglog` | `ax.semilogy`, `ax.loglog` |
| `axis([x1 x2 y1 y2])` | `ax.set_xlim(x1, x2)`, `ax.set_ylim(y1, y2)` |
| `print -dpdf fig.pdf` | `fig.savefig('fig.pdf')` |

### SciPy

| MATLAB | Python (SciPy) |
|---|---|
| `trapz(x, y)` | `integrate.trapezoid(y, x)` (note the order) |
| `integral(f, a, b)` | `integrate.quad(f, a, b)` |
| `fzero(f, [a b])` | `optimize.brentq(f, a, b)` |
| `fsolve(f, x0)` | `optimize.fsolve(f, x0)` |
| `lsqcurvefit`, `fit` | `optimize.curve_fit` |
| `interp1(x, y, xi)` | `np.interp(xi, x, y)` (note the order) |
| `ode45` | `integrate.solve_ivp` |
| `polyfit`, `polyval` | `np.polyfit`, `np.polyval` |

## Differences that trip people up

**1. Counting starts at 0, and slices leave out the end.** `a[0:3]` is the first **three** elements, indices 0, 1, and 2. One way to remember it: `a[:3]` is the first 3 elements and `a[3:]` is the rest, with no overlap.

**2. `*` is element by element.** In NumPy, `A * B` multiplies element by element, like MATLAB's `.*`. For the matrix product, use `A @ B`.

**3. `b = a` does not copy.** In MATLAB, `b = a; b(1) = 0;` leaves `a` alone. In Python, `b = a` gives the **same** array a second name, so changing `b` changes `a`. Use `b = a.copy()`. The same goes for lists and DataFrames. See the [errors and debugging notebook](../completed/02_errors_and_debugging.ipynb).

**4. Indentation is the syntax.** Python has no `end`. The block inside a `for`, `if`, or `def` is whatever is indented under it (by 4 spaces), and the block ends when the indentation does.

**5. A 1-D array is not a row or a column.** `np.array([1, 2, 3])` has shape `(3,)`: it is neither $1 \times 3$ nor $3 \times 1$, and `.T` does nothing to it. Usually that is what you want. When you need a column, use `a[:, np.newaxis]` or `a.reshape(-1, 1)`.

**6. Functions come from packages.** MATLAB has every function loaded all the time. In Python you `import` what you need, and call it with its package name: `np.sqrt`, not `sqrt`. That is a little more typing, but you always know where a function comes from.

**7. No semicolons needed, and nothing prints unless you ask.** A line in a script prints nothing. In a notebook, only the **last** line of a cell shows its value. Use `print()` for anything else.

**8. Strings use either quote.** `'text'` and `"text"` are the same. Join strings with `+`, or use f-strings: `f'run {n:02d}'`.
