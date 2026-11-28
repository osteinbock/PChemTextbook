"""Seeded spiral for the book cover: KEE model, excitable surface, one spiral grown from a
broken wave on a resting (CO-covered, white) surface, so the pattern ends in its own curved
outer front on every side.

Written by Claude (Opus 5.5, Anthropic), 2026-11-14, for Oliver Steinbock's cover. Not yet run
by its author (weekly usage limit); every step prints a check, and the knobs are at the top.
Needs numpy, scipy, Pillow. Plain numpy, no numba; about 5-15 s per 10 s of model time.

Output (folder seeded_out/):
  fields_tNNN.npz      u, v, w every SAVE_EVERY seconds
  contact_sheet.png    thumbnails of all saved frames, time in the corner
  cover_art_tNNN.png   full-size art (2550 x 2649 px, 300 dpi = 8.5 x 8.83 in) for RENDER_TIMES
The full-size art drops into cover.tex as output/cover_art.png (same size and palette as the
approved cover).

Model: Krischer-Eiswirth-Ertl, turbulent-regime form (Bodega, Alonso, Rotermund,
arXiv:0902.3162): u = CO coverage, v = O coverage, w = 1x1 fraction of the Pt(110) surface.
Same rate constants and O2 pressure as the first cover run; the CO pressure is raised by
PCO_FACTOR so that the surface rests in a CO-covered state that is excitable (a large enough
oxygen pulse runs across it as a wave and the surface returns to rest).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.integrate import solve_ivp
from scipy.ndimage import distance_transform_edt, map_coordinates

# ---------------------------------------------------------------- knobs
PCO_FACTOR = 1.04       # >1: excitable rest state. Try 1.02-1.08 if the checks below complain
T_END = 40.0            # model seconds
SAVE_EVERY = 1.0        # seconds between saved frames
RENDER_TIMES = ()       # e.g. (18.0, 22.0): full-size art for these times after a first look
CORE_ROW, CORE_COL = 85, 84   # spiral core (grid cells; 136 rows x 131 columns, 4 um each)
SEED_LENGTH = 30        # cells of the broken wave, from the core to the right
OUT = Path("seeded_out")

# ---------------------------------------------------------------- model (as the first run)
NR, NC = 136, 131       # the art rectangle: 544 x 524 um
DX = 4.0                # um
DT = 0.002              # s
TEMP = 543.5            # K
PO2 = 1.10e-4           # mbar
PCO = 4.46e-5 * PCO_FACTOR
R = 1.98720425864083e-3  # kcal/(mol K)
K1 = 3.14e5
K2 = 2.0e16 * np.exp(-38.0 / (R * TEMP))
K3 = 3.0e6 * np.exp(-10.0 / (R * TEMP))
K4 = 5.86e5
K5 = 1056.1 * np.exp(-7.0 / (R * TEMP))
D = 3.56e6 * np.exp(-12.3 / (R * TEMP))       # um^2/s
SCO, SO11, SO12 = 1.0, 0.6, 0.4
U0, DU = 0.35, 0.05

# ---------------------------------------------------------------- rendering (approved cover)
W_PX, H_PX = 2550, 2649                 # 8.5 x 8.83 in at 300 dpi
PX_PER_CELL = W_PX / NC                 # 19.47
OLD_K = 1900 / 156                      # pixels per cell of the earlier rendering (rim scale)
V_LO, V_HI = 0.05388345, 0.16425811     # oxygen coverage at the palette's ends (first run)


def rates(u, v, w):
    vac = np.clip(1.0 - u - v, 0.0, None)
    fu = K1 * SCO * PCO * (1.0 - u ** 3) - K2 * u - K3 * u * v
    fv = K4 * PO2 * (SO11 * w + SO12 * (1.0 - w)) * vac ** 2 - K3 * u * v
    fw = K5 * (1.0 / (1.0 + np.exp((U0 - u) / DU)) - w)
    return fu, fv, fw


def local(_, z):
    return rates(*z)


def rest_state():
    sol = solve_ivp(local, (0, 300), (0.6, 0.03, 0.6), method="BDF", rtol=1e-9, atol=1e-11)
    tail = sol.t > 250
    spread = sol.y[:, tail].max(axis=1) - sol.y[:, tail].min(axis=1)
    rest = sol.y[:, -1]
    print(f"rest state u={rest[0]:.4f} v={rest[1]:.4f} w={rest[2]:.4f}; "
          f"late spread {spread.max():.2e}")
    if spread.max() > 1e-4:
        raise SystemExit("the surface still oscillates: raise PCO_FACTOR")
    v_white = V_LO + 0.235 * (V_HI - V_LO)
    if rest[1] > v_white:
        print("warning: the rest state would not render white")
    return rest


def excursion(rest):
    """Local response to an oxygen kick; returns times and states of the excursion."""
    kick = (max(rest[0] - 0.35, 0.05), rest[1] + 0.15, rest[2])
    sol = solve_ivp(local, (0, 30), kick, method="BDF", rtol=1e-9, atol=1e-11,
                    dense_output=True, max_step=0.01)
    vmax = sol.y[1].max()
    back = np.abs(sol.y[:, -1] - rest).max()
    print(f"kick: v peaks at {vmax:.3f}, back to rest within {back:.1e} after 30 s")
    if vmax < 0.10:
        raise SystemExit("no excursion: the surface is not excitable; lower PCO_FACTOR")
    # duration of the excited part: until v falls back near rest
    t = np.linspace(0, 30, 3001)
    vv = sol.sol(t)[1]
    above = np.where(vv > rest[1] + 0.02)[0]
    t_exc = t[above[-1]] if len(above) else 5.0
    print(f"excited for about {t_exc:.1f} s")
    return sol, t_exc


def initial_state(rest, sol, t_exc):
    """Rest everywhere, plus a broken wave: a band from the core to the right whose profile
    follows the local excursion (front at the top edge, refractory tail below it)."""
    u = np.full((NR, NC), rest[0])
    v = np.full((NR, NC), rest[1])
    w = np.full((NR, NC), rest[2])
    tail = 24                                    # cells from front to the end of the tail
    for k in range(tail):
        tau = t_exc * (k + 0.5) / tail           # time since excitation at this depth
        s = sol.sol(tau)
        r = CORE_ROW + k
        if r >= NR:
            break
        c0, c1 = CORE_COL, min(NC, CORE_COL + SEED_LENGTH)
        u[r, c0:c1], v[r, c0:c1], w[r, c0:c1] = s
    return u, v, w


def lap(a):
    p = np.pad(a, 1, mode="edge")                # no-flux edges
    return (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:] - 4.0 * a) / DX ** 2


def colorize(s):
    levels = np.array([0.00, 0.14, 0.28, 0.42, 0.56, 0.68, 0.78, 0.87, 0.94, 1.00])
    colors = np.array([[109, 82, 47], [134, 108, 62], [161, 133, 81], [195, 160, 87],
                       [248, 204, 127], [232, 183, 108], [233, 150, 97], [220, 114, 78],
                       [201, 76, 67], [174, 46, 65]], dtype=float) / 255.0
    rgb = np.stack([np.interp(s, levels, colors[:, c]) for c in range(3)], axis=-1)
    mask = s >= 0.235
    rgb[~mask] = 1.0
    rim_px = 7.0 * PX_PER_CELL / OLD_K
    dist = distance_transform_edt(mask)
    edge = mask & (dist <= rim_px)
    rim = np.array([77, 61, 35], dtype=float) / 255.0
    blend = np.clip(dist / rim_px, 0, 1)[..., None]
    rgb = np.where(edge[..., None], rim * (1 - blend) + rgb * blend, rgb)
    im = Image.fromarray(np.uint8(np.clip(rgb, 0, 1) * 255))
    return im.filter(ImageFilter.UnsharpMask(radius=0.7 * PX_PER_CELL / OLD_K, percent=90,
                                             threshold=3))


def render(v, width, height):
    s = np.clip((v - V_LO) / (V_HI - V_LO), 0, 1)
    j, i = np.meshgrid(np.arange(width), np.arange(height))
    k = W_PX / width                              # full-size pixels per output pixel
    row = ((i + 0.5) * k) / PX_PER_CELL - 0.5
    col = ((j + 0.5) * k) / PX_PER_CELL - 0.5
    return colorize(np.clip(map_coordinates(s, [row, col], order=3, mode="nearest"), 0, 1))


def main():
    OUT.mkdir(exist_ok=True)
    print(f"k2={K2:.3g} k3={K3:.3g} k5={K5:.3g} 1/s, D={D:.3g} um^2/s, "
          f"diffusion number {D * DT / DX ** 2:.4f}")
    rest = rest_state()
    sol, t_exc = excursion(rest)
    u, v, w = initial_state(rest, sol, t_exc)
    every = round(SAVE_EVERY / DT)
    thumbs = []
    for k in range(round(T_END / DT) + 1):
        if k % every == 0:
            t = k * DT
            np.savez_compressed(OUT / f"fields_t{int(round(t)):03d}.npz", u=u, v=v, w=w)
            thumbs.append((t, render(v, 170, 177)))
            print(f"t = {t:5.1f} s  v in [{v.min():.3f}, {v.max():.3f}]  "
                  f"area above white {(v > V_LO + 0.235 * (V_HI - V_LO)).mean():.0%}")
        fu, fv, fw = rates(u, v, w)
        u = u + DT * (fu + D * lap(u))
        v = v + DT * fv
        w = w + DT * fw
        if not np.isfinite(u).all():
            raise SystemExit("blew up; check the parameters")
    cols = 8
    sheet = Image.new("RGB", (cols * 180, ((len(thumbs) + cols - 1) // cols) * 187), "gray")
    for n, (t, im) in enumerate(thumbs):
        x, y = (n % cols) * 180, (n // cols) * 187
        sheet.paste(im, (x, y))
        ImageDraw.Draw(sheet).text((x + 4, y + 2), f"{t:.0f} s", fill=(0, 0, 0))
    sheet.save(OUT / "contact_sheet.png")
    print("contact sheet saved")
    for t in RENDER_TIMES:
        f = np.load(OUT / f"fields_t{int(round(t)):03d}.npz")
        render(f["v"], W_PX, H_PX).save(OUT / f"cover_art_t{int(round(t)):03d}.png",
                                         dpi=(300, 300))
        print(f"full-size art for t = {t:.0f} s saved")


if __name__ == "__main__":
    main()
