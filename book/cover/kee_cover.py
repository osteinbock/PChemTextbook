"""Cover image of the textbook: chemical turbulence in the KEE model of CO oxidation on Pt(110).

Written by Claude (Opus 5.5, Anthropic) for this textbook, 2026-11-14, revising an earlier
draft script. Run:  python kee_cover.py            (simulate, save fields, render covers)
                    python kee_cover.py --render   (render again from the saved fields)

Model. The Krischer-Eiswirth-Ertl (KEE) model in the form used for spiral turbulence on
Pt(110) (P. S. Bodega, S. Alonso, H. H. Rotermund, arXiv:0902.3162, Eqs. 2-4 and Table I):

    du/dt = D lap(u) + k1 sCO pCO (1 - u^3) - k2 u - k3 u v
    dv/dt = k4 pO2 [sO,1x1 w + sO,1x2 (1 - w)] (1 - u - v)^2 - k3 u v
    dw/dt = k5 [ 1/(1 + exp((u0 - u)/du)) - w ]

u: CO coverage, v: oxygen coverage, w: fraction of the surface in the 1x1 phase.
The rate constants follow Arrhenius laws; at 540 K they give Table I of Bodega et al.
(k2 = 10.2 s^-1, k3 = 284 s^-1, k5 = 1.61 s^-1, D = 40 um^2 s^-1). This turbulent form sets
both saturation coverages to 1 and uses a faster phase transition than the original model of
M. Krischer, M. Eiswirth, G. Ertl, J. Chem. Phys. 96, 9161 (1992), which has v_s = 0.8 and
k5 = 0.15 s^-1 at this temperature.

Numerics. Explicit Euler on a 241 x 241 grid with 4 um spacing (964 um square), time step
2 ms, no-flux boundaries; the run checks the diffusion stability number and that every
coverage stays in [0, 1]. The start is a phase spiral built from the computed local limit
cycle, with a weak second phase defect and small random noise (fixed seed), so the run is
reproducible. Spiral breakup into turbulence follows within tens of seconds.

Rendering. The oxygen coverage v is mapped to color (white: low oxygen coverage, the
CO-covered surface; gold to red: rising oxygen coverage, with a dark rim at the edge of each
oxygen-covered region). Cropping and a 14 degree rotation are presentation only; the field is
not stretched. The script prints the width of the rendered field in micrometers for the
caption.
"""

import argparse
from pathlib import Path

import numpy as np
from numba import njit
from PIL import Image, ImageFilter
from scipy.integrate import solve_ivp
from scipy.ndimage import distance_transform_edt
from scipy.signal import find_peaks

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"

N = 241                  # grid points per side
DX = 4.0                 # grid spacing, micrometers
DT = 0.002               # time step, seconds
T_END = 200.0            # seconds
SAVE_TIMES = (80.0, 120.0, 160.0, 200.0)
SEED = 314159
INIT_ROT_DEG = 12.0      # clockwise rotation of the initial spiral

TEMP = 543.5             # K
PCO = 4.46e-5            # mbar
PO2 = 1.10e-4            # mbar
R = 1.98720425864083e-3  # kcal mol^-1 K^-1

K1 = 3.14e5                                   # s^-1 mbar^-1
K2 = 2.0e16 * np.exp(-38.0 / (R * TEMP))      # s^-1
K3 = 3.0e6 * np.exp(-10.0 / (R * TEMP))       # s^-1
K4 = 5.86e5                                   # s^-1 mbar^-1
K5 = 1056.1 * np.exp(-7.0 / (R * TEMP))       # s^-1 (1.61 s^-1 at 540 K)
D = 3.56e6 * np.exp(-12.3 / (R * TEMP))       # um^2 s^-1 (40 um^2 s^-1 at 540 K)
SCO, SO11, SO12 = 1.0, 0.6, 0.4
U0, DU = 0.35, 0.05

# Rendering window (fractions of the grid) and output size
CROP_ROWS = (0.08, 0.73)
CROP_COLS = (0.27, 0.92)
FIELD_PX = 1900          # the square crop is rendered at this size before rotation
ROT_DEG = 14.0
CANVAS = (1800, 2400)    # width, height in pixels (6 x 8 in at 300 dpi)


@njit(cache=True, fastmath=True)
def step(u, v, w, un, vn, wn, pco):
    """One explicit Euler step on any rectangular grid, no-flux edges; pco is the CO pressure at
    every grid point (mbar)."""
    nr, nc = u.shape
    invdx2 = 1.0 / (DX * DX)
    for i in range(nr):
        im = i - 1 if i else 0
        ip = i + 1 if i < nr - 1 else nr - 1
        for j in range(nc):
            jm = j - 1 if j else 0
            jp = j + 1 if j < nc - 1 else nc - 1
            uu = u[i, j]
            vv = v[i, j]
            ww = w[i, j]
            lap = (u[im, j] + u[ip, j] + u[i, jm] + u[i, jp] - 4.0 * uu) * invdx2
            vacant = max(0.0, 1.0 - uu - vv)
            fu = K1 * SCO * pco[i, j] * (1.0 - uu ** 3) - K2 * uu - K3 * uu * vv + D * lap
            fv = K4 * PO2 * (SO11 * ww + SO12 * (1.0 - ww)) * vacant ** 2 - K3 * uu * vv
            fw = K5 * (1.0 / (1.0 + np.exp((U0 - uu) / DU)) - ww)
            un[i, j] = uu + DT * fu
            vn[i, j] = vv + DT * fv
            wn[i, j] = ww + DT * fw


def local_rhs(_, z):
    uu, vv, ww = z
    vacant = 1.0 - uu - vv
    return (K1 * SCO * PCO * (1.0 - uu ** 3) - K2 * uu - K3 * uu * vv,
            K4 * PO2 * (SO11 * ww + SO12 * (1.0 - ww)) * vacant ** 2 - K3 * uu * vv,
            K5 * (1.0 / (1.0 + np.exp((U0 - uu) / DU)) - ww))


def limit_cycle():
    """One period of the local (well-mixed) oscillation, to seed a phase spiral."""
    sol = solve_ivp(local_rhs, (0.0, 120.0), (0.50, 0.05, 0.50), method="BDF",
                    rtol=1e-9, atol=1e-11, max_step=0.025)
    peaks, _ = find_peaks(sol.y[0], prominence=0.02)
    peaks = peaks[sol.t[peaks] > 80.0]
    if len(peaks) < 2:
        raise RuntimeError("no sustained local oscillation at these parameters")
    i1, i2 = peaks[-2], peaks[-1]
    tau = (sol.t[i1:i2 + 1] - sol.t[i1]) / (sol.t[i2] - sol.t[i1])
    return tau, sol.y[:, i1:i2 + 1], sol.t[i2] - sol.t[i1]


def initial_state():
    rng = np.random.default_rng(SEED)
    y, x = np.mgrid[0:N, 0:N]
    tau, orbit, period = limit_cycle()
    cc = (N - 1) / 2.0
    th = np.deg2rad(INIT_ROT_DEG)
    xr = np.cos(th) * (x - cc) - np.sin(th) * (y - cc) + cc
    yr = np.sin(th) * (x - cc) + np.cos(th) * (y - cc) + cc
    cx1, cy1 = 0.64 * N, 0.68 * N          # main spiral core
    cx2, cy2 = 0.20 * N, 0.86 * N          # weak second phase defect
    phase1 = np.mod(np.arctan2(yr - cy1, xr - cx1) / (2 * np.pi), 1.0)
    phase2 = np.mod(-np.arctan2(yr - cy2, xr - cx2) / (2 * np.pi), 1.0)
    blend2 = np.exp(-((xr - cx2) ** 2 + (yr - cy2) ** 2) / (2 * (0.20 * N) ** 2))
    phase = np.mod(phase1 + 0.58 * blend2 * (phase2 - 0.5), 1.0)
    fields = [np.interp(phase.ravel(), tau, orbit[k]).reshape(N, N) for k in range(3)]
    core = 1.0 - np.exp(-(np.hypot(xr - cx1, yr - cy1) / 4.2) ** 2)
    means = orbit.mean(axis=1)
    u, v, w = (means[k] + core * (fields[k] - means[k]) for k in range(3))
    u = u + rng.normal(0, 0.006, u.shape)
    print(f"period of the local oscillation: {period:.3f} s")
    return np.clip(u, 0, 1), np.clip(v, 0, 1), np.clip(w, 0, 1)


def simulate(out=None, pco_map=None, init=None, save_times=SAVE_TIMES):
    """Run the model. init = (u, v, w) on any rectangular grid replaces the square start of
    initial_state(); pco_map (same shape, mbar) replaces the uniform CO pressure PCO."""
    out = OUT if out is None else Path(out)
    out.mkdir(parents=True, exist_ok=True)
    mu = D * DT / DX ** 2
    if mu > 0.25:
        raise RuntimeError(f"diffusion stability number {mu:.4g} > 0.25")
    print(f"k2 = {K2:.4g} s^-1, k3 = {K3:.4g} s^-1, k5 = {K5:.4g} s^-1, "
          f"D = {D:.4g} um^2/s, diffusion number = {mu:.4g}")
    u, v, w = initial_state() if init is None else (np.array(a, dtype=float) for a in init)
    pco = np.full(u.shape, PCO) if pco_map is None else np.asarray(pco_map, dtype=float)
    un, vn, wn = np.empty_like(u), np.empty_like(v), np.empty_like(w)
    save = {round(t / DT): t for t in save_times}
    for k in range(1, max(save) + 1):
        step(u, v, w, un, vn, wn, pco)
        u, un, v, vn, w, wn = un, u, vn, v, wn, w
        if k in save:
            t = save[k]
            for name, a in (("u", u), ("v", v), ("w", w)):
                if not np.isfinite(a).all() or a.min() < -1e-5 or a.max() > 1.00001:
                    raise RuntimeError(f"{name} left [0, 1] at t = {t} s")
            np.savez_compressed(out / f"kee_fields_t{int(t):03d}.npz", u=u, v=v, w=w, pco=pco)
            print(f"t = {t:.0f} s saved; v in [{v.min():.3f}, {v.max():.3f}]")


def render(v, destination):
    """Oxygen coverage to color, full bleed; returns the image width in micrometers.

    The whole field is scaled (same factor in x and y), rotated by ROT_DEG, and a CANVAS-sized
    window centered on the CROP_ROWS x CROP_COLS region is cut out of the rotated field. The
    window must lie inside the simulated area, so no rotated corner or blank margin shows.
    """
    n = v.shape[0]
    r0, r1 = (int(f * n) for f in CROP_ROWS)
    c0, c1 = (int(f * n) for f in CROP_COLS)
    lo, hi = np.percentile(v[r0:r1, c0:c1], (0.5, 99.5))
    s = np.clip((v - lo) / max(hi - lo, 1e-12), 0, 1)
    px_per_cell = FIELD_PX / (c1 - c0)                 # same scale as the earlier square crop
    big = round(n * px_per_cell)
    sim = Image.fromarray(s.astype(np.float32)).resize((big, big), Image.Resampling.BICUBIC)
    sim = sim.rotate(ROT_DEG, resample=Image.Resampling.BICUBIC, expand=False, fillcolor=-1.0)
    # Center of the chosen region, rotated the way PIL rotates (counterclockwise about center).
    cx, cy = (c0 + c1) / 2 * px_per_cell, (r0 + r1) / 2 * px_per_cell
    th, mid = np.deg2rad(ROT_DEG), big / 2
    x = mid + np.cos(th) * (cx - mid) + np.sin(th) * (cy - mid)
    y = mid - np.sin(th) * (cx - mid) + np.cos(th) * (cy - mid)
    # Among all window positions that lie fully inside the rotated field, take the one whose
    # center is nearest to the chosen region's center (summed-area table over the valid mask).
    a = np.asarray(sim, dtype=float)
    invalid = np.pad((a < -0.5).astype(np.int64), ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    W, H = CANVAS
    if W > big or H > big:
        raise RuntimeError("canvas larger than the rendered field")
    tops, lefts = np.mgrid[0:big - H + 1:4, 0:big - W + 1:4]
    bad = (invalid[tops + H, lefts + W] - invalid[tops, lefts + W]
           - invalid[tops + H, lefts] + invalid[tops, lefts])
    if not (bad == 0).any():
        raise RuntimeError("no window fits inside the rotated field; reduce CANVAS or ROT_DEG")
    d2 = np.where(bad == 0, (lefts + W / 2 - x) ** 2 + (tops + H / 2 - y) ** 2, np.inf)
    k = np.unravel_index(np.argmin(d2), d2.shape)
    top, left = int(tops[k]), int(lefts[k])
    s = a[top:top + H, left:left + W]

    levels = np.array([0.00, 0.14, 0.28, 0.42, 0.56, 0.68, 0.78, 0.87, 0.94, 1.00])
    colors = np.array([[109, 82, 47], [134, 108, 62], [161, 133, 81], [195, 160, 87],
                       [248, 204, 127], [232, 183, 108], [233, 150, 97], [220, 114, 78],
                       [201, 76, 67], [174, 46, 65]], dtype=float) / 255.0
    rgb = np.stack([np.interp(s, levels, colors[:, c]) for c in range(3)], axis=-1)
    mask = s >= 0.235                      # low oxygen coverage stays paper white
    rgb[~mask] = 1.0
    dist = distance_transform_edt(mask)
    edge = mask & (dist <= 7.0)
    rim = np.array([77, 61, 35], dtype=float) / 255.0
    blend = np.clip(dist / 7.0, 0, 1)[..., None]
    rgb = np.where(edge[..., None], rim * (1 - blend) + rgb * blend, rgb)
    im = Image.fromarray(np.uint8(np.clip(rgb, 0, 1) * 255))
    im = im.filter(ImageFilter.UnsharpMask(radius=0.7, percent=90, threshold=3))
    im.save(destination, dpi=(300, 300))
    return CANVAS[0] / px_per_cell * DX


def render_all(out=None):
    out = OUT if out is None else Path(out)
    for t in SAVE_TIMES:
        f = out / f"kee_fields_t{int(t):03d}.npz"
        width = render(np.load(f)["v"], out / f"kee_cover_oxygen_t{int(t):03d}.png")
        print(f"t = {t:.0f} s rendered; image width = {width:.0f} um")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--render", action="store_true", help="render only, from saved fields")
    p.add_argument("--out", help="output folder (default: output)")
    p.add_argument("--pco-map", help=".npy file with the CO pressure at every grid point")
    a = p.parse_args()
    if not a.render:
        simulate(a.out, None if a.pco_map is None else np.load(a.pco_map))
    render_all(a.out)
