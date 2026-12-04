---
title: "09 SciPy: integrate, solve, fit"
---

# SciPy: integrate, solve, fit

[SciPy](https://scipy.org/) holds the numerical methods that come up again and again in science and engineering. This module covers the three you will use most: integrating data and functions, solving equations that cannot be rearranged by hand, and fitting models to data. All the examples use data from earlier modules.

## Learning goals

- Integrate data with `integrate.trapezoid` and `cumulative_trapezoid` (flow area, volume of water past a gage)
- Integrate a formula with `integrate.quad`, and check it against a known answer
- Solve implicit equations with `optimize.brentq` and `optimize.fsolve` (Manning normal depth, Colebrook friction factor, critical depth)
- Fit a model to data with `optimize.curve_fit`, get parameter uncertainties, and judge the fit from its residuals
- Choose between fitting $Q$ and fitting $\ln Q$, and invert a curve with `np.interp`

## Notebooks

Work through these in order.

| Notebook (worked version) | Student version (with blanks) |
|---|---|
| [Integration](completed/01_integration.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/09-scipy/notebooks/01_integration.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/09-scipy/notebooks/01_integration.ipynb) |
| [Solving equations: root finding](completed/02_root_finding.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/09-scipy/notebooks/02_root_finding.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/09-scipy/notebooks/02_root_finding.ipynb) |
| [Curve fitting: a rating curve for the Radford gage](completed/03_curve_fitting.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/09-scipy/notebooks/03_curve_fitting.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/09-scipy/notebooks/03_curve_fitting.ipynb) |

If you downloaded the whole repository, the student versions are in this module's `notebooks/` folder. The notebooks read data from the [05 Plotting](../05-plotting/plotting.md) and [08 Pandas](../08-pandas/pandas.md) modules, and download it from GitHub if they cannot find it, for example on Colab.

## Which SciPy function?

| Task | Function |
|---|---|
| integrate data at points | `scipy.integrate.trapezoid`, `cumulative_trapezoid` |
| integrate a function | `scipy.integrate.quad` |
| solve $f(x) = 0$ for one unknown | `scipy.optimize.brentq` (with a bracket), `fsolve` (with a guess) |
| solve several equations at once | `scipy.optimize.fsolve`, `root` |
| fit a model with parameters | `scipy.optimize.curve_fit` |
| fit a straight line or polynomial | `np.polyfit`, `scipy.stats.linregress` |
| interpolate between points | `np.interp`, `scipy.interpolate` |
| probability distributions | `scipy.stats` (used in [module 10](../10-case-study-big-falls/case-study-big-falls.md)) |
| ordinary differential equations | `scipy.integrate.solve_ivp` |

## Coming from MATLAB?

| MATLAB | Python |
|---|---|
| `trapz(x, y)` | `integrate.trapezoid(y, x)` (note the order) |
| `integral(f, a, b)` | `integrate.quad(f, a, b)` |
| `fzero(f, [a b])` | `optimize.brentq(f, a, b)` |
| `fsolve(f, x0)` | `optimize.fsolve(f, x0)` |
| `lsqcurvefit`, `fit` | `optimize.curve_fit` |
| `interp1(x, y, xi)` | `np.interp(xi, x, y)` |
| `ode45` | `integrate.solve_ivp` |

## Further reading

- [SciPy user guide](https://docs.scipy.org/doc/scipy/tutorial/index.html)
- [SciPy API reference: integrate](https://docs.scipy.org/doc/scipy/reference/integrate.html), [optimize](https://docs.scipy.org/doc/scipy/reference/optimize.html)
