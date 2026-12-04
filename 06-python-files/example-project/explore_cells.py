# %% [markdown]
# # Exploring with cells in a .py file
#
# Lines starting with `# %%` split this file into cells. In VS Code, click
# **Run Cell** above any cell to run it in the Interactive Window, which works
# like a notebook. The file itself stays a plain Python file.

# %%
import numpy as np
import matplotlib.pyplot as plt

import hydraulics as hy

# %%
# Velocity for three roughness values
H = np.linspace(0.1, 3, 50)
for n in [0.025, 0.035, 0.05]:
    plt.plot(H, hy.manning_velocity(H, S=0.001, n=n), label=f"n = {n}")
plt.xlabel("Depth, H [m]")
plt.ylabel("U [m/s]")
plt.legend()
plt.show()

# %%
# Change a number and rerun just this cell
tau_b = hy.bed_shear_stress(H=2.0, S=0.0005)
print(f"tau_b = {tau_b:.2f} Pa")
