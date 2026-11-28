"""Cover of the textbook, letter size: art from the KEE run plus the editor's typography.

Written by Claude (Opus 5.5, Anthropic), 2026-11-14. Needs the saved fields of kee_cover.py
(run that first) and the Aptos fonts (Aptos Black, Aptos Display Bold; free from Microsoft).
Run:  python make_cover.py      -> output/cover_art.png, then build cover.tex with LuaLaTeX.

Composition. The editor-in-chief's draft (PChemBookCover.pptx, slide 2) uses the 80 s frame
of this run from an earlier preview rendering: the 156 x 156 cell crop (rows 19-174, columns
65-220 of the 241 x 241 grid) scaled to a 1900-pixel square, rotated by 14 degrees about its
center, 50 pixels cut from each side and placed 410 pixels down a 1800 x 2400 canvas. The
slide shows canvas rows 436-2400 between 1.6 and 82.3 percent of the cover's height. Here the
same rows fill the page from 0.17 in to 9.0 in (1.5 and 81.8 percent of 11 in), so the
pattern sits where it sits on the slide; the letter page is relatively wider than the slide's
cover, so the art also shows a little more of the field at both sides. The field is sampled
at 300 dpi by bicubic interpolation of the computed field; nothing is painted in.
"""

import glob
import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import distance_transform_edt, map_coordinates

HERE = Path(__file__).resolve().parent
import sys
sys.path.insert(0, str(HERE))
import kee_cover as kc  # noqa: E402
T_SNAP = 80
DPI = 300
PAGE_W_IN = 8.5
ART_TOP_IN = 0.17           # as on the slide: 1.6 percent of the height from the top
ART_BOTTOM_IN = 9.0         # ends above the two text lines, as on the slide
OLD_Y0, OLD_Y1 = 435.8, 2400.0    # canvas rows shown on the slide
OLD_XC = (142.2 + 1657.3) / 2     # center of the canvas columns shown on the slide
FADE_IN = 0.0               # no fade: the slide's art ends in a straight cut
ZOOM = 1.12 * 1.06          # pattern 12 then 6 percent larger, lower and right edges kept
OLD_K = 1900 / 156          # pixels per grid cell in the earlier rendering
# Natural lower edge (editor's request, 2026-11-14): a second run on a rectangular domain that
# is exactly the art (page-aligned, 4 um cells, no-flux edges), started from the first run's
# initial state sampled through the same page mapping. The waves then end at the bottom of the
# simulated surface, at right angles to it, instead of being cut there by the picture's edge.
PORTRAIT = kc.OUT / "portrait"
PORTRAIT_TIMES = (60.0, 70.0, 80.0, 90.0, 100.0)
# Second try (editor: the rectangle still ends in a straight cut): the first run's grid, with
# the CO pressure raised below a horizontal line near the art's bottom; see edge_run().
EDGE = kc.OUT / "edge"
EDGE_TIMES = (70.0, 75.0, 80.0, 85.0, 90.0)
EDGE_Y_IN = 8.35            # the line, in inches from the top of the page
EDGE_WIDTH_IN = 0.15        # width of the rise
EDGE_RISE = 0.35            # relative rise of the CO pressure far below the line
SOURCE = EDGE               # which run the cover uses
OUT_ART = kc.OUT / "cover_art.png"
OLD_MARGIN, OLD_PASTE_Y, OLD_SIDE = 50, 410, 1900


def old_canvas_to_cells(X, Y, r0, c0):
    """Map pixel centers of the earlier canvas to (row, column) grid coordinates."""
    xp, yp = X + OLD_MARGIN, Y - OLD_PASTE_Y          # pixel in the rotated square
    c = OLD_SIDE / 2
    a = np.deg2rad(kc.ROT_DEG)
    # Inverse of PIL's rotate(+angle): the source pixel of output pixel (xp, yp)
    xs = c + np.cos(a) * (xp - c) - np.sin(a) * (yp - c)
    ys = c + np.sin(a) * (xp - c) + np.cos(a) * (yp - c)
    col = c0 + (xs + 0.5) / OLD_K - 0.5
    row = r0 + (ys + 0.5) / OLD_K - 0.5
    return row, col


def colorize(s, px_per_cell):
    """The cover palette; rim width and sharpening scale with the pixel size."""
    levels = np.array([0.00, 0.14, 0.28, 0.42, 0.56, 0.68, 0.78, 0.87, 0.94, 1.00])
    colors = np.array([[109, 82, 47], [134, 108, 62], [161, 133, 81], [195, 160, 87],
                       [248, 204, 127], [232, 183, 108], [233, 150, 97], [220, 114, 78],
                       [201, 76, 67], [174, 46, 65]], dtype=float) / 255.0
    rgb = np.stack([np.interp(s, levels, colors[:, c]) for c in range(3)], axis=-1)
    mask = s >= 0.235
    rgb[~mask] = 1.0
    rim_px = 7.0 * px_per_cell / OLD_K
    dist = distance_transform_edt(mask)
    edge = mask & (dist <= rim_px)
    rim = np.array([77, 61, 35], dtype=float) / 255.0
    blend = np.clip(dist / rim_px, 0, 1)[..., None]
    rgb = np.where(edge[..., None], rim * (1 - blend) + rgb * blend, rgb)
    im = Image.fromarray(np.uint8(np.clip(rgb, 0, 1) * 255))
    return im.filter(ImageFilter.UnsharpMask(radius=0.7 * px_per_cell / OLD_K, percent=90,
                                             threshold=3))


def _frame():
    """Constants of the page <-> earlier-canvas mapping."""
    n = kc.N
    r0 = int(kc.CROP_ROWS[0] * n)
    c0 = int(kc.CROP_COLS[0] * n)
    W = round(PAGE_W_IN * DPI)
    H = round((ART_BOTTOM_IN - ART_TOP_IN) * DPI)
    scale = (OLD_Y1 - OLD_Y0) / H                       # canvas pixels per output pixel
    # Zoom about the art's lower right corner, which stays where it was (editor's request).
    x_right = OLD_XC + (W / 2) * scale
    y_bottom = OLD_Y1 - 0.5
    return r0, c0, W, H, scale / ZOOM, x_right, y_bottom


def page_to_cells(x_in, y_in):
    """Grid (row, column) at page position (inches from the left and top edges)."""
    r0, c0, W, H, scale, x_right, y_bottom = _frame()
    X = x_right - (W - x_in * DPI) * scale
    Y = y_bottom - (H - (y_in - ART_TOP_IN) * DPI) * scale
    return old_canvas_to_cells(X, Y, r0, c0)


def cells_to_page(row, col):
    """Page position (inches) of grid (row, column); the inverse of page_to_cells."""
    r0, c0, W, H, scale, x_right, y_bottom = _frame()
    xs = (col - c0 + 0.5) * OLD_K - 0.5
    ys = (row - r0 + 0.5) * OLD_K - 0.5
    c = OLD_SIDE / 2
    a = np.deg2rad(kc.ROT_DEG)
    xp = c + np.cos(a) * (xs - c) + np.sin(a) * (ys - c)
    yp = c - np.sin(a) * (xs - c) + np.cos(a) * (ys - c)
    X, Y = xp - OLD_MARGIN, yp + OLD_PASTE_Y
    x_in = (W - (x_right - X) / scale) / DPI
    y_in = ART_TOP_IN + (H - (y_bottom - Y) / scale) / DPI
    return x_in, y_in


def cell_in():
    """Size of one 4 um grid cell on the page, in inches, at the cover's zoom."""
    _, _, _, _, scale, _, _ = _frame()
    return OLD_K / scale / DPI                       # output pixels per cell / dpi


def color_limits():
    """Oxygen coverage mapped to the ends of the palette: the 0.5 and 99.5 percentiles of the
    uniform run's 80 s frame over the original crop (kept fixed for every run)."""
    v = np.load(kc.OUT / f"kee_fields_t{T_SNAP:03d}.npz")["v"]
    n = v.shape[0]
    r0, r1 = (int(f * n) for f in kc.CROP_ROWS)
    c0, c1 = (int(f * n) for f in kc.CROP_COLS)
    return np.percentile(v[r0:r1, c0:c1], (0.5, 99.5))


def portrait_run():
    """Simulate on the art's own rectangle, from the first run's initial state."""
    h = cell_in()
    nc = round(PAGE_W_IN / h)
    nr = round((ART_BOTTOM_IN - ART_TOP_IN) / h)
    rows, cols = np.mgrid[0:nr, 0:nc].astype(float)
    r_orig, c_orig = page_to_cells((cols + 0.5) * h, ART_TOP_IN + (rows + 0.5) * h)
    start = kc.initial_state()
    init = [map_coordinates(a, [r_orig, c_orig], order=1, mode="nearest") for a in start]
    print(f"portrait domain {nr} x {nc} cells = {nr * kc.DX:.0f} x {nc * kc.DX:.0f} um")
    kc.simulate(PORTRAIT, init=init, save_times=PORTRAIT_TIMES)


def edge_run():
    """The first run again, on its own 241 x 241 grid, with one change: below a horizontal
    line on the page (EDGE_Y_IN) the CO pressure rises smoothly by up to EDGE_RISE. Where it is
    raised by more than about 5 percent the surface no longer oscillates and stays CO-covered,
    so the waves die out there by themselves and the art ends on bare surface."""
    rows, cols = np.mgrid[0:kc.N, 0:kc.N].astype(float)
    _, y_in = cells_to_page(rows, cols)
    pco = kc.PCO * (1 + EDGE_RISE / (1 + np.exp(-(y_in - EDGE_Y_IN) / EDGE_WIDTH_IN)))
    kc.simulate(EDGE, pco_map=pco, save_times=EDGE_TIMES)


def cover_art(t_snap=T_SNAP, destination=OUT_ART, source=None):
    """Render a run's oxygen coverage at t_snap onto the art area. source: EDGE (241 x 241
    grid, mapped as the first run) or PORTRAIT (the art's own rectangle)."""
    source = SOURCE if source is None else source
    v = np.load(source / f"kee_fields_t{int(t_snap):03d}.npz")["v"]
    lo, hi = color_limits()
    s = np.clip((v - lo) / max(hi - lo, 1e-12), 0, 1)
    _, _, W, H, scale, _, _ = _frame()
    j, i = np.meshgrid(np.arange(W), np.arange(H))
    if source == PORTRAIT:
        h = cell_in()
        row = (i + 0.5) / DPI / h - 0.5
        col = (j + 0.5) / DPI / h - 0.5
    else:
        row, col = page_to_cells((j + 0.5) / DPI, ART_TOP_IN + (i + 0.5) / DPI)
    field = map_coordinates(s, [row, col], order=3, mode="nearest")
    px_per_cell = OLD_K / scale
    art = colorize(np.clip(field, 0, 1), px_per_cell)
    # Soft top and bottom edges: the art fades to the white page over FADE_IN, a layout
    # treatment that replaces a hard cut through the pattern (no structure is added).
    if FADE_IN > 0:
        y = (np.arange(H) + 0.5) / DPI
        ramp = np.clip(np.minimum(y, (H / DPI) - y) / FADE_IN, 0, 1)
        ramp = (ramp * ramp * (3 - 2 * ramp))[:, None, None]      # smoothstep
        a = np.asarray(art, dtype=float) / 255.0
        art = Image.fromarray(np.uint8(np.clip(1 - (1 - a) * ramp, 0, 1) * 255))
    art.save(destination, dpi=(DPI, DPI))
    width_um = W / px_per_cell * kc.DX
    print(f"t = {t_snap:.0f} s: cover art {W} x {H} px at {DPI} dpi; field width "
          f"{width_um:.0f} um, height {H / px_per_cell * kc.DX:.0f} um")
    return width_um


def check_against_earlier():
    """Rebuild the earlier PIL rendering's field and compare it with this mapping."""
    v = np.load(kc.OUT / f"kee_fields_t{T_SNAP:03d}.npz")["v"]
    n = v.shape[0]
    r0, r1 = (int(f * n) for f in kc.CROP_ROWS)
    c0, c1 = (int(f * n) for f in kc.CROP_COLS)
    lo, hi = np.percentile(v[r0:r1, c0:c1], (0.5, 99.5))
    crop = np.clip((v[r0:r1, c0:c1] - lo) / max(hi - lo, 1e-12), 0, 1)
    sim = Image.fromarray(crop.astype(np.float32)).resize((OLD_SIDE, OLD_SIDE),
                                                          Image.Resampling.BICUBIC)
    sim = np.asarray(sim.rotate(kc.ROT_DEG, resample=Image.Resampling.BICUBIC,
                                expand=False, fillcolor=-1.0), dtype=float)
    Y, X = np.mgrid[600:2000:7, 200:1600:7].astype(float)
    old = sim[(Y - OLD_PASTE_Y).astype(int), (X + OLD_MARGIN).astype(int)]
    row, col = old_canvas_to_cells(X, Y, r0, c0)
    s = np.clip((v - lo) / max(hi - lo, 1e-12), 0, 1)
    new = map_coordinates(s, [row, col], order=3, mode="nearest")
    ok = old > -0.5
    r = np.corrcoef(old[ok], new[ok])[0, 1]
    print(f"check against the earlier rendering: correlation {r:.4f} over {ok.sum()} points")
    if r < 0.98:
        raise RuntimeError("mapping does not reproduce the earlier composition")


def find_font(full_name):
    """Path of an installed or Office cloud font by its full name."""
    from fontTools.ttLib import TTFont
    dirs = [os.path.expandvars(r"%WINDIR%\Fonts"),
            os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\Fonts"),
            os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\FontCache\4\CloudFonts\*")]
    for d in dirs:
        for f in glob.glob(os.path.join(d, "*.tt[fc]")):
            try:
                if TTFont(f, lazy=True, fontNumber=0)["name"].getDebugName(4) == full_name:
                    return Path(f)
            except Exception:
                continue
    raise FileNotFoundError(f"font '{full_name}' not found; install Aptos from Microsoft")


def write_font_paths():
    lines = ["% Generated by make_cover.py: art placement and font files on this machine",
             r"\newcommand{\ArtTop}{%.3fin}" % ART_TOP_IN,
             r"\newcommand{\ArtHeight}{%.3fin}" % (ART_BOTTOM_IN - ART_TOP_IN)]
    for cs, name in (("coverTitleFont", "Aptos Black"), ("coverLineFont", "Aptos Display Bold")):
        p = find_font(name)
        lines.append(r"\newfontfamily\%s{%s}[Path=%s/, LetterSpace=0]" % (
            cs, p.name, p.parent.as_posix()))
    (HERE / "cover_fonts.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("font paths written to cover_fonts.tex")


def check_round_trip():
    x, y = np.meshgrid(np.linspace(0.2, 8.3, 9), np.linspace(0.5, 8.9, 9))
    xr, yr = cells_to_page(*page_to_cells(x, y))
    err = max(np.abs(xr - x).max(), np.abs(yr - y).max())
    print(f"page -> grid -> page round trip: largest error {err:.2e} in")
    if err > 1e-6:
        raise RuntimeError("cells_to_page is not the inverse of page_to_cells")


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="cover art and layout files")
    p.add_argument("--run", action="store_true",
                   help="simulate on the art's rectangle first (output/portrait)")
    p.add_argument("--candidates", action="store_true",
                   help="also render every saved time of the portrait run for comparison")
    args = p.parse_args()
    check_round_trip()
    check_against_earlier()
    if args.run:
        edge_run() if SOURCE == EDGE else portrait_run()
    if args.candidates:
        for t in (EDGE_TIMES if SOURCE == EDGE else PORTRAIT_TIMES):
            cover_art(t, SOURCE / f"cover_art_t{int(t):03d}.png")
    cover_art()
    write_font_paths()
