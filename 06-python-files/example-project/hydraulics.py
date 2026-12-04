"""Open-channel hydraulics functions for wide, steady, uniform flow.

All functions use SI units: lengths in m, velocities in m/s,
discharge in m^3/s, stress in Pa.

Import it from a script or notebook in the same folder with

    import hydraulics as hy
    hy.manning_velocity(2.0, 0.0005)
"""

import numpy as np

# Constants used as default values below
G = 9.81          # gravitational acceleration [m/s^2]
RHO = 1000.0      # density of water [kg/m^3]


def discharge(U, H, W):
    """Water discharge Q = U H W [m^3/s] for mean velocity U, depth H, and width W."""
    return U * H * W


def manning_velocity(H, S, n=0.035):
    """Mean velocity [m/s] from Manning's equation, using R_h = H (wide channel).

    Parameters
    ----------
    H : float or array
        Flow depth [m].
    S : float
        Channel slope [-].
    n : float, optional
        Manning roughness coefficient [s/m^(1/3)]. Default 0.035.
    """
    return H ** (2 / 3) * np.sqrt(S) / n


def froude(U, H, g=G):
    """Froude number U / sqrt(g H) [-]."""
    return U / np.sqrt(g * H)


def bed_shear_stress(H, S, rho=RHO, g=G):
    """Bed shear stress tau_b = rho g H S [Pa]."""
    return rho * g * H * S


# Code below this line runs only when you run this file directly
# (python hydraulics.py), not when another file imports it.
if __name__ == "__main__":
    U = manning_velocity(2.0, 0.0005)
    print(f"Quick check: U = {U:.2f} m/s, Fr = {froude(U, 2.0):.2f}")
