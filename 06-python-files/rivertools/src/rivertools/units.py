"""Unit conversions we use all the time."""

FT_TO_M = 0.3048          # 1 ft in m
CFS_TO_CMS = FT_TO_M**3   # 1 ft^3/s in m^3/s


def ft_to_m(x):
    """Convert feet to meters."""
    return x * FT_TO_M


def m_to_ft(x):
    """Convert meters to feet."""
    return x / FT_TO_M


def cfs_to_cms(Q):
    """Convert discharge from ft^3/s (cfs) to m^3/s (cms)."""
    return Q * CFS_TO_CMS


def cms_to_cfs(Q):
    """Convert discharge from m^3/s (cms) to ft^3/s (cfs)."""
    return Q / CFS_TO_CMS
