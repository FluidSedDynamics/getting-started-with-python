---
title: "00 Why code?"
---

# Why does an earth scientist or engineer need to code?

We study rivers and changing landscapes in three ways. Code is central to all three.

## 1. Field

Instruments in the field produce far more data than anyone can handle by hand. For example:

- A USGS stream gage records stage every 15 minutes, which adds up to about 35,000 values a year at a single site.
- A floc camera lowered from a boat on the Lower Mississippi takes about 1000 images in a 15-minute profile and measures roughly 100,000 particles, from 5 to 1000 µm.
- Surveys of large rivers such as Peru's Ucayali produce many kilometers of bathymetry and velocity data.

In each case the job is the same: **process the data from the instrument, then visualize it.**

→ You will learn this in [07 Pandas](../08-pandas/pandas.md) with real USGS data from the New River.

## 2. Laboratory

Flume experiments, particle image velocimetry (PIV), and experimental landscapes generate images and time series by the gigabyte. Again: **process, then visualize.**

→ You will learn this in [04 NumPy](../04-numpy/numpy.md), [05 Plotting](../05-plotting/plotting.md), and [06 Figures for papers](../07-figures-for-papers/figures-for-papers.md).

## 3. Theory and simulation

To ask *"Will my house flood?"* or *"Where does mud from the Mississippi go?"* we **solve governing equations**. Sometimes the goal is to develop theory and sometimes it is to make predictions. Examples are Manning's equation for flow depth or the 3D advection–diffusion equation for suspended mud.

→ You will start this in [08 SciPy](../09-scipy/scipy.md), and the [Modeling of Environmental Flows](https://kstrm.github.io/modeling-environmental-flows/) course takes it much further.

## Why Python?

- **It is a general-purpose language**, and it has excellent tools for science: NumPy, SciPy, pandas, and Matplotlib.
- **It is free and open source.** It runs on your laptop, a lab computer, and a supercomputer, and you never need a license.
- **Someone has probably already solved part of your problem.** If you have a problem, there is most likely a library to help, and it is probably on GitHub.
- **Notebooks combine code, results, and explanation**, including LaTeX equations, in one document that you can share.

## First, think of it as a fancy calculator

You do not need to know how to program to start. Python can be used like a really nice calculator, and you build from there. That is exactly where [module 03](../03-python-basics/python-basics.md) begins. First, [set up your computer](../01-setup/setup.md).
