---
title: "10 Case study: will Big Falls flood?"
---

# Case study: will Big Falls flood?

> *I own land next to Big Falls on the New River. It floods whenever the discharge is larger than about 2000 m³/s. How often will that happen, and should I build there?*

This module answers a real question from start to finish, with the tools from all the earlier modules: pandas to load the gage data, SciPy to fit distributions and solve equations, and matplotlib to show the results. Each notebook is one part of the answer.

## Learning goals

- Estimate flood frequency from annual peaks: ranking, exceedance probability, recurrence interval, and the risk of a flood over $N$ years
- Fit probability distributions with `scipy.stats` (Gumbel, log-Pearson type III), and use `sf` and `isf` to move between discharge and probability
- Calibrate a model parameter (Manning's $n$) to measurements, test it, and check that the model's assumptions hold
- Run a sensitivity analysis to see which uncertain inputs matter
- Test a theory (the Shields criterion) against measurements, and explain where it fails
- Combine the parts into a clear answer that says which conclusions survive the uncertainty

## Notebooks

Work through these in order. Each uses results from the one before.

| Notebook (worked version) | Student version (with blanks) |
|---|---|
| [Part 1: flood frequency](completed/01_flood_frequency.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/10-case-study-big-falls/notebooks/01_flood_frequency.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/10-case-study-big-falls/notebooks/01_flood_frequency.ipynb) |
| [Part 2: how deep?](completed/02_flow_depth.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/10-case-study-big-falls/notebooks/02_flow_depth.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/10-case-study-big-falls/notebooks/02_flow_depth.ipynb) |
| [Part 3: will the bed move?](completed/03_bed_motion.ipynb) | [Open in Colab](https://colab.research.google.com/github/FluidSedDynamics/getting-started-with-python/blob/main/10-case-study-big-falls/notebooks/03_bed_motion.ipynb) · [Download](https://raw.githubusercontent.com/FluidSedDynamics/getting-started-with-python/main/10-case-study-big-falls/notebooks/03_bed_motion.ipynb) |

If you downloaded the whole repository, the student versions are in this module's `notebooks/` folder. The notebooks download their data from GitHub if they cannot find it, for example on Colab.

## Data

- **Annual peak flows** for the New River at Radford, VA (USGS 03171000), from [module 08](../08-pandas/pandas.md)
- **Flume runs** in this module's [`data/` folder](https://github.com/FluidSedDynamics/getting-started-with-python/tree/main/10-case-study-big-falls/data): ten runs in a 1.2 m wide gravel-bed flume, with the slope, discharge, depth, and the sizes of grains that moved

## Your turn: write it up

The point of a case study is the answer, not the code. Once you have worked through the notebooks, write a short report **as a notebook**, for the landowner:

1. Start with the answer in two or three sentences.
2. Show the evidence: one figure for each part, each with a caption, and the key equations in LaTeX.
3. List the assumptions and uncertainties, and say whether they could change the answer.
4. Keep the code that makes each figure in the notebook, so anyone can rerun it. Move helper functions into a `.py` file ([module 06](../06-python-files/python-files.md)).

Then try the same analysis for a gage near you: download its annual peaks ([Getting USGS data](../08-pandas/notes/01-getting-usgs-data.md)) and rerun part 1.

## Further reading

- England, J.F., Jr., et al. (2019). [Guidelines for determining flood flow frequency: Bulletin 17C](https://pubs.usgs.gov/publication/tm4B5). U.S. Geological Survey Techniques and Methods 4-B5.
- [FEMA Flood Map Service Center](https://msc.fema.gov/portal/home): official flood zones for any U.S. address
- [scipy.stats](https://docs.scipy.org/doc/scipy/reference/stats.html): all the probability distributions
