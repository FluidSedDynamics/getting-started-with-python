"""Draw the Fluid & Sediment Dynamics Group emblem with Matplotlib.

Everything in the picture is computed:
  - bed: sand and gravel grains settled under gravity in a tiny DEM-like model
  - bedload: saltation hops (steep rise, long descent)
  - suspended load: turbulent paths up from the bed (E) and down to it (D)
  - flocs: random aggregates of small spheres grown by attachment
Equations around the ring are Matplotlib mathtext (Computer Modern), turned
into paths and bent along the circle, so the SVG needs no fonts.

Outputs go to images/: fsd-emblem.png and .svg (full emblem: web and print),
fsd-logo.svg (bold version, site header) and favicon.png (browser tab).

Run from the repository root:  uv run python tools/make_logo.py
"""

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, PathPatch, FancyArrowPatch
from matplotlib.path import Path
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from pathlib import Path as FilePath

plt.rcParams.update({"mathtext.fontset": "cm", "svg.fonttype": "path"})

# Colors
WATER = "#12405f"
RING = "#0a2a42"
LINE = "#9fd8f2"   # streamlines, profile
TEXT = "#e6f3fa"
SAND = "#d9a55a"
SAND_DARK = "#a8762f"
FLOC = "#c9b27a"
FLOC_EDGE = "#7c6638"

R_IN, R_OUT = 0.78, 1.0          # inner disk and ring
FP = FontProperties(family="serif", size=10)


def sphere(ax, x, y, r, base, dark, z=5, clip=None):
    """A shaded sphere: base disk plus a few offset highlight disks."""
    for c in [Circle((x, y), r, fc=dark, ec="none", zorder=z),
              Circle((x - 0.12 * r, y + 0.12 * r), 0.85 * r, fc=base, ec="none", zorder=z),
              Circle((x - 0.35 * r, y + 0.38 * r), 0.28 * r, fc="white", alpha=0.55,
                     ec="none", zorder=z)]:
        ax.add_patch(c)
        if clip is not None:
            c.set_clip_path(clip)


def curved_text(ax, s, radius, center_angle, size, top=True, color=TEXT):
    """Typeset mathtext `s` and bend it along a circle of `radius`.

    center_angle in degrees (90 = top). Text reads left to right; on the top
    arc letters stand outward, on the bottom arc they stand upright.
    """
    tp = TextPath((0, 0), s, size=size, prop=FP)
    polys = [densify(q, step=size / 40) for q in tp.to_polygons()]
    allv = np.vstack(polys)
    xmin, xmax = allv[:, 0].min(), allv[:, 0].max()
    ymin, ymax = allv[:, 1].min(), allv[:, 1].max()
    verts, codes = [], []
    for q in polys:
        verts += list(q) + [q[0]]
        codes += [Path.MOVETO] + [Path.LINETO] * (len(q) - 1) + [Path.CLOSEPOLY]
    v = np.array(verts, dtype=float)
    v[:, 0] -= (xmin + xmax) / 2
    v[:, 1] -= (ymin + ymax) / 2           # center the text on the arc
    th0 = np.radians(center_angle)
    if top:
        th = th0 - v[:, 0] / radius
        rr = radius + v[:, 1]
    else:
        th = th0 + v[:, 0] / radius
        rr = radius - v[:, 1]
    out = np.column_stack([rr * np.cos(th), rr * np.sin(th)])
    ax.add_patch(PathPatch(Path(out, codes), fc=color, ec="none", lw=0, zorder=20))
    return (xmax - xmin) / radius          # angular width, for checking fit


def densify(poly, step):
    """Add points along each straight edge so the outline bends smoothly."""
    out = []
    for p0, p1 in zip(poly[:-1], poly[1:]):
        n = max(1, int(np.ceil(np.hypot(*(p1 - p0)) / step)))
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(p0 + t * (p1 - p0))
    return np.vstack(out)


def flat_text(ax, s, x, y, size, color=TEXT, ha="center"):
    tp = TextPath((0, 0), s, size=size, prop=FP)
    v = tp.vertices.copy()
    w = v[:, 0].max() - v[:, 0].min()
    h = v[:, 1].max() - v[:, 1].min()
    v[:, 0] += x - {"center": w / 2, "left": 0, "right": w}[ha] - tp.vertices[:, 0].min()
    v[:, 1] += y - h / 2 - tp.vertices[:, 1].min()
    ax.add_patch(PathPatch(Path(v, tp.codes), fc=color, ec="none", lw=0, zorder=21))


def make_floc(rng, n=26, r_mean=0.022):
    """Grow an irregular aggregate: each new primary particle touches an old one."""
    pts = [(0.0, 0.0, r_mean)]
    while len(pts) < n:
        i = rng.integers(len(pts))
        xi, yi, ri = pts[i]
        r = r_mean * rng.uniform(0.7, 1.25)
        a = rng.uniform(0, 2 * np.pi)
        x, y = xi + (ri + r) * np.cos(a), yi + (ri + r) * np.sin(a)
        if all(np.hypot(x - xj, y - yj) >= 0.98 * (r + rj) for xj, yj, rj in pts):
            pts.append((x, y, r))
    p = np.array(pts)
    p[:, :2] -= p[:, :2].mean(axis=0)
    return p


GRAVEL = "#a7a196"
GRAVEL_DARK = "#6d685e"
PORE = "#5e4520"


def build_bed(rng, n=230, floor=-0.95, wall=0.9, steps=1500):
    """Settle a mix of sand and gravel under gravity (a tiny DEM-like model).

    Grains start scattered above the floor, fall a little each step, and are
    pushed apart wherever they overlap, until they pack into a bed.
    """
    gravel = rng.random(n) < 0.14
    r = np.where(gravel, rng.uniform(0.045, 0.06, n), rng.uniform(0.02, 0.03, n))
    x = rng.uniform(-wall, wall, n)
    y = floor + rng.uniform(0.1, 1.2, n)
    for _ in range(steps):
        y -= 0.004                                    # gravity
        for _ in range(4):                            # resolve overlaps
            dx = x[:, None] - x[None, :]
            dy = y[:, None] - y[None, :]
            d = np.hypot(dx, dy) + np.eye(n)
            overlap = np.clip(r[:, None] + r[None, :] - d, 0, None)
            np.fill_diagonal(overlap, 0)
            push = 0.5 * overlap / d
            x += (push * dx).sum(axis=1)
            y += (push * dy).sum(axis=1)
            y = np.maximum(y, floor + r)
            x = np.clip(x, -wall + r, wall - r)
    return list(zip(x, y, r, gravel))


def grain(ax, x, y, r, gravel=False, z=7, clip=None):
    if gravel:
        sphere(ax, x, y, r, GRAVEL, GRAVEL_DARK, z=z, clip=clip)
    else:
        sphere(ax, x, y, r, SAND, SAND_DARK, z=z, clip=clip)


def floc(ax, x0, y0, seed, n, r_mean, z=8):
    for x, y, r in make_floc(np.random.default_rng(seed), n=n, r_mean=r_mean):
        ax.add_patch(Circle((x0 + x, y0 + y), r, fc=FLOC, ec=FLOC_EDGE, lw=0.6, zorder=z))


def path_arrow(ax, x, y, color=LINE, ls=(0, (3, 2)), lw=1.1, z=6):
    """Draw a trajectory with an arrowhead at its end."""
    ax.plot(x[:-3], y[:-3], color=color, lw=lw, ls=ls, zorder=z, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch((x[-4], y[-4]), (x[-1], y[-1]), arrowstyle="-|>",
                                 mutation_scale=8, color=color, lw=lw, zorder=z,
                                 shrinkA=0, shrinkB=0))


def hop(x1, x2, yb, h, n=60):
    """A saltation hop: steep rise, long gentle descent."""
    t = np.linspace(0, 1, n)
    f = np.sqrt(t) * (1 - t)
    return x1 + t * (x2 - x1), yb + h * f / f.max()


def wander(xs, ys, xe, ye, amp, k, phase, n=80):
    """A turbulent path: a straight drift plus smooth sideways wiggles."""
    s = np.linspace(0, 1, n)
    env = np.sin(np.pi * s)   # wiggles fade out at both ends
    x = xs + (xe - xs) * s + amp * env * np.sin(2 * np.pi * k * s + phase)
    y = ys + (ye - ys) * s + 0.3 * amp * env * np.sin(2 * np.pi * (k + 0.7) * s)
    return x, y


def draw_emblem(ax, simple=False):
    ax.set_xlim(-1.02, 1.02)
    ax.set_ylim(-1.02, 1.02)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), R_OUT, fc=RING, ec="none", zorder=0))
    disk = Circle((0, 0), R_IN, fc=WATER, ec="none", zorder=1)
    ax.add_patch(disk)
    ax.add_patch(Circle((0, 0), R_IN, fc="none", ec=LINE, lw=1.2, zorder=10))

    # --- mixed sand and gravel bed ----------------------------------------
    rng = np.random.default_rng(11)
    bed = build_bed(rng)
    bed_top = -0.50
    # line the bed up so its average surface height is at bed_top
    xs_s = np.linspace(-0.5, 0.5, 200)
    surf = [max((y + np.sqrt(max(r**2 - (xx - x) ** 2, 0)) for x, y, r, _ in bed
                 if abs(xx - x) < r), default=-1) for xx in xs_s]
    shift = bed_top - 0.01 - np.mean(surf)
    bed = [(x, y + shift, r, g) for x, y, r, g in bed]
    # pore space: shade everything below the line through the top grains' centers
    xs = np.linspace(-0.85, 0.85, 400)
    env = np.full_like(xs, -1.0)
    for x, y, r, _ in bed:
        inside = np.abs(xs - x) < 0.8 * r
        env[inside] = np.maximum(env[inside], y)
    verts = [(-1, -1)] + list(zip(xs, env)) + [(1, -1), (-1, -1)]
    pore = PathPatch(Path(verts), fc=PORE, ec="none", zorder=2)
    ax.add_patch(pore)
    pore.set_clip_path(disk)
    for x, y, r, gravel in bed:
        grain(ax, x, y, r, gravel, z=3, clip=disk)

    # --- mean flow: one arrow, left to right ---------------------------------
    ax.add_patch(FancyArrowPatch((-0.66, 0.24), (-0.20, 0.24), arrowstyle="-|>",
                                 mutation_scale=16, color=LINE, lw=2.6, zorder=6,
                                 shrinkA=0, shrinkB=0))

    # --- bedload: saltating sand and a hopping gravel ------------------------
    hx, hy = hop(-0.42, -0.04, bed_top, 0.19)
    path_arrow(ax, hx, hy)
    grain(ax, hx[24], hy[24], 0.03)
    gx, gy = hop(0.10, 0.36, bed_top + 0.02, 0.07)
    path_arrow(ax, gx, gy)
    grain(ax, gx[20], gy[20], 0.05, gravel=True)

    # --- suspended load: entrainment (E) and deposition (D) -----------------
    ex, ey = wander(0.52, bed_top + 0.02, 0.44, -0.04, 0.05, 2.0, 0.3)
    path_arrow(ax, ex, ey, ls=(0, (1, 2)), lw=1.3)
    grain(ax, ex[-1] + 0.0, ey[-1] + 0.05, 0.028)
    dx_, dy_ = wander(0.02, 0.30, 0.0, -0.16, 0.05, 1.6, 1.0)
    path_arrow(ax, dx_, dy_, ls=(0, (1, 2)), lw=1.3)
    grain(ax, 0.02, 0.34, 0.028)
    for (x, y) in [(0.14, 0.14), (0.30, 0.04), 
                   (0.62, -0.16), (-0.42, -0.02), (-0.30, 0.48), (0.46, 0.34)]:
        grain(ax, x, y, 0.017)

    # --- flocs ------------------------------------------------------------
    fx, fy = 0.24, 0.48
    floc(ax, fx, fy, 7, n=24 if not simple else 14, r_mean=0.022)
    ax.add_patch(FancyArrowPatch((fx, fy - 0.13), (fx, fy - 0.27), arrowstyle="-|>",
                                 mutation_scale=9, color=TEXT, lw=1.4, zorder=8))
    floc(ax, 0.55, 0.16, 0, n=10, r_mean=0.02)
    floc(ax, -0.02, 0.58, 2, n=7, r_mean=0.017)
    floc(ax, 0.13, -0.10, 0, n=6, r_mean=0.016)

    if not simple:
        flat_text(ax, r"$\mathbf{u}$", -0.43, 0.33, 0.10)
        flat_text(ax, r"$q_b$", -0.23, -0.21, 0.08)
        flat_text(ax, r"$E$", 0.61, -0.40, 0.08)
        flat_text(ax, r"$D$", -0.10, -0.08, 0.08)
        flat_text(ax, r"$\overline{w'c'}$", 0.33, -0.18, 0.075)
        flat_text(ax, r"$w_s$", fx + 0.09, fy - 0.21, 0.085, ha="left")

    # --- equations around the ring ---------------------------------------
    if not simple:
        rmid = (R_IN + R_OUT) / 2
        curved_text(ax, r"$w_s=\frac{(s-1)\,g\,d^{2}}{18\,\nu}$", rmid, 130, 0.085)
        curved_text(ax, r"$\frac{u}{u_*}=\frac{1}{\kappa}\ln\frac{z}{z_0}$", rmid, 50, 0.085)
        curved_text(ax, r"$(1-\lambda_p)\frac{\partial \eta}{\partial t}"
                        r"=-\nabla\cdot\mathbf{q}_b+D-E$",
                    rmid, 270, 0.085, top=False)
        curved_text(ax, r"$\theta=\frac{\tau_b}{(\rho_s-\rho)\,g\,d}$", rmid, 180, 0.075)
        curved_text(ax, r"$\Delta\rho_f \propto (D_f/D_p)^{\,n_f-3}$", rmid, 0, 0.075)


def draw_favicon(ax):
    """Bold version for 16-64 px: a sand and gravel bed, a hopping grain, a floc."""
    ax.set_xlim(-1.02, 1.02)
    ax.set_ylim(-1.02, 1.02)
    ax.set_aspect("equal")
    ax.axis("off")
    disk = Circle((0, 0), 1.0, fc=WATER, ec="none", zorder=0)
    ax.add_patch(disk)
    bed = [(-0.75, -0.62, 0.22, True), (-0.30, -0.70, 0.2, False), (0.12, -0.62, 0.24, True),
           (0.58, -0.66, 0.2, False), (-0.52, -0.95, 0.2, False), (0.36, -0.98, 0.22, True),
           (-0.08, -1.02, 0.2, False), (0.86, -0.92, 0.2, True)]
    for x, y, r, g in bed:
        grain(ax, x, y, r, g, z=3, clip=disk)
    hx, hy = hop(-0.55, 0.55, -0.40, 0.55)
    ax.plot(hx[:-6], hy[:-6], color=LINE, lw=7, zorder=4, solid_capstyle="round")
    ax.add_patch(FancyArrowPatch((hx[-8], hy[-8]), (hx[-1], hy[-1]), arrowstyle="-|>",
                                 mutation_scale=40, color=LINE, lw=0, zorder=4))
    grain(ax, hx[22], hy[22], 0.15, z=6)
    for x, y, r in make_floc(np.random.default_rng(0), n=7, r_mean=0.07):
        ax.add_patch(Circle((0.38 + x, 0.55 + y), r, fc=FLOC, ec=FLOC_EDGE, lw=1.5, zorder=6))


OUT = FilePath(__file__).resolve().parent.parent / "images"


def new_axes():
    fig, ax = plt.subplots(figsize=(4, 4))
    fig.subplots_adjust(0, 0, 1, 1)
    return fig, ax


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    svg_meta = {"Date": None}     # no timestamp, so reruns do not change the file

    fig, ax = new_axes()
    draw_emblem(ax)
    fig.savefig(OUT / "fsd-emblem.svg", transparent=True, metadata=svg_meta)   # for print
    fig.savefig(OUT / "fsd-emblem.png", dpi=150, transparent=True)               # 600 px, for the web

    fig, ax = new_axes()
    draw_favicon(ax)
    fig.savefig(OUT / "fsd-logo.svg", transparent=True, metadata=svg_meta)
    fig.savefig(OUT / "favicon.png", dpi=24, transparent=True)   # 96 x 96 pixels
    print("wrote", *sorted(f.name for f in OUT.iterdir()))
