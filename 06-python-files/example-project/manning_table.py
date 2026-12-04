"""Make a table and a figure of Manning velocity and discharge vs depth.

Run it from a terminal (from any folder):

    uv run python 06-python-files/example-project/manning_table.py

or click the Run button (the triangle) at the top right of VS Code.
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

import hydraulics as hy

# Folder this script lives in, so paths work no matter where you run it from
HERE = Path(__file__).parent

# ---- Inputs -----------------------------------------------------------------
W = 220        # channel width [m]
S = 0.0005     # slope [-]
n = 0.035      # Manning n
depths = np.linspace(0.5, 4.0, 8)   # flow depths [m]


def main():
    U = hy.manning_velocity(depths, S, n)
    Q = hy.discharge(U, depths, W)
    Fr = hy.froude(U, depths)

    # Print a table
    print(f"{'H [m]':>8} {'U [m/s]':>8} {'Q [m^3/s]':>10} {'Fr':>6}")
    for row in zip(depths, U, Q, Fr):
        print("{:8.2f} {:8.2f} {:10.0f} {:6.2f}".format(*row))

    # Save a figure (scripts save figures to files; there is no notebook to show them in)
    fig, ax = plt.subplots(figsize=(5, 3.5), layout="constrained")
    ax.plot(Q, depths, marker="o")
    ax.set_xlabel("Discharge, $Q$ [m$^3$/s]")
    ax.set_ylabel("Depth, $H$ [m]")
    ax.set_title(f"$W$ = {W} m, $S$ = {S}, $n$ = {n}", fontsize=10)

    out = HERE / "output"
    out.mkdir(exist_ok=True)
    fig.savefig(out / "manning_depth_discharge.pdf")
    print(f"Saved {out / 'manning_depth_discharge.pdf'}")


if __name__ == "__main__":
    main()
