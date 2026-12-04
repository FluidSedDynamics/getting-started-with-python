---
title: Writing code others can read
---

The person most likely to read your code is you, six months from now, trying to remember how you made Figure 4. Code that is easy to read is easy to check, fix, and reuse. Here are the habits that make the biggest difference.

## Names that say what things are

```python
# Hard to read
x = d * 0.3048
r = a / p

# Easy to read
depth_m = depth_ft * 0.3048
R_h = area / wetted_perimeter
```

- Use **whole words** for most names, and the usual symbol when one exists in your field: `R_h`, `tau_b`, `u_star`, `Q`.
- Put the **units** in the name, or in a comment, wherever they could be confused: `Q_cfs` and `Q_cms`.
- Use `lowercase_with_underscores` for variables and functions, and `UPPERCASE` for constants that never change: `G = 9.81`.
- Avoid `l` (looks like 1), `O` (looks like 0), and names that hide built-in functions, such as `sum`, `max`, `list`, or `input`.

## No magic numbers

A number in the middle of a formula is a mystery to the reader:

```python
# What are 1650 and 0.047?
D_c = tau_b / (1650 * 9.81 * 0.047)
```

Give each one a name, once, near the top:

```python
RHO, RHO_S, G = 1000, 2650, 9.81     # water and quartz densities [kg/m^3], gravity [m/s^2]
TAU_STAR_C = 0.047                   # critical Shields number (Meyer-Peter and Mueller)

D_c = tau_b / ((RHO_S - RHO) * G * TAU_STAR_C)
```

Now the formula reads like the equation, and changing a value means changing one line.

## Functions instead of copy and paste

If you have pasted the same lines three times with small changes, make them a function. A bug then gets fixed once instead of three times. Keep functions short, doing one job, and give each a **docstring** saying what it takes and returns, with units:

```python
def shields_number(tau_b, D, rho=1000, rho_s=2650, g=9.81):
    """Shields number for bed shear stress tau_b [Pa] and grain diameter D [m]."""
    return tau_b / ((rho_s - rho) * g * D)
```

When a function is useful in more than one notebook, move it to a `.py` file ([module 06](../../06-python-files/python-files.md)).

## Comments say *why*, not *what*

The code already says what it does. A comment should say what the code cannot: why it is done this way, where a number came from, or what to watch out for.

```python
# Not useful
i = i + 1  # add one to i

# Useful
Q = Q[Q > 0]  # the gage reports 0 when it is ice-affected: drop those, do not treat them as no flow
```

In a notebook, explanations longer than a line belong in a Markdown cell, where you can use equations and full sentences.

## Let a formatter handle the spacing

How many spaces go around `=`, where to break long lines, single or double quotes: a **formatter** decides all of that for you, consistently, so you never have to think about it. The standard one is **Ruff**:

1. In VS Code, install the **Ruff** extension (by Astral).
2. Format a file or notebook cell with **Shift+Alt+F** (Windows) or **Shift+Option+F** (Mac). Or, in the settings, turn on **Format On Save**.

Ruff also points out likely mistakes as you type, such as a variable you defined but never used, or one you used but never defined.

## Keep notebooks tidy

- Put all the `import` lines in the **first code cell**.
- Use Markdown headings, so the notebook has an outline (VS Code shows it in the **Outline** view).
- Delete cells you no longer need, rather than leaving dead ends.
- **Restart and run all** before you share it ([Organizing a project](01-project-structure.md)).
