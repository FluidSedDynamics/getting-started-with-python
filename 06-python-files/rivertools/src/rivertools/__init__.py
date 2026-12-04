"""rivertools: small, reusable functions for river hydraulics.

The functions listed below can be used directly as rivertools.<name>.
The unit conversions live in the submodule rivertools.units.
"""

from . import units
from .hydraulics import bed_shear_stress, discharge, froude, manning_velocity

__all__ = ["bed_shear_stress", "discharge", "froude", "manning_velocity", "units"]
__version__ = "0.1.0"
