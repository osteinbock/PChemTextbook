"""Section 11.3 Oscillating reactions: every number, both figures and their data.

Writes compute/out/ch11_03.tex (values for the text, the worked example, the In practice box,
practice items, challenges, solutions, alt text and long descriptions) and
figures/ch11_03_cycles.{pdf,svg,csv}, figures/ch11_03_euler.{pdf,svg,csv}.

Registry values used (registry/data.json, kinetics.BZ_reaction):
  recipe_steinbock_dish (version 2, OS [064]): initial concentrations of the ferroin recipe of
    the Petri-dish photograph (H2SO4, NaBrO3, NaBr, malonic acid, ferroin), 4 mL, 5 cm dish.
    (Version 1 used recipe_songsaeng, a cerium-and-ferroin vial; it is no longer printed.)
Editor, 2026-11-13: bromate ratio from kR2/kR5; Euler table rates from the printed row values;
  Lotka-Volterra practice terms to four decimals; phase-plane practice values (s113-pp-*);
  Figure 1 data table with the curve name first.
  period_stirred_songsaeng (1.143 min) and period_unstirred_songsaeng (0.894 min).
  fkn_rate_constants_field: forward constants of R2 (3e6 M-2 s-1) and R5 (42 M-2 s-1) only.
    Flag N1: no R4 constant and no Oregonator rate constant is printed or used.
    Flag N4: these are the revised constants (Tyson 1985; Field and Forsterling 1986, as cited
    by Field 2007), not the 1972 or 1974 values; the text gives no attribution.
  oregonator_parameters_field: not used for numbers (the text names the model only).

Model parameters chosen here (not measured; registry: nothing stored):
  Lotka-Volterra: k1 = k2 = k3 = 1 and [A] = 1 in scaled units; three starting points on the
    line [Y] = 1. Cycles are drawn as level curves of the conserved quantity
    V = k2[X] - k3 ln[X] + k2[Y] - k1[A] ln[Y], not by integration.
  Brusselator: [A] = 1, [B] = 3 (beyond the threshold 1 + [A]^2 = 2) and [B] = 1.5 (below it),
    scaled units (all rate constants 1). Euler step 0.01, checked against step 0.005 and against
    scipy's solve_ivp (DOP853, rtol 1e-11, atol 1e-12).
Critical bromide: [Br-]crit = kR5[BrO3-]/kR2; kR2 = 3e6 has one significant figure, so the
  results are printed to one figure. Version 2 (D24, formatting.md section 7): the ratios that
  use [Br-]crit are computed from its unrounded value and rounded once, at display.
"""
import csv
import math
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLDB = "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch11_03")
BZ = DATA["kinetics"]["BZ_reaction"]


def sci(x, n=1):
    """Mantissa and exponent strings of x in scientific notation, mantissa to n figures."""
    e = math.floor(math.log10(abs(x)))
    ms = sig(x / 10 ** e, n)
    if float(ms) >= 10:
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


def sci_float(ms, es):
    return float(ms) * 10 ** int(es)


# ---------------------------------------------------------------------------------------
# 1. The BZ recipe, the periods and the rate constants
# ---------------------------------------------------------------------------------------
# Version 2 (OS [064], [082], [065], [066]/D37; 2026-11-21): the recipe of the section is the
# ferroin recipe of the Petri-dish photograph (recipe_steinbock_dish: sulfuric acid, sodium
# bromate, sodium bromide, malonic acid, ferroin; 4 mL in a 5 cm dish). Its bromate and bromide
# enter Example 11.3, the misconception box and the practice items; all of its values are written
# for the caption of the photograph (s113-dish-*), which the images agent places. The periods of
# the Songsaeng vial (one recipe, cerium and ferroin) are kept only for the practice item that
# counts oscillations; the In practice box and the measured periods in the text are gone.
dish = BZ["recipe_steinbock_dish"]["value"]
val.add("s113-dish-h2so4", sig(dish["H2SO4"], 2))           # 0.35 mol L-1
val.add("s113-dish-bro3", sig(dish["NaBrO3"], 2))           # 0.35 mol L-1
val.add("s113-dish-br", sig(dish["NaBr"] * 1000, 2))        # 88 mmol L-1
val.add("s113-dish-ma", sig(dish["CH2(COOH)2"], 2))         # 0.14 mol L-1
val.add("s113-dish-ferroin", sig(dish["ferroin"] * 1000, 3))   # 1.04 mmol L-1
val.add("s113-dish-vol", f"{dish['volume_mL']:.0f}")        # 4 mL
val.add("s113-dish-diam", f"{dish['dish_diameter_cm']:.0f}")   # 5 cm
bro3_M = dish["NaBrO3"]                         # mol L-1 (two figures)
br_M = dish["NaBr"]                             # mol L-1 (88 mmol L-1, two figures)
val.add("s113-bro3-M", sig(bro3_M, 2))          # 0.35, printed as mol L-1
val.add("s113-br", sig(br_M * 1000, 2))         # 88, printed as mmol L-1
val.add("s113-br-M", f"{br_M:.3f}")             # 0.088 mol L-1

P_st = BZ["period_stirred_songsaeng"]["value"]       # min
P_un = BZ["period_unstirred_songsaeng"]["value"]
val.add("s113-per-st-min", f"{P_st:.3f}")
val.add("s113-per-un-min", f"{P_un:.3f}")

fkn = {r["step"]: r for r in BZ["fkn_rate_constants_field"]["value"]}
kR2, kR5 = fkn["R2"]["kf"], fkn["R5"]["kf"]
assert fkn["R2"]["kf_unit"] == "M-2 s-1" and fkn["R5"]["kf_unit"] == "M-2 s-1"
kR2_m, kR2_e = sci(kR2, 1)                     # 3, 6
val.add("s113-kr2-m", kR2_m)
val.add("s113-kr2-e", kR2_e)
val.add("s113-kr5", f"{kR5:.0f}")              # 42
kR2p = sci_float(kR2_m, kR2_e)
assert kR2p == kR2                              # the printed constant is the registry value


def crit_full(bromate):
    """[Br-]crit in mol L-1, unrounded (formatting.md section 7, D24: round once, at display)."""
    return kR5 * bromate / kR2


def crit(bromate):
    """[Br-]crit in mol L-1, mantissa and exponent to the one significant figure of kR2."""
    return sci(crit_full(bromate), 1)


crit_x = crit_full(bro3_M)                      # 4.9e-6 mol L-1
c_m, c_e = crit(bro3_M)                         # 5e-6
val.add("s113-crit-m", c_m)
val.add("s113-crit-e", c_e)
val.add("s113-crit-umol", sig(crit_x * 1e6, 1))            # 5 umol L-1
num = kR5 * bro3_M
val.add("s113-ex-num", sig(num, 2))                          # kR5[BrO3-] = 15 L mol-1 s-1
# how far bromide must fall: added bromide over [Br-]crit, from unrounded values (D24)
r_br = br_M / crit_x
r_br_m, r_br_e = sci(r_br, 1)
val.add("s113-ratio-br-m", r_br_m)             # 2
val.add("s113-ratio-br-e", r_br_e)             # 4
# bromate over [Br-]crit (misconception box), from unrounded values (D24)
r_bro3 = bro3_M / crit_x
r_bro3_m, r_bro3_e = sci(r_bro3, 1)
val.add("s113-ratio-bro3-m", r_bro3_m)         # 7
val.add("s113-ratio-bro3-e", r_bro3_e)         # 4
# Your turn: half the bromate
half = bro3_M / 2
h_m, h_e = crit(half)
val.add("s113-yt-crit-m", h_m)
val.add("s113-yt-crit-e", h_e)
print("crit", crit_x, "half", crit_full(half), "ratios", r_br, r_bro3)

# ---------------------------------------------------------------------------------------
# 2. Lotka-Volterra model (scaled units, all constants 1): closed cycles as level curves
# ---------------------------------------------------------------------------------------
LV_K1, LV_K2, LV_K3, LV_A = 1.0, 1.0, 1.0, 1.0


def lv_V(x, y, k1=LV_K1, k2=LV_K2, k3=LV_K3, a=LV_A):
    return k2 * x - k3 * math.log(x) + k2 * y - k1 * a * math.log(y)


def lv_rhs(t, s, k1=LV_K1, k2=LV_K2, k3=LV_K3, a=LV_A):
    x, y = s
    return [k1 * a * x - k2 * x * y, k2 * x * y - k3 * y]


LV_SS = (LV_K3 / LV_K2, LV_K1 * LV_A / LV_K2)
LV_STARTS = (1.5, 2.2, 3.2)                     # [X] at [Y] = 1, chosen


def lv_curve(V0, n=241, ss=LV_SS, **kw):
    """Level curve V = V0 around the steady state, by bisection along rays (V is convex)."""
    pts = []
    for th in np.linspace(0, 2 * math.pi, n):
        c, s = math.cos(th), math.sin(th)
        lo, hi = 0.0, 1.0
        while True:                                  # grow hi until outside or at the axes
            x, y = ss[0] + hi * c, ss[1] + hi * s
            if x <= 0 or y <= 0 or lv_V(x, y, **kw) > V0:
                break
            hi *= 2
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            x, y = ss[0] + mid * c, ss[1] + mid * s
            if x <= 0 or y <= 0 or lv_V(x, y, **kw) > V0:
                hi = mid
            else:
                lo = mid
        pts.append((ss[0] + lo * c, ss[1] + lo * s))
    return np.array(pts)


lv_curves = [lv_curve(lv_V(x0, 1.0)) for x0 in LV_STARTS]


def lv_period(x0, y0=1.0, **kw):
    """Period from an accurate integration: time between upward crossings of y = y_ss at x > x_ss."""
    ssx = kw.get("k3", LV_K3) / kw.get("k2", LV_K2)

    def ev(t, s):
        return s[0] - ssx
    ev.direction = -1                                # x falls through x_ss (top of the cycle)
    sol = solve_ivp(lambda t, s: lv_rhs(t, s, **kw), (0, 60), [x0, y0], method="DOP853",
                    rtol=1e-11, atol=1e-12, events=ev)
    te = sol.t_events[0]
    return te[1] - te[0]


lv_per = [lv_period(x0) for x0 in LV_STARTS]
print("LV periods", lv_per)
val.add("s113-lv-k", f"{LV_K1:.0f}")            # k1 = k2 = k3 = 1, chosen
assert LV_K1 == LV_K2 == LV_K3
val.add("s113-lv-a", f"{LV_A:.0f}")
val.add("s113-lv-xss", f"{LV_SS[0]:.0f}")
val.add("s113-lv-yss", f"{LV_SS[1]:.0f}")
val.add("s113-lv-y0", "1")                       # all three starts lie on [Y] = 1
val.add("s113-lv-x1", f"{LV_STARTS[0]:.1f}")
val.add("s113-lv-x2", f"{LV_STARTS[1]:.1f}")
val.add("s113-lv-x3", f"{LV_STARTS[2]:.1f}")
val.add("s113-lv-per1", sig(lv_per[0], 2))
val.add("s113-lv-per3", sig(lv_per[2], 2))
val.add("s113-lv-2pi", sig(2 * math.pi, 2))
xmax3 = max(lv_curves[2][:, 0])
ymax3 = max(lv_curves[2][:, 1])
ymin1 = min(lv_curves[0][:, 1])
ymax1 = max(lv_curves[0][:, 1])
val.add("s113-lv-y1min", sig(ymin1, 2))
val.add("s113-lv-y1max", sig(ymax1, 2))
val.add("s113-lv-y3max", sig(ymax3, 2))

# ---------------------------------------------------------------------------------------
# 3. Brusselator (scaled units, all rate constants 1)
# ---------------------------------------------------------------------------------------
BA, BB, BB_LOW = 1.0, 3.0, 1.5
DT, DT2 = 0.01, 0.005
X0, Y0 = 1.0, 1.0
val.add("s113-bA", f"{BA:.0f}")
val.add("s113-bB", f"{BB:.0f}")
val.add("s113-bBlow", f"{BB_LOW:.1f}")
val.add("s113-bthr", f"{1 + BA ** 2:.0f}")
val.add("s113-bssY", f"{BB / BA:.0f}")
val.add("s113-bssYlow", f"{BB_LOW / BA:.1f}")
val.add("s113-x0", f"{X0:.0f}")
val.add("s113-y0", f"{Y0:.0f}")
val.add("s113-dt", f"{DT}")
val.add("s113-dt2", f"{DT2}")


def bru_rhs(t, s, A=BA, B=BB):
    x, y = s
    return [A - (B + 1) * x + x * x * y, B * x - x * x * y]


def bru_euler(x0, y0, dt, T, A=BA, B=BB):
    n = int(round(T / dt))
    X = np.empty(n + 1)
    Y = np.empty(n + 1)
    X[0], Y[0] = x0, y0
    for i in range(n):
        x, y = X[i], Y[i]
        X[i + 1] = x + dt * (A - (B + 1) * x + x * x * y)
        Y[i + 1] = y + dt * (B * x - x * x * y)
    return np.arange(n + 1) * dt, X, Y


def bru_accurate(x0, y0, T, A=BA, B=BB, dt=0.001):
    tt = np.linspace(0, T, int(round(T / dt)) + 1)
    s = solve_ivp(bru_rhs, (0, T), [x0, y0], args=(A, B), t_eval=tt, method="DOP853",
                  rtol=1e-11, atol=1e-12)
    return s.t, s.y[0], s.y[1]


def maxima(t, X, tmin):
    """Times and heights of the maxima of X after tmin (parabolic interpolation)."""
    out = []
    h = t[1] - t[0]
    for i in range(1, len(X) - 1):
        if t[i] > tmin and X[i] > X[i - 1] and X[i] >= X[i + 1]:
            y0, y1, y2 = X[i - 1], X[i], X[i + 1]
            den = y0 - 2 * y1 + y2
            d = 0.5 * (y0 - y2) / den
            out.append((t[i] + d * h, y1 - 0.25 * (y0 - y2) * d))
    return np.array(out)


T_LONG, T_SETTLE = 200.0, 100.0
runs = {"e1": bru_euler(X0, Y0, DT, T_LONG), "e2": bru_euler(X0, Y0, DT2, T_LONG),
        "acc": bru_accurate(X0, Y0, T_LONG)}
per, xmx = {}, {}
for k, (t, X, Y) in runs.items():
    m = maxima(t, X, T_SETTLE)
    per[k] = np.diff(m[:, 0]).mean()
    xmx[k] = m[:, 1].mean()
print("periods", per, "Xmax", xmx)
per_s = {k: sig(v, 4) for k, v in per.items()}
val.add("s113-per-e1", per_s["e1"])
val.add("s113-per-e2", per_s["e2"])
val.add("s113-per-acc", per_s["acc"])
pf = {k: float(v) for k, v in per_s.items()}          # percentages from the printed periods
val.add("s113-per-diff-pct", sig(100 * (pf["e1"] - pf["acc"]) / pf["acc"], 1))
val.add("s113-per-half-pct", sig(100 * (pf["e1"] - pf["e2"]) / pf["e2"], 1))
val.add("s113-xmax-e1", sig(xmx["e1"], 3))
val.add("s113-xmax-e2", sig(xmx["e2"], 3))
val.add("s113-xmax-acc", sig(xmx["acc"], 3))
val.add("s113-xmax-diff-pct", sig(100 * (xmx["e1"] - xmx["acc"]) / xmx["acc"], 1))
val.add("s113-steps-per", f"{per['e1'] / DT:.0f}")
val.add("s113-steps-per-round", sig(per["e1"] / DT, 1))
# range of the limit cycle (accurate, after settling)
t, X, Y = runs["acc"]
lc = t > T_SETTLE
LC = {"xmin": X[lc].min(), "xmax": X[lc].max(), "ymin": Y[lc].min(), "ymax": Y[lc].max()}
for k, v in LC.items():
    val.add(f"s113-lc-{k}", sig(v, 2))
# Practice item on reading the phase plane: direction of travel and where the spike of [X] lies
_ilc = np.where(lc)[0]
_i1 = int(_ilc[0] + np.searchsorted(t[lc] - t[lc][0], per["acc"]))
_xs, _ys = X[_ilc[0]:_i1], Y[_ilc[0]:_i1]
lc_area = 0.5 * np.sum(_xs * np.roll(_ys, -1) - np.roll(_xs, -1) * _ys)   # shoelace
assert lc_area < 0                              # negative signed area: run clockwise
_im = int(np.argmax(X[lc]))
Y_at_xmax = Y[lc][_im]
val.add("s113-pp-xmax", sig(X[lc][_im], 2))     # the spike: right end of the loop
val.add("s113-pp-yatxmax", sig(Y_at_xmax, 2))
_iy = int(np.argmax(Y[lc]))
val.add("s113-pp-ymax", sig(Y[lc][_iy], 2))     # top of the slow climb, at low [X]
val.add("s113-pp-xatymax", sig(X[lc][_iy], 2))
print("limit cycle area", lc_area, "xmax", X[lc][_im], Y[lc][_im], "ymax", Y[lc][_iy], X[lc][_iy])
# the spike: time per cycle with [X] above 2 (accurate run, settled), and Euler steps across it
SPIKE = 2.0
n_cyc = per["acc"]
frac_hi = np.mean(X[lc] > SPIKE)
spike = frac_hi * n_cyc
val.add("s113-spike-x", f"{SPIKE:.0f}")
val.add("s113-spike-dur", sig(spike, 1))
val.add("s113-spike-steps", sig(float(sig(spike, 1)) / DT, 1))
print("spike duration", spike)

# The first Euler steps (table): rates and values with the step DT from (X0, Y0)
t, X, Y = bru_euler(X0, Y0, DT, 4 * DT)
# The table steps with its own printed (four-decimal) values, so that each row's rates follow
# from the values printed in that row; the values agree with the unrounded Euler run.
xr, yr = X0, Y0
for n in range(5):
    assert f"{xr:.4f}" == f"{X[n]:.4f}" and f"{yr:.4f}" == f"{Y[n]:.4f}", n
    fx = float(f"{BA - (BB + 1) * xr + xr * xr * yr:.4f}")
    fy = float(f"{BB * xr - xr * xr * yr:.4f}")
    val.add(f"s113-eu-t{n}", f"{n * DT:.2f}")
    val.add(f"s113-eu-x{n}", f"{xr:.4f}")
    val.add(f"s113-eu-y{n}", f"{yr:.4f}")
    val.add(f"s113-eu-fx{n}", f"{fx:.4f}")
    val.add(f"s113-eu-fy{n}", f"{fy:.4f}")
    xr, yr = float(f"{xr + DT * fx:.4f}"), float(f"{yr + DT * fy:.4f}")
# exact (accurate) values at t = 4 DT, for the table's last row
ta, Xa, Ya = bru_accurate(X0, Y0, 4 * DT, dt=DT)
val.add("s113-eu-xacc4", f"{Xa[-1]:.4f}")
val.add("s113-eu-yacc4", f"{Ya[-1]:.4f}")
# printed step 1 from printed inputs: x1 = 1 + 0.01*(-2), y1 = 1 + 0.01*2
assert abs(X[1] - (X0 + DT * (BA - (BB + 1) * X0 + X0 * X0 * Y0))) < 1e-15
# the four terms of the rate of X at the start (worked in the text)
val.add("s113-eu-term-b1", f"{(BB + 1) * X0:.0f}")
val.add("s113-eu-term-x2y", f"{X0 * X0 * Y0:.0f}")
val.add("s113-eu-term-bx", f"{BB * X0:.0f}")
# the same first step in the text, without the table's four decimals (OS, 2026-11-24: "2" not "2.0000");
# the start values and rates are whole numbers, so nothing is lost
FX0, FY0 = BA - (BB + 1) * X0 + X0 * X0 * Y0, BB * X0 - X0 * X0 * Y0
assert FX0 == round(FX0) and FY0 == round(FY0)
val.add("s113-eu-fx0-txt", f"{FX0:.0f}")
val.add("s113-eu-fy0-txt", f"{FY0:.0f}")
val.add("s113-eu-x1-txt", f"{X0 + DT * FX0:.2f}")
val.add("s113-eu-y1-txt", f"{Y0 + DT * FY0:.2f}")
assert f"{X0 + DT * FX0:.4f}" == f"{X[1]:.4f}" and f"{Y0 + DT * FY0:.4f}" == f"{Y[1]:.4f}"

# below the threshold
runs_low = {"e1": bru_euler(X0, Y0, DT, T_LONG, B=BB_LOW)}
tl, Xl, Yl = runs_low["e1"]
dev = np.abs(Xl - BA) + np.abs(Yl - BB_LOW / BA)
val.add("s113-low-dev20", sig(dev[int(round(20 / DT))], 1))

# ---------------------------------------------------------------------------------------
# 4. Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
LS = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2))]
COL = [GARNET, BLUE, DGOLD]


def arrow_on(ax, xs, ys, i, color, size=9):
    """Arrowhead on a polyline at index i, pointing to i + 1."""
    ax.annotate("", xy=(xs[i + 1], ys[i + 1]), xytext=(xs[i], ys[i]),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=0, mutation_scale=size,
                                shrinkA=0, shrinkB=0), zorder=4)


# Figure 1: (a) Lotka-Volterra cycles, (b) Brusselator limit cycle
INSIDE, OUTSIDE = (1.0, 2.6), (2.5, 0.2)                   # starting points, chosen
T_IN, T_OUT = 10.0, 6.0                                     # drawn until each joins the cycle
b_in = bru_accurate(*INSIDE, T_IN)
b_out = bru_accurate(*OUTSIDE, T_OUT)
# the limit cycle itself: one period of the settled accurate run
ta_, Xa_, Ya_ = runs["acc"]
i0 = int(np.searchsorted(ta_, T_SETTLE))
i1 = int(np.searchsorted(ta_, T_SETTLE + per["acc"])) + 2
lc_x, lc_y = Xa_[i0:i1], Ya_[i0:i1]
val.add("s113-f1-inx", f"{INSIDE[0]:.1f}")
val.add("s113-f1-iny", f"{INSIDE[1]:.1f}")
val.add("s113-f1-outx", f"{OUTSIDE[0]:.1f}")
val.add("s113-f1-outy", f"{OUTSIDE[1]:.1f}")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 5.0))
for j, c in enumerate(lv_curves):
    ax1.plot(c[:, 0], c[:, 1], color=COL[j], ls=LS[j], lw=1.4)
    i = len(c) // 4                                  # arrow at the top, going left
    arrow_on(ax1, c[:, 0], c[:, 1], i, COL[j])
    ax1.plot([LV_STARTS[j]], [1.0], marker="o", ms=3.5, mfc="white", mec=COL[j], ls="none",
             zorder=5)
ax1.plot([LV_SS[0]], [LV_SS[1]], marker="o", ms=4.0, color=NAVY, ls="none", zorder=5)
# No in-plot label for the steady state here: the inner cycle leaves no room for one (build
# flag B4); the caption says that filled circles mark the steady states.
ax1.set_xlim(0, 4.0)
ax1.set_ylim(0, 4.0)
ax1.set_xlabel("Scaled concentration, [X]")
ax1.set_ylabel("Scaled concentration, [Y]")
ax1.text(0.03, 0.97, "(a)", transform=ax1.transAxes, ha="left", va="top", fontsize=9,
         fontweight="bold")

for (t, X, Y), col, ls, arr in ((b_in, GARNET, "-", (0.5, 1.6)),
                                (b_out, BLUE, (0, (5, 2)), (0.4, 1.3))):
    ax2.plot(X, Y, color=col, ls=ls, lw=1.3)
    ax2.plot([X[0]], [Y[0]], marker="o", ms=3.5, mfc="white", mec=col, ls="none", zorder=5)
    for tt in arr:
        i = int(round(tt / 0.001))
        arrow_on(ax2, X, Y, i, col)
ax2.plot(lc_x, lc_y, color=NAVY, ls=(0, (1.2, 1.6)), lw=1.5, zorder=3)
ax2.plot([BA], [BB / BA], marker="o", ms=4.0, color=NAVY, ls="none", zorder=5)
ax2.text(BA + 0.12, BB / BA, "steady state", fontsize=7, color=SLATE, ha="left", va="center")
ax2.text(INSIDE[0] + 0.12, INSIDE[1] - 0.05, "start inside", color=GARNET, fontsize=7.5,
         ha="left", va="top")
ax2.text(OUTSIDE[0] + 0.1, OUTSIDE[1], "start outside", color=BLUE, fontsize=7.5,
         ha="left", va="center")
ax2.text(2.3, 3.4, "limit cycle", color=NAVY, fontsize=7.5, ha="left", va="center")
ax2.set_xlim(0, 4.2)
ax2.set_ylim(0, 5.4)
ax2.set_xlabel("Scaled concentration, [X]")
ax2.set_ylabel("Scaled concentration, [Y]")
ax2.text(0.03, 0.97, "(b)", transform=ax2.transAxes, ha="left", va="top", fontsize=9,
         fontweight="bold")
fig.tight_layout(h_pad=1.2)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch11_03_cycles." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch11_03_cycles.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    # the curve name comes first: the HTML data table makes the first column the row header
    w.writerow(["Curve", "Scaled time", "[X]", "[Y]"])
    for j, c in enumerate(lv_curves):
        for k in range(0, len(c) - 1, 15):
            w.writerow([f"(a) cycle through [X] = {LV_STARTS[j]:.1f}, [Y] = 1", "none",
                        f"{c[k, 0]:.3f}", f"{c[k, 1]:.3f}"])
    for (t, X, Y), lab in ((b_in, "(b) start inside"), (b_out, "(b) start outside")):
        for k in range(0, len(t), 250):
            w.writerow([lab, f"{t[k]:.2f}", f"{X[k]:.3f}", f"{Y[k]:.3f}"])
    for k in range(0, len(lc_x), 250):
        w.writerow(["(b) limit cycle", f"{ta_[i0 + k] - T_SETTLE:.2f}", f"{lc_x[k]:.3f}",
                    f"{lc_y[k]:.3f}"])

val.add("s113-f1-alt", (
    "Two phase planes: in the Lotka–Volterra model each start keeps its own closed cycle; in the "
    "Brusselator two different starts wind onto one limit cycle."))
val.add("s113-f1-long", (
    "Both panels plot scaled [Y] against scaled [X]. Panel (a), Lotka–Volterra, axes 0 to 4: "
    f"three nested closed loops circle the steady state at [X] = {LV_SS[0]:.0f}, "
    f"[Y] = {LV_SS[1]:.0f} counterclockwise, each through its own start on the line [Y] = 1, at "
    f"[X] = {LV_STARTS[0]:.1f} (solid), {LV_STARTS[1]:.1f} (dashed) and {LV_STARTS[2]:.1f} "
    f"(dash-dot); the outer loop reaches [Y] = {sig(ymax3, 2)}. These loops are curves of constant "
    "value and carry no time in the data table. "
    f"Panel (b), Brusselator with [A] = {BA:.0f} and [B] = {BB:.0f}, [X] 0 to 4.2, [Y] 0 to 5.4: a "
    f"solid trajectory starts at [X] = {INSIDE[0]:.1f}, [Y] = {INSIDE[1]:.1f}, near the steady "
    f"state at [X] = {BA:.0f}, [Y] = {BB / BA:.0f}, and spirals outward; a dashed one starts at "
    f"[X] = {OUTSIDE[0]:.1f}, [Y] = {OUTSIDE[1]:.1f} and moves inward. Within one turn both join "
    "the dotted limit cycle, run clockwise: slowly up its left side at low [X] to "
    f"[Y] = {sig(LC['ymax'], 2)}, quickly down a long diagonal to [X] = {sig(LC['xmax'], 2)}, and "
    f"back left along the bottom, where [Y] is about {sig(Y_at_xmax, 2)}."))
t_acc, X_acc, Y_acc = runs["acc"]          # restore after the figure loop reused names

# Figure 2: Euler time series, (a) beyond the threshold, (b) below it
T_FIG2 = 22.0
nF = int(round(T_FIG2 / DT))
te, Xe, Ye = runs["e1"]
ta2, Xa2, Ya2 = bru_accurate(X0, Y0, T_FIG2, dt=DT)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 3.9), sharex=True)
ax1.plot(te[:nF + 1], Xe[:nF + 1], color=GARNET, ls="-", lw=1.4)
ax1.plot(te[:nF + 1], Ye[:nF + 1], color=BLUE, ls=(0, (5, 2)), lw=1.4)
DOT = int(round(0.5 / DT))                       # accurate solution as dots every 0.5
for arr in (Xa2, Ya2):
    ax1.plot(ta2[::DOT], arr[::DOT], ls="none", marker="o", ms=1.6, color=NAVY, zorder=4)
ax1.set_ylim(0, 5.4)
ax1.set_ylabel("Scaled concentration")
ax1.text(0.02, 0.96, "(a)", transform=ax1.transAxes, ha="left", va="top", fontsize=9,
         fontweight="bold")
# direct labels
iX = int(round(9.0 / DT))
ax1.text(8.6, 4.75, "[Y]", color=BLUE, fontsize=8, ha="right", va="center")
ax1.text(2.5, 0.6, "[X]", color=GARNET, fontsize=8, ha="center", va="bottom")
tl2, Xl2, Yl2 = tl[:nF + 1], Xl[:nF + 1], Yl[:nF + 1]
ax2.plot(tl2, Xl2, color=GARNET, ls="-", lw=1.4)
ax2.plot(tl2, Yl2, color=BLUE, ls=(0, (5, 2)), lw=1.4)
ax2.set_ylim(0, 2.2)
ax2.set_xlim(0, T_FIG2)
ax2.set_xlabel("Scaled time, $t$")
ax2.set_ylabel("Scaled concentration")
ax2.text(0.02, 0.96, "(b)", transform=ax2.transAxes, ha="left", va="top", fontsize=9,
         fontweight="bold")
ax2.text(19.5, BB_LOW / BA + 0.15, "[Y]", color=BLUE, fontsize=8, ha="center", va="bottom")
ax2.text(19.5, BA - 0.15, "[X]", color=GARNET, fontsize=8, ha="center", va="top")
fig.tight_layout(h_pad=0.8)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch11_03_euler." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch11_03_euler.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Scaled time", f"[X] Euler, [B] = {BB:.0f}", f"[Y] Euler, [B] = {BB:.0f}",
                f"[X] accurate, [B] = {BB:.0f}", f"[Y] accurate, [B] = {BB:.0f}",
                f"[X] Euler, [B] = {BB_LOW:.1f}", f"[Y] Euler, [B] = {BB_LOW:.1f}"])
    for k in range(0, nF + 1, 50):
        w.writerow([f"{te[k]:.1f}", f"{Xe[k]:.3f}", f"{Ye[k]:.3f}", f"{Xa2[k]:.3f}",
                    f"{Ya2[k]:.3f}", f"{Xl[k]:.3f}", f"{Yl[k]:.3f}"])

m1 = maxima(te[:nF + 1], Xe[:nF + 1], 0.0)
val.add("s113-f2-alt", (
    "Graph of two scaled concentrations against time: beyond the threshold they repeat with a "
    "fixed period; below it they settle at a steady state."))
val.add("s113-f2-long", (
    f"Both panels plot scaled concentrations against scaled time from 0 to {T_FIG2:.0f}, computed "
    f"from the Brusselator with [A] = {BA:.0f}, starting from [X] = {X0:.0f}, [Y] = {Y0:.0f}, by "
    f"Euler steps of {DT}. Panel (a), [B] = {BB:.0f}: [X] (solid) stays below 1 most of the time "
    f"and rises in sharp spikes to about {sig(xmx['e1'], 2)}, while [Y] (dashed) climbs slowly "
    f"to about {sig(LC['ymax'], 2)} and drops steeply at each spike. The pattern repeats every "
    f"{per_s['e1']} time units; the first spike comes at t = {sig(m1[0, 0], 2)}. Small dots "
    f"every 0.5 time units show an accurate solution; they lie on the Euler curves. Panel (b), "
    f"[B] = {BB_LOW:.1f}: [X] and [Y] swing a few times with shrinking amplitude and settle at "
    f"[X] = {BA:.0f} and [Y] = {BB_LOW / BA:.1f}."))
val.add("s113-f2-first", sig(m1[0, 0], 2))

# ---------------------------------------------------------------------------------------
# 5. Practice items and challenges
# ---------------------------------------------------------------------------------------
# P: number of oscillations in ten minutes, percent difference of the periods
T_OBS = 10                                         # min, chosen
val.add("s113-p-tobs", f"{T_OBS}")
n_st, n_un = T_OBS / P_st, T_OBS / P_un
val.add("s113-p-nst", sig(n_st, 3))
val.add("s113-p-nun", sig(n_un, 3))
val.add("s113-p-nst-int", f"{math.floor(n_st)}")
val.add("s113-p-nun-int", f"{math.floor(n_un)}")
val.add("s113-p-pct", sig(100 * (P_st - P_un) / P_st, 3))
val.add("s113-p-pct-un", sig(100 * (P_st - P_un) / P_un, 3))

# P: critical bromide with doubled bromate
dbl = 2 * bro3_M
d_m, d_e = crit(dbl)
val.add("s113-p-dbl", sig(dbl, 2))              # 0.70 mol L-1
val.add("s113-p-dbl-M", sig(dbl, 2))
val.add("s113-p-dblcrit-m", d_m)
val.add("s113-p-dblcrit-e", d_e)
val.add("s113-p-dblnum", sig(kR5 * dbl, 2))
# how far the 88 mmol L-1 bromide added at the start must fall, from the unrounded critical
# value (D24; PC-031 named this item)
r_dbl = br_M / crit_full(dbl)
r_dbl_m, r_dbl_e = sci(r_dbl, 1)
val.add("s113-p-dblfall-m", r_dbl_m)            # 9
val.add("s113-p-dblfall-e", r_dbl_e)            # 3

# P: Lotka-Volterra steady state and conserved quantity for other constants (scaled, chosen)
PK1, PA, PK2, PK3 = 1.0, 2.0, 0.5, 1.0
kw = dict(k1=PK1, k2=PK2, k3=PK3, a=PA)
pss = (PK3 / PK2, PK1 * PA / PK2)
val.add("s113-plv-k1", f"{PK1:.0f}")
val.add("s113-plv-a", f"{PA:.0f}")
val.add("s113-plv-k2", f"{PK2:.1f}")
val.add("s113-plv-k3", f"{PK3:.0f}")
val.add("s113-plv-xss", f"{pss[0]:.0f}")
val.add("s113-plv-yss", f"{pss[1]:.0f}")
P1X, P1Y, P_T = 3.0, 4.0, 1.5
sol = solve_ivp(lambda t, s: lv_rhs(t, s, **kw), (0, P_T), [P1X, P1Y], method="DOP853",
                rtol=1e-12, atol=1e-12)
x2, y2 = sol.y[0][-1], sol.y[1][-1]
x2s, y2s = sig(x2, 3), sig(y2, 3)
val.add("s113-plv-x1", f"{P1X:.0f}")
val.add("s113-plv-y1", f"{P1Y:.0f}")
val.add("s113-plv-t", f"{P_T}")
val.add("s113-plv-x2", x2s)
val.add("s113-plv-y2", y2s)
V1 = lv_V(P1X, P1Y, **kw)
V2 = lv_V(float(x2s), float(y2s), **kw)
print("P LV V", V1, V2, x2, y2)
# the terms, from the printed values
Vp = {}
for tag, (x, y) in (("1", (P1X, P1Y)), ("2", (float(x2s), float(y2s)))):
    # terms to four decimals, so that their printed sum agrees with a direct evaluation
    terms = [f"{PK2 * x:.4f}", f"{PK3 * math.log(x):.4f}", f"{PK2 * y:.4f}",
             f"{PK1 * PA * math.log(y):.4f}"]
    for lab, tx in zip("abcd", terms):
        val.add(f"s113-plv-v{tag}-{lab}", tx)
    # the total from the unrounded terms, to three decimals (D24; PC-031 named this item): the
    # second point's coordinates are rounded to three figures, so its value differs from the
    # first only in the fourth decimal (-0.37120 against -0.37126)
    tot = PK2 * x - PK3 * math.log(x) + PK2 * y - PK1 * PA * math.log(y)
    Vp[tag] = f"{tot:.3f}"
    val.add(f"s113-plv-v{tag}", f"{tot:.2f}")       # unused
val.add("s113-plv-v1-3", Vp["1"])
val.add("s113-plv-v2-3", Vp["2"])
assert Vp["1"] == Vp["2"], Vp
assert abs(float(Vp["1"]) - V1) < 1e-3

# P: two Euler steps by hand, step 0.05 from (1, 1), against the text's step and accurate
DTP = 0.05
tp, Xp, Yp = bru_euler(X0, Y0, DTP, 2 * DTP)
val.add("s113-pe-dt", f"{DTP}")
val.add("s113-pe-tend", f"{2 * DTP:.1f}")
for n in (1, 2):
    val.add(f"s113-pe-x{n}", f"{Xp[n]:.5f}")
    val.add(f"s113-pe-y{n}", f"{Yp[n]:.5f}")
x1p, y1p = Xp[1], Yp[1]
val.add("s113-pe-fx1", f"{BA - (BB + 1) * x1p + x1p * x1p * y1p:.5f}")
val.add("s113-pe-fy1", f"{BB * x1p - x1p * x1p * y1p:.5f}")
val.add("s113-pe-x1sq", f"{x1p * x1p:.5f}")
val.add("s113-pe-x1sqy", f"{x1p * x1p * y1p:.5f}")
te10, Xe10, Ye10 = bru_euler(X0, Y0, DT, 2 * DTP)
val.add("s113-pe-xs", f"{Xe10[-1]:.5f}")
val.add("s113-pe-ys", f"{Ye10[-1]:.5f}")
ta10, Xa10, Ya10 = bru_accurate(X0, Y0, 2 * DTP, dt=DT)
val.add("s113-pe-xa", f"{Xa10[-1]:.5f}")
val.add("s113-pe-ya", f"{Ya10[-1]:.5f}")
xa_p = float(f"{Xa10[-1]:.5f}")                 # errors from the printed values
err_big = abs(float(f"{Xp[2]:.5f}") - xa_p)
err_small = abs(float(f"{Xe10[-1]:.5f}") - xa_p)
val.add("s113-pe-errbig", sig(err_big, 3))
val.add("s113-pe-errsmall", sig(err_small, 3))
val.add("s113-pe-errratio", sig(float(sig(err_big, 3)) / float(sig(err_small, 3)), 2))
val.add("s113-pe-stepratio", f"{DTP / DT:.0f}")

# P: threshold for stated [A], [B]
TH = [(2.0, 4.0), (0.5, 1.5)]
for j, (a, b) in enumerate(TH, 1):
    val.add(f"s113-pt-a{j}", f"{a:g}")
    val.add(f"s113-pt-b{j}", f"{b:g}")
    val.add(f"s113-pt-thr{j}", f"{1 + a * a:g}")
    val.add(f"s113-pt-yss{j}", f"{b / a:g}")
    print("threshold case", a, b, 1 + a * a, b / a)

# C: Euler artifact in the Lotka-Volterra model, started on the middle cycle
XC = LV_STARTS[1]
Pc = lv_per[1]
val.add("s113-c-x0", f"{XC:.1f}")
val.add("s113-c-per", sig(Pc, 3))
V0c = lv_V(XC, 1.0)
val.add("s113-c-v0", f"{V0c:.4f}")
cres = {}
for dtc in (0.02, 0.01):
    n = int(round(Pc / dtc))
    x, y = XC, 1.0
    for _ in range(n):
        x, y = x + dtc * (x - x * y), y + dtc * (x * y - y)
    cres[dtc] = lv_V(x, y)
    print("LV Euler", dtc, n, x, y, cres[dtc])
val.add("s113-c-dta", "0.02")
val.add("s113-c-dtb", "0.01")
val.add("s113-c-va", f"{cres[0.02]:.4f}")
val.add("s113-c-vb", f"{cres[0.01]:.4f}")
inc_a = float(f"{cres[0.02]:.4f}") - float(f"{V0c:.4f}")
inc_b = float(f"{cres[0.01]:.4f}") - float(f"{V0c:.4f}")
val.add("s113-c-inca", f"{inc_a:.4f}")
val.add("s113-c-incb", f"{inc_b:.4f}")
val.add("s113-c-incratio", sig(inc_a / inc_b, 2))
val.add("s113-c-na", f"{int(round(Pc / 0.02))}")
val.add("s113-c-nb", f"{int(round(Pc / 0.01))}")

# C: time averages over one Lotka-Volterra cycle (numerical check, outer cycle)
x0c = LV_STARTS[2]
sol = solve_ivp(lv_rhs, (0, lv_per[2]), [x0c, 1.0], method="DOP853", rtol=1e-12, atol=1e-12,
                dense_output=True)
tt = np.linspace(0, lv_per[2], 20001)
xx, yy = sol.sol(tt)
avx = np.trapezoid(xx, tt) / lv_per[2]
avy = np.trapezoid(yy, tt) / lv_per[2]
print("LV averages", avx, avy)
val.add("s113-c-avx", f"{avx:.3f}")
val.add("s113-c-avy", f"{avy:.3f}")
val.add("s113-c-avxmax", sig(max(xx), 2))

val.write()
print("written", len(val.items), "values")
