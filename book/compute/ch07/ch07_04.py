"""Section 7.4 Phase diagrams of binary mixtures: every number, three figures and their data.

Writes compute/out/ch07_04.tex (values for the text, boxes, exercises, solutions, alt text and
long descriptions) and figures/ch07_04_benzene_toluene.{pdf,svg,csv},
figures/ch07_04_ethanol_water.{pdf,svg,csv}, figures/ch07_04_eutectic.{pdf,svg,csv}.

Registry inputs: benzene and toluene vapor pressures (WebBook, 350-385 K grid and the normal
boiling points); ethanol-water vapor-liquid equilibrium at 101.3 kPa (Kamihama et al. 2012);
the ethanol-water azeotrope at several pressures (Merriman 1913, added by this section's writer);
ethanol's Antoine parameters and water's normal boiling point; phenol-heptane coexistence curve
and upper critical solution temperature (Matsuda et al. 2003); benzene-cyclohexane freezing
curves and eutectic (Tsuji et al. 2007) with the enthalpies of fusion of both; the NaCl-water
eutectic (Archer 1992); the water limit of fuel ethanol (ASTM D4806). Conditions (compositions,
temperatures, amounts) are chosen here once and reach the text through \\val.

Benzene is component A (the more volatile) and toluene B in the benzene-toluene diagrams. The
Antoine coefficients stay inside this script (their letters collide with symbols of the text).
Precision (formatting.md section 7, D24, version 2): computed values are carried at full precision
and rounded once, for printing; a printed intermediate is never fed back into a later step. Data that
the text or a prompt states (vapor pressures read from the registry rows, tie-line ends, layer
compositions, the 360 K vapor-pressure ratio of C7.9) are used as stated.
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                              # J K-1 mol-1
P_ATM = DATA["standards"]["atm"]["value"] / 1e5  # bar, exact (1.01325)
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLDB = "#2C2A29", "#565554", "#E7DCC4"
DASHES = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2)), (0, (1.2, 1.6))]

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

val = Values("ch07_04")


def f(x, d):
    """x with d decimal places."""
    return f"{x:.{d}f}"


def bisect(fun, lo, hi, tol=1e-9):
    flo = fun(lo)
    assert flo * fun(hi) < 0
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if flo * fun(mid) <= 0:
            hi = mid
        else:
            lo, flo = mid, fun(mid)
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------------------
# Vapor pressures of benzene (A) and toluene (B): ln p linear in 1/T between registry rows
# ---------------------------------------------------------------------------------------
def vp_table(sp):
    rows = sorted(species(sp, "vapor_pressure_webbook"), key=lambda r: r["T"])
    return [r["T"] for r in rows if r["T"] >= 350], [r["p"] for r in rows if r["T"] >= 350]


TA_tab, pA_tab = vp_table("C6H6")
TB_tab, pB_tab = vp_table("C7H8")


def interp_vp(T, Ts, ps):
    for i in range(len(Ts) - 1):
        if Ts[i] <= T <= Ts[i + 1]:
            u = (1 / T - 1 / Ts[i]) / (1 / Ts[i + 1] - 1 / Ts[i])
            return math.exp(math.log(ps[i]) + u * (math.log(ps[i + 1]) - math.log(ps[i])))
    raise ValueError(T)


def pA(T):
    return interp_vp(T, TA_tab, pA_tab)


def pB(T):
    return interp_vp(T, TB_tab, pB_tab)


TbA = [r["T"] for r in species("C6H6", "vapor_pressure_webbook") if r["p"] == P_ATM][0]
TbB = [r["T"] for r in species("C7H8", "vapor_pressure_webbook") if r["p"] == P_ATM][0]


def bubble_T(x, P=P_ATM):
    """Boiling temperature (K) of a benzene-toluene liquid of benzene mole fraction x at P,
    from x pA*(T) + (1 - x) pB*(T) = P, found by bisection (no closed form)."""
    if x >= 1:
        return TbA
    if x <= 0:
        return TbB
    return bisect(lambda T: x * pA(T) + (1 - x) * pB(T) - P, TbA, TbB)


def tie_at(T, P=P_ATM):
    """Liquid and vapor compositions (benzene) at temperature T and pressure P."""
    x = (P - pB(T)) / (pA(T) - pB(T))
    return x, x * pA(T) / P


NUM_WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
            9: "nine"}                    # counts below ten are spelled out in prose (style guide 7)
val.add("s74-atm", "1")                   # the standard atmosphere, 1 atm by definition
val.add("s74-pct", "100")                 # percent and per-100-g factor, exact
val.add("s74-p-atm-bar", f(P_ATM, 5))     # 1.01325 bar, from standards.atm
val.add("s74-TbA", f(TbA, 2))
val.add("s74-TbB", f(TbB, 2))

# ---------------------------------------------------------------------------------------
# Pressure-composition diagram at 360 K; vapor over a liquid with x_A = 0.500
# ---------------------------------------------------------------------------------------
T1 = 360.0
pA1, pB1 = pA(T1), pB(T1)
assert T1 in TA_tab and T1 in TB_tab           # a registry row, no interpolation
val.add("s74-T1", "360")
pA1p, pB1p = float(sig(pA1, 4)), float(sig(pB1, 4))
val.add("s74-pA1", sig(pA1, 4))
val.add("s74-pB1", sig(pB1, 4))
x1 = 0.500
val.add("s74-x1", "0.500")
p1 = x1 * pA1p + (1 - x1) * pB1p
val.add("s74-p1", sig(p1, 3))
y1 = x1 * pA1p / p1                            # full precision (D24, PC-031)
val.add("s74-y1", f(y1, 3))
val.add("s74-ratio1", sig(pA1p / pB1p, 3))
# pressure at which the last liquid of x_A = 0.500 vaporizes (vapor curve at y_A = 0.500)
p_dew1 = pA1p * pB1p / (pA1p - (pA1p - pB1p) * x1)
val.add("s74-pdew1", sig(p_dew1, 3))
assert sig(p_dew1, 3) == sig(pA1 * pB1 / (pA1 - (pA1 - pB1) * x1), 3)
assert abs(y1 - x1 * pA1 / (x1 * pA1 + (1 - x1) * pB1)) < 1e-3

# ---------------------------------------------------------------------------------------
# Worked example: z_A = 0.400 heated at 1 atm to 370 K
# ---------------------------------------------------------------------------------------
TE = 370.0
assert TE in TA_tab
val.add("s74-ex-T", "370")
val.add("s74-ex-z", "0.400")
val.add("s74-ex-n", "1.00")
zE, nE = 0.400, 1.00
pAE, pBE = float(sig(pA(TE), 4)), float(sig(pB(TE), 4))
val.add("s74-ex-pA", sig(pAE, 4))
val.add("s74-ex-pB", sig(pBE, 4))
xE = (P_ATM - pBE) / (pAE - pBE)
xEp = xE                                       # full precision (D24); printed once
val.add("s74-ex-num", f(P_ATM - pBE, 5))   # exact difference of the printed inputs
val.add("s74-ex-den", f(pAE - pBE, 4))
val.add("s74-ex-x", f(xEp, 3))
yE = xEp * pAE / P_ATM
yEp = yE
val.add("s74-ex-y", f(yEp, 3))
assert abs(xEp - tie_at(TE)[0]) < 1e-3 and abs(yEp - tie_at(TE)[1]) < 2e-3
ngE = nE * (zE - xEp) / (yEp - xEp)
val.add("s74-ex-zx", f(zE - xEp, 3))
val.add("s74-ex-yx", f(yEp - xEp, 3))
val.add("s74-ex-ng", sig(ngE, 2))
val.add("s74-ex-nl", sig(nE - ngE, 2))
val.add("s74-ex-frac", f"{100 * ngE / nE:.0f}")
# bubble and dew temperatures of the z = 0.400 mixture
T_bub = bubble_T(zE)
T_dew = bisect(lambda T: tie_at(T)[1] - zE, TbA + 1e-6, TbB - 1e-6)
assert T_bub < TE < T_dew
val.add("s74-ex-Tbub", f(T_bub, 1))
val.add("s74-ex-Tdew", f(T_dew, 1))
# Your turn: the first bubble of vapor from that liquid
pA_bub = float(sig(pA(T_bub), 4))
val.add("s74-yt-pA", sig(pA_bub, 4))
y_first = zE * pA_bub / P_ATM
assert abs(y_first - zE * pA(T_bub) / P_ATM) < 5e-4
val.add("s74-yt-y", f(y_first, 3))

# ---------------------------------------------------------------------------------------
# Fractional distillation: stepping from x_A = 0.400 at 1 atm
# ---------------------------------------------------------------------------------------
TARGET = 0.950


def stepping(x0, target):
    pts, x = [], x0
    while x < target:
        T = bubble_T(x)
        y = x * pA(T) / P_ATM
        pts.append((x, T, y))
        x = y
    return pts, x


steps, x_end = stepping(zE, TARGET)
val.add("s74-dist-n", str(len(steps)))
val.add("s74-dist-n-word", NUM_WORD[len(steps)])
val.add("s74-dist-target", f(TARGET, 3))
val.add("s74-dist-end", f(x_end, 2))
val.add("s74-dist-y1", f(steps[0][2], 2))
val.add("s74-dist-y2", f(steps[1][2], 2))
assert len(steps) == 4

# ---------------------------------------------------------------------------------------
# Figure 1: benzene-toluene, (a) p-x at 360 K, (b) T-x at 1 atm with steps
# ---------------------------------------------------------------------------------------
xs = np.linspace(0, 1, 401)
p_liq = xs * pA1 + (1 - xs) * pB1
y_vap = xs * pA1 / p_liq
Tb = np.array([bubble_T(x) for x in xs])
yb = np.array([x * pA(T) / P_ATM for x, T in zip(xs, Tb)])

fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 4.9))
fig.subplots_adjust(hspace=0.32)
axa.plot(xs, p_liq, color=GARNET, lw=1.4, ls=DASHES[0])
axa.plot(y_vap, p_liq, color=BLUE, lw=1.4, ls=DASHES[1])
axa.plot([x1, y1], [p1, p1], color=SLATE, lw=0.8)
axa.plot([x1, y1], [p1, p1], "o", mfc="white", mec=SLATE, ms=3.4, mew=0.9)
def p_dew(y):
    """Pressure (bar) on the vapor curve at 360 K for vapor composition y."""
    return pA1 * pB1 / (pA1 - (pA1 - pB1) * y)


PA_LIM, TB_LIM = (0.4, 1.3), (350, 390)
axa.text(0.22, 1.16, "liquid", ha="center")
axa.text(0.80, 0.56, "vapor", ha="center")
axa.text(0.44, 0.725, "liquid + vapor", ha="center", va="center", fontsize=8, rotation=27)
axa.annotate("liquid curve", xy=(0.30, pB1 + 0.30 * (pA1 - pB1)), xytext=(0.13, 0.96),
             color=GARNET, fontsize=8, ha="center",
             arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.6, shrinkA=1, shrinkB=1))
axa.annotate("vapor curve", xy=(0.55, p_dew(0.55)), xytext=(0.66, 0.47), color=BLUE,
             fontsize=8, ha="center",
             arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6, shrinkA=1, shrinkB=1))
axa.annotate("tie line", xy=(0.60, p1), xytext=(0.50, 1.06), fontsize=8, ha="center",
             arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=1))
axa.set_xlim(0, 1)
axa.set_ylim(*PA_LIM)
axa.set_xlabel(r"Mole fraction of benzene, $x_\mathrm{A}$ or $y_\mathrm{A}$")
axa.set_ylabel(r"Pressure, $p$/bar")
axa.text(0.015, 0.985, "(a)", transform=axa.transAxes, va="top", fontweight="bold")
axa.text(0.985, 0.03, f"{T1:.0f} K", transform=axa.transAxes, ha="right", va="bottom")

axb.plot(xs, Tb, color=GARNET, lw=1.4, ls=DASHES[0])
axb.plot(yb, Tb, color=BLUE, lw=1.4, ls=DASHES[1])
# distillation steps: across to the vapor, down to the liquid that condenses from it
for x, T, y in steps:
    axb.plot([x, y], [T, T], color=SLATE, lw=0.8)
    axb.plot([y, y], [T, bubble_T(y)], color=SLATE, lw=0.8, ls=(0, (2, 1.5)))
axb.plot([steps[0][0]], [steps[0][1]], "o", mfc="white", mec=SLATE, ms=3.4, mew=0.9)
axb.text(0.55, 381.5, "vapor", ha="center")
axb.text(0.25, 359.0, "liquid", ha="center")
axb.annotate("liquid + vapor", xy=(0.21, 377.0), xytext=(0.30, 386.3), fontsize=8, ha="center",
             va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=0))
axb.set_xlim(0, 1)
axb.set_ylim(*TB_LIM)
axb.set_xlabel(r"Mole fraction of benzene, $x_\mathrm{A}$ or $y_\mathrm{A}$")
axb.set_ylabel(r"Temperature, $T$/K")
axb.text(0.015, 0.985, "(b)", transform=axb.transAxes, va="top", fontweight="bold")
axb.text(0.985, 0.97, "1 atm", transform=axb.transAxes, ha="right", va="top")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_04_benzene_toluene." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch07_04_benzene_toluene.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Benzene in liquid, x_A", f"(a) Pressure at {T1:.0f} K/bar",
                "(a) Benzene in vapor at that pressure, y_A",
                "(b) Boiling temperature at 1 atm/K", "(b) Benzene in vapor at that temperature, y_A",
                "Row"])
    for x in np.round(np.arange(0, 1.0001, 0.1), 1):
        pp = x * pA1 + (1 - x) * pB1
        T = bubble_T(x)
        w.writerow([f"{x:.1f}", f"{pp:.4f}", f"{x * pA1 / pp:.4f}", f"{T:.2f}", f"{x * pA(T) / P_ATM:.4f}",
                    "curves"])
    for k, (x, T, y) in enumerate(steps):
        w.writerow([f"{x:.4f}", "", "", f"{T:.2f}", f"{y:.4f}", f"(b) distillation step {k + 1}"])

val.add("s74-f1-alt", (
    "Two phase diagrams of benzene and toluene: the vapor curve lies on the benzene-rich side of the "
    "liquid curve, at one temperature and at 1 atm."))
val.add("s74-f1-long", (
    f"Both panels have the mole fraction of benzene from 0 to 1 across. In panel (a), at {T1:.0f} K and "
    f"{PA_LIM[0]} to {PA_LIM[1]} bar, the solid liquid curve is a straight line from {sig(pB1, 3)} bar for "
    f"pure toluene to {sig(pA1, 3)} bar for pure benzene, and the dashed vapor curve sags below it. Liquid "
    f"lies above the liquid curve, vapor below the vapor curve, and both between them. A tie line at "
    f"{sig(p1, 3)} bar joins a liquid with {f(x1, 3)} benzene to a vapor with {f(y1, 3)}. In panel (b), at "
    f"1 atm and {TB_LIM[0]} to {TB_LIM[1]} K, the liquid curve falls from {f(TbB, 2)} K for toluene to "
    f"{f(TbA, 2)} K for benzene and bows downward; the vapor curve bows upward, with vapor above. A "
    f"staircase of {NUM_WORD[len(steps)]} steps, each across to the vapor curve and down to the liquid "
    f"curve, climbs from {f(zE, 3)} to {f(x_end, 2)} benzene."))

# ---------------------------------------------------------------------------------------
# Ethanol-water at 101.3 kPa (measured) and the azeotrope
# ---------------------------------------------------------------------------------------
ew_entry = DATA["materials"]["ethanol_water"]["vle_101kPa_kamihama"]
ew = ew_entry["value"]
# measured at 101.3 kPa, which is 1 atm to the four figures the source gives; the text says 1 atm
assert "p = 101.3 kPa" in ew_entry["conditions"] and abs(101.3 - 100 * P_ATM) < 0.05
# The azeotrope is where the vapor has the liquid's composition, y = x. The data change sign in
# y - x between two rows; linear interpolation of y - x (and of T) between them gives the crossing.
cross = [(a, b) for a, b in zip(ew, ew[1:])
         if (a["y_ethanol"] - a["x_ethanol"]) > 0 >= (b["y_ethanol"] - b["x_ethanol"])]
assert len(cross) == 1
ra, rb = cross[0]
da, db = ra["y_ethanol"] - ra["x_ethanol"], rb["y_ethanol"] - rb["x_ethanol"]
u_az = da / (da - db)
x_az = ra["x_ethanol"] + u_az * (rb["x_ethanol"] - ra["x_ethanol"])
T_az = ra["T"] + u_az * (rb["T"] - ra["T"])
assert abs(T_az - min(r["T"] for r in ew)) < 0.01   # the crossing sits at the lowest boiling point
val.add("s74-az-x", f(x_az, 3))
val.add("s74-az-T", f(T_az, 2))
val.add("s74-az-TC", f(float(f(T_az, 2)) - 273.15, 2))
# a dilute broth: vapor over a liquid with x = 0.018; a liquid just below and one beyond the azeotrope
r_dil = ew[0]
val.add("s74-ew-xdil", f(r_dil["x_ethanol"], 3))
val.add("s74-ew-ydil", f(r_dil["y_ethanol"], 2))
r_mid = ra                                          # the last row below the azeotrope (x = 0.869)
val.add("s74-ew-xmid", f(r_mid["x_ethanol"], 3))
val.add("s74-ew-ymid", f(r_mid["y_ethanol"], 3))
r_hi = ew[-1]                                       # the richest liquid measured (x = 0.972)
assert r_hi["y_ethanol"] < r_hi["x_ethanol"]
val.add("s74-ew-xhi", f(r_hi["x_ethanol"], 3))
val.add("s74-ew-yhi", f(r_hi["y_ethanol"], 3))
ant = species("C2H5OH", "antoine_webbook")[0]
Tb_eth = ant["B"] / (ant["A"] - math.log10(P_ATM)) - ant["C"]
Tb_w = [r["T"] for r in species("H2O", "saturation_enthalpies") if r["p"] == P_ATM][0]
val.add("s74-Tb-eth", f(Tb_eth, 2))
val.add("s74-Tb-w", f(Tb_w, 2))
# two sources (Antoine fit, one still) and a difference of a fraction of a kelvin: one figure
val.add("s74-az-below", sig(Tb_eth - T_az, 1))

EWA_LIM, EWB_X, EWB_T = (349.5, 378), (0.80, 1.00), (351.20, 351.50)
fig, (ax, axz) = plt.subplots(2, 1, figsize=(3.25, 4.4), gridspec_kw={"height_ratios": [1.5, 1]})
fig.subplots_adjust(hspace=0.36)
xl = [0.0] + [r["x_ethanol"] for r in ew] + [1.0]
Tl = [Tb_w] + [r["T"] for r in ew] + [Tb_eth]
yv = [0.0] + [r["y_ethanol"] for r in ew] + [1.0]
for a_, ms_ in ((ax, 3.0), (axz, 3.4)):
    a_.plot(xl, Tl, color=GARNET, lw=1.3, ls=DASHES[0])
    a_.plot(xl[1:-1], Tl[1:-1], "o", color=GARNET, ms=ms_)
    a_.plot(yv, Tl, color=BLUE, lw=1.3, ls=DASHES[1])
    a_.plot(yv[1:-1], Tl[1:-1], "s", mfc="white", mec=BLUE, ms=ms_, mew=0.9)
ax.annotate("azeotrope", xy=(x_az, T_az), xytext=(0.68, 362.0), fontsize=8, ha="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=3))
ax.text(0.30, 371.5, "vapor", ha="center")
ax.text(0.40, 351.0, "liquid", ha="center")
ax.text(0.22, 362.0, "liquid +\nvapor", ha="center", va="center", fontsize=8, linespacing=1.0)
ax.text(0.30, 355.2, "liquid curve", color=GARNET, fontsize=8, rotation=-13, va="bottom")
ax.text(0.40, 365.2, "vapor curve", color=BLUE, fontsize=8, rotation=-33)
ax.set_xlim(0, 1)
ax.set_ylim(*EWA_LIM)
ax.set_xlabel(r"Mole fraction of ethanol, $x$ or $y$")
ax.set_ylabel(r"Temperature, $T$/K")
ax.text(0.015, 0.985, "(a)", transform=ax.transAxes, va="top", fontweight="bold")
ax.text(0.985, 0.97, "1 atm", transform=ax.transAxes, ha="right", va="top")
# (b): the corner near pure ethanol, where the two curves cross
axz.plot([x_az], [T_az], "D", color=SLATE, ms=4.4, zorder=5)
axz.annotate("azeotrope, $y = x$", xy=(x_az, T_az), xytext=(0.835, 351.235), fontsize=8, ha="center",
             va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=3))
axz.text(0.90, 351.42, "vapor", ha="center")
axz.text(0.965, 351.225, "liquid", ha="center", va="center")
axz.set_xlim(*EWB_X)
axz.set_ylim(*EWB_T)
axz.set_xticks([0.80, 0.85, 0.90, 0.95, 1.00])
axz.set_yticks([351.2, 351.3, 351.4, 351.5])
axz.set_xlabel(r"Mole fraction of ethanol, $x$ or $y$")
axz.set_ylabel(r"Temperature, $T$/K")
axz.text(0.015, 0.97, "(b)", transform=axz.transAxes, va="top", fontweight="bold")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_04_ethanol_water." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch07_04_ethanol_water.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Ethanol in liquid, x", "Boiling temperature/K", "Ethanol in vapor, y", "Kind"])
    w.writerow(["0.000", f"{Tb_w:.2f}", "0.000", "pure water"])
    for r in ew:
        w.writerow([f"{r['x_ethanol']:.3f}", f"{r['T']:.2f}", f"{r['y_ethanol']:.3f}", "measured"])
    w.writerow(["1.000", f"{Tb_eth:.2f}", "1.000", "pure ethanol"])
    w.writerow([f(x_az, 3), f(T_az, 2), f(x_az, 3), "azeotrope, interpolated where y = x"])

val.add("s74-f2-alt", (
    f"Measured boiling diagram of ethanol and water at 1 atm: the liquid and vapor curves meet at a "
    f"minimum near {f(x_az, 1)} ethanol, the azeotrope."))
F2_LONG = (
    f"Panel (a) has the mole fraction of ethanol from 0 to 1 across and temperature from {EWA_LIM[0]} to "
    f"{EWA_LIM[1]} K up. Filled circles on a solid line give the boiling point of the liquid, open "
    f"squares on a dashed line the vapor composition at the same temperature. Both curves start at "
    f"{f(Tb_w, 2)} K for pure water. The liquid curve falls steeply at first while the vapor curve falls "
    f"gently, so a liquid with {f(r_dil['x_ethanol'], 3)} ethanol gives a vapor with "
    f"{f(r_dil['y_ethanol'], 2)}. Toward high ethanol content the curves converge and flatten. Panel (b) "
    f"enlarges {f(EWB_X[0], 2)} to {f(EWB_X[1], 2)} ethanol and {f(EWB_T[0], 2)} to {f(EWB_T[1], 2)} K. "
    f"Below the azeotropic ethanol mole fraction, the vapor squares lie to the right of the liquid "
    f"circles; above it, to the left. The curves meet at the azeotrope, {f(x_az, 3)} ethanol and {f(T_az, 2)} K, the lowest "
    f"temperature on the diagram, and rise to {f(Tb_eth, 2)} K for pure ethanol.")
assert len(F2_LONG.split()) <= 150, len(F2_LONG.split())
val.add("s74-f2-long", F2_LONG)

# Azeotrope at other pressures (Merriman 1913)
mer = DATA["materials"]["ethanol_water"]["azeotrope_pressure_merriman"]["value"]
TORR_KPA = DATA["standards"]["atm"]["value"] / 1000 / DATA["standards"]["torr_per_atm"]["value"]
M_E, M_W = species("C2H5OH", "molar_mass"), species("H2O", "molar_mass")


def mer_row(p):
    return [r for r in mer if r["p_mmHg"] == p][0]


def x_from_w(w_water):
    nE_, nW_ = (100 - w_water) / M_E, w_water / M_W
    return nE_ / (nE_ + nW_)


# 760 mm is 1 atm (the text says 1 atm); the reduced pressures are printed in bar
assert mer_row(760.0) and DATA["standards"]["torr_per_atm"]["value"] == 760
for key, pm in (("760", 760.0), ("198", 198.4), ("95", 94.9), ("70", 70.0)):
    r = mer_row(pm)
    if pm != 760.0:
        val.add(f"s74-mer-p{key}", sig(pm * TORR_KPA / 100, 3))
    val.add(f"s74-mer-w{key}", f(r["w_water_pct"], 1))
    if r["t_C"] is not None:
        val.add(f"s74-mer-t{key}", f(r["t_C"], 2))
        val.add(f"s74-mer-T{key}", f(r["t_C"] + 273.15, 2))
assert mer_row(70.0)["t_C"] is None and mer_row(70.0)["w_water_pct"] == 0   # no azeotrope found at 70 mm
w760, w198 = mer_row(760.0)["w_water_pct"], mer_row(198.4)["w_water_pct"]
val.add("s74-mer-e760", f(100 - w760, 1))
val.add("s74-mer-e198", f(100 - w198, 1))
x760, x198 = x_from_w(w760), x_from_w(w198)
val.add("s74-mer-x760", f(x760, 3))
val.add("s74-mer-x198", f(x198, 3))
assert f(x760, 3) == f(x_az, 3)   # Merriman at 1 atm agrees with the Kamihama crossing
# P3 solution: mass fraction route printed in full
val.add("s74-p3-nE760", sig((100 - w760) / M_E, 4))
val.add("s74-p3-nW760", sig(w760 / M_W, 3))
val.add("s74-p3-nE198", sig((100 - w198) / M_E, 4))
val.add("s74-p3-nW198", sig(w198 / M_W, 3))
val.add("s74-ME", sig(M_E, 6))            # 46.0684, as 7.1 prints it (C14)
val.add("s74-MW", sig(M_W, 6))            # 18.0153, as 7.1, 7.3 and 7.5 print it
x760p = float(sig((100 - w760) / M_E, 4)) / (float(sig((100 - w760) / M_E, 4)) + float(sig(w760 / M_W, 3)))
x198p = float(sig((100 - w198) / M_E, 4)) / (float(sig((100 - w198) / M_E, 4)) + float(sig(w198 / M_W, 3)))
assert f(x760p, 3) == f(x760, 3) and f(x198p, 3) == f(x198, 3)

# In practice: fuel ethanol
val.add("s74-astm-water", f(DATA["materials"]["fuel_ethanol"]["astm_d4806_water_max"]["value"], 1))

# ---------------------------------------------------------------------------------------
# Partially miscible liquids: phenol + heptane
# ---------------------------------------------------------------------------------------
lle = DATA["materials"]["phenol_heptane"]["lle_matsuda"]["value"]
ucst = DATA["materials"]["phenol_heptane"]["ucst_matsuda"]["value"]
val.add("s74-ucst", f(ucst["T"], 1))
val.add("s74-ucst-C", f(ucst["T"] - 273.15, 1))
val.add("s74-ucst-x", f(ucst["x_phenol"], 2))
lower = sorted([r for r in lle if r["x_phenol"] < ucst["x_phenol"]], key=lambda r: r["T"])
upper = sorted([r for r in lle if r["x_phenol"] > ucst["x_phenol"]], key=lambda r: r["T"])
TL = 306.0


def branch_x(rows, T):
    for a, b in zip(rows, rows[1:]):
        if a["T"] <= T <= b["T"]:
            return a["x_phenol"] + (T - a["T"]) / (b["T"] - a["T"]) * (b["x_phenol"] - a["x_phenol"])
    raise ValueError(T)


xL_lo, xL_hi = branch_x(lower, TL), branch_x(upper, TL)
val.add("s74-lle-T", "306")
val.add("s74-lle-TC", f(TL - 273.15, 0))
val.add("s74-lle-xlo", f(xL_lo, 3))
val.add("s74-lle-xhi", f(xL_hi, 3))
# E5: 1.00 mol phenol + 1.50 mol heptane at 306 K
e5_nP, e5_nH = 1.00, 1.50
e5_n = e5_nP + e5_nH
e5_z = e5_nP / e5_n
xlo_p, xhi_p = float(f(xL_lo, 3)), float(f(xL_hi, 3))
e5_nrich = e5_n * (e5_z - xlo_p) / (xhi_p - xlo_p)   # layer compositions as the prompt states them
val.add("s74-e5-nP", "1.00")
val.add("s74-e5-nH", "1.50")
val.add("s74-e5-n", f(e5_n, 2))
val.add("s74-e5-z", f(e5_z, 3))
val.add("s74-e5-zx", f(e5_z - xlo_p, 3))
val.add("s74-e5-dx", f(xhi_p - xlo_p, 3))
val.add("s74-e5-nrich", sig(e5_nrich, 3))
val.add("s74-e5-npoor", sig(e5_n - e5_nrich, 3))
val.add("s74-e5-Prich", sig(e5_nrich * xhi_p, 3))
val.add("s74-e5-Ppoor", sig((e5_n - e5_nrich) * xlo_p, 3))

# ---------------------------------------------------------------------------------------
# Simple eutectic: benzene + cyclohexane
# ---------------------------------------------------------------------------------------
sle = DATA["materials"]["benzene_cyclohexane"]["sle_tsuji"]["value"]
eut = DATA["materials"]["benzene_cyclohexane"]["eutectic_tsuji"]["value"]
dH_bz, Tf_bz = species("C6H6", "dHfus") * 1e3, DATA["species"]["C6H6"]["dHfus"]["T"]
dH_cy, Tf_cy = species("C6H12", "dHfus") * 1e3, DATA["species"]["C6H12"]["dHfus"]["T"]


def T_ideal(x, dH, Tf):
    """Freezing temperature over a liquid in which the freezing component has mole fraction x."""
    return 1 / (1 / Tf - R * math.log(x) / dH)


xe_id = bisect(lambda x: T_ideal(x, dH_bz, Tf_bz) - T_ideal(1 - x, dH_cy, Tf_cy), 0.01, 0.99)
Te_id = T_ideal(xe_id, dH_bz, Tf_bz)
val.add("s74-eu-T", f(eut["T"], 2))
val.add("s74-eu-TC", f(eut["T"] - 273.15, 2))
val.add("s74-eu-x", f(eut["x_benzene"], 3))
val.add("s74-eu-Tid", f(Te_id, 1))
val.add("s74-eu-xid", f(xe_id, 3))
val.add("s74-eu-dT", f(eut["T"] - Te_id, 1))
val.add("s74-bz-Tf", f(Tf_bz, 2))
val.add("s74-cy-Tf", f(Tf_cy, 1))
val.add("s74-bz-dH", sig(dH_bz / 1e3, 4))       # 9.866, as Sections 4.2 and 6.2 print it
val.add("s74-cy-dH", sig(dH_cy / 1e3, 3))
# check near pure benzene (text: the ideal curve is close there)
r09 = [r for r in sle if r["x_benzene"] == 0.9042][0]
val.add("s74-eu-x09", f(r09["x_benzene"], 4))
val.add("s74-eu-T09", f(r09["T"], 2))
val.add("s74-eu-T09id", f(T_ideal(0.9042, dH_bz, Tf_bz), 2))
r06 = [r for r in sle if r["x_benzene"] == 0.6118][0]
val.add("s74-eu-x06", f(r06["x_benzene"], 4))
val.add("s74-eu-T06", f(r06["T"], 2))
assert "101 kPa" in DATA["materials"]["benzene_cyclohexane"]["sle_tsuji"]["conditions"]
val.add("s74-eu-p", "101")
r035 = [r for r in sle if r["x_benzene"] == 0.349][0]
val.add("s74-eu-x035", f(r035["x_benzene"], 3))
val.add("s74-eu-T035", f(r035["T"], 2))
val.add("s74-eu-T035id", f(T_ideal(0.349, dH_bz, Tf_bz), 2))

# Measured freezing points only, each branch joined by straight segments and ending at the
# measured eutectic point (the ideal curves miss the data by up to 16 K near the eutectic and
# crowd the regions; the text and Problem P compare them in numbers).
fig, ax = plt.subplots(figsize=(3.25, 3.0))
mb = sorted([r for r in sle if r["solid"] == "benzene"], key=lambda r: r["x_benzene"])
mc = sorted([r for r in sle if r["solid"] == "cyclohexane"], key=lambda r: r["x_benzene"])
xbz = [eut["x_benzene"]] + [r["x_benzene"] for r in mb]
Tbz = [eut["T"]] + [r["T"] for r in mb]
xcy = [r["x_benzene"] for r in mc] + [eut["x_benzene"]]
Tcy = [r["T"] for r in mc] + [eut["T"]]
ax.plot(xbz, Tbz, color=GARNET, lw=1.3, ls=DASHES[0])
ax.plot(xbz[1:], Tbz[1:], "o", color=GARNET, ms=3.2, clip_on=False, zorder=4)
ax.plot(xcy, Tcy, color=BLUE, lw=1.3, ls=DASHES[1])
ax.plot(xcy[:-1], Tcy[:-1], "s", mfc="white", mec=BLUE, ms=3.2, mew=0.9, clip_on=False, zorder=4)
ax.plot([0, 1], [eut["T"], eut["T"]], color=SLATEB, lw=0.7)
ax.plot([eut["x_benzene"]], [eut["T"]], "D", color=SLATE, ms=4.2, zorder=5)
ax.annotate("eutectic point", xy=(eut["x_benzene"], eut["T"]), xytext=(0.45, 238.0), fontsize=8,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=3))
ax.text(0.45, 275.0, "liquid", ha="center")
ax.text(0.80, 250.0, "liquid +\nsolid benzene", ha="center", fontsize=8, linespacing=1.0)
ax.text(0.025, 239.6, "liquid +\nsolid\ncyclo-\nhexane", ha="left", va="center", fontsize=8,
        linespacing=0.95)
ax.text(0.55, 227.0, "solid benzene + solid cyclohexane", ha="center", va="center", fontsize=8)
ax.set_xlim(0, 1)
ax.set_ylim(223, 284)
ax.set_xlabel("Mole fraction of benzene")
ax.set_ylabel(r"Temperature, $T$/K")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_04_eutectic." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch07_04_eutectic.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Mole fraction of benzene", "Freezing temperature/K", "Solid that freezes out", "Kind"])
    for r in mc + mb:
        w.writerow([f"{r['x_benzene']:.4f}", f"{r['T']:.2f}", r["solid"], "measured"])
    w.writerow([f"{eut['x_benzene']:.4f}", f"{eut['T']:.2f}", "both", "measured eutectic point"])

T_cy_pure = [r for r in mc if r["x_benzene"] == 0][0]["T"]
T_bz_pure = [r for r in mb if r["x_benzene"] == 1][0]["T"]
val.add("s74-f3-alt", (
    "Measured freezing diagram of benzene and cyclohexane: each freezing point falls as the other liquid "
    "is added, down to the eutectic point."))
val.add("s74-f3-long", (
    f"The horizontal axis shows the mole fraction of benzene from 0 to 1, the vertical axis temperature "
    f"from 223 to 284 K. Open squares joined by a dashed line, measured, fall from the freezing point of "
    f"pure cyclohexane at the left edge, near the top of the axis, as benzene is added; here solid "
    f"cyclohexane freezes out. Filled circles joined by a solid line, measured, fall from the freezing "
    f"point of pure benzene at the right edge as cyclohexane is added; here solid benzene freezes out. "
    f"The two lines meet at "
    f"the eutectic point, a diamond at {f(eut['x_benzene'], 3)} benzene and {f(eut['T'], 2)} K, which lies "
    f"on a horizontal line at that temperature. Above the two lines the mixture is liquid; between each "
    f"line and the horizontal line, liquid coexists with one solid; below the horizontal line both solids "
    f"coexist."))

# ---------------------------------------------------------------------------------------
# Road salt: the NaCl-water eutectic
# ---------------------------------------------------------------------------------------
inv = species("NaCl", "invariant_points_archer")
eu_salt = [r for r in inv if "eutectic" in r["equilibrium"]][0]
M_NaCl = species("NaCl", "molar_mass")
m_e = eu_salt["m"]
w_salt = 100 * m_e * M_NaCl / (1000 + m_e * M_NaCl)
val.add("s74-salt-T", f(eu_salt["T"], 2))
val.add("s74-salt-TC", f(eu_salt["T"] - 273.15, 2))
val.add("s74-salt-m", f(m_e, 3))
val.add("s74-salt-w", f(w_salt, 1))
val.add("s74-salt-M", f(M_NaCl, 3))
val.add("s74-salt-mass", sig(m_e * M_NaCl, 4))
val.add("s74-salt-total", sig(1000 + m_e * M_NaCl, 5))

# ---------------------------------------------------------------------------------------
# Exercises
# ---------------------------------------------------------------------------------------
# E1: vapor over x_A = 0.250 at 360 K
e1_x = 0.250
e1_p = e1_x * pA1p + (1 - e1_x) * pB1p
val.add("s74-e1-x", "0.250")
val.add("s74-e1-pA", sig(e1_x * pA1p, 3))
val.add("s74-e1-pB", sig((1 - e1_x) * pB1p, 3))
val.add("s74-e1-p", sig(e1_p, 3))
val.add("s74-e1-y", f(e1_x * pA1p / e1_p, 3))

# E2: lever rule at 360 K and 1 atm, z_A = 0.750, 3.00 mol
x2, y2 = tie_at(360.0)
x2p, y2p = float(f(x2, 3)), float(f(y2, 3))
e2_z, e2_n = 0.800, 3.00
e2_ng = e2_n * (e2_z - x2p) / (y2p - x2p)
val.add("s74-e2-T", "360")
val.add("s74-e2-x", f(x2p, 3))
val.add("s74-e2-y", f(y2p, 3))
val.add("s74-e2-z", "0.800")
val.add("s74-e2-n", "3.00")
val.add("s74-e2-zx", f(e2_z - x2p, 3))
val.add("s74-e2-yz", f(y2p - e2_z, 3))
val.add("s74-e2-yx", f(y2p - x2p, 3))
val.add("s74-e2-ng", sig(e2_ng, 3))
val.add("s74-e2-nl", sig(e2_n - e2_ng, 3))
val.add("s74-e2-nA", sig(e2_n * e2_z, 3))
val.add("s74-e2-chk", sig((e2_n - e2_ng) * x2p + e2_ng * y2p, 3))

# E3: boiling point of x_A = 0.700 at 1 atm by trials on the registry grid
e3_x = 0.700
val.add("s74-e3-x", "0.700")
trials = [355.0, 357.5, 360.0]
for i, T in enumerate(trials):
    pa, pb = float(sig(pA(T), 4)), float(sig(pB(T), 4))
    tot = e3_x * pa + (1 - e3_x) * pb
    val.add(f"s74-e3-T{i}", f(T, 1))
    val.add(f"s74-e3-pA{i}", sig(pa, 4))
    val.add(f"s74-e3-pB{i}", sig(pb, 4))
    val.add(f"s74-e3-p{i}", f(tot, 4))
p355 = e3_x * float(sig(pA(357.5), 4)) + (1 - e3_x) * float(sig(pB(357.5), 4))
p360 = e3_x * float(sig(pA(360.0), 4)) + (1 - e3_x) * float(sig(pB(360.0), 4))
assert p355 < P_ATM < p360
T_lin = 357.5 + 2.5 * (P_ATM - p355) / (p360 - p355)     # full precision (D24)
val.add("s74-e3-num", f(P_ATM - p355, 5))
val.add("s74-e3-den", f(p360 - p355, 4))
val.add("s74-e3-dT", "2.5")
val.add("s74-e3-Tlin", f(T_lin, 1))
val.add("s74-e3-Tbis", f(bubble_T(e3_x), 1))
val.add("s74-e3-y", f(e3_x * pA(bubble_T(e3_x)) / P_ATM, 3))

# P1: theoretical plates from x_A = 0.100 to 0.990
p1_x0, p1_target = 0.100, 0.990
p1_steps, p1_end = stepping(p1_x0, p1_target)
val.add("s74-p1-xstart", f(p1_x0, 3))
val.add("s74-p1-target", f(p1_target, 3))
val.add("s74-p1-n", str(len(p1_steps)))
for i, (x, T, y) in enumerate(p1_steps):
    val.add(f"s74-p1-T{i}", f(T, 1))
    val.add(f"s74-p1-x{i}", f(x, 3))
    val.add(f"s74-p1-y{i}", f(y, 3))
val.add("s74-p1-end", f(p1_end, 3))
P1_N = len(p1_steps)
val.add("s74-p1-n-word", NUM_WORD[P1_N])
# P1 by hand: with the ratio r = pA*/pB* held at its printed 360 K value, each plate multiplies
# x_A/x_B by r, so n plates need r**n >= (target odds)/(feed odds); n = ln(ratio)/ln r, rounded up
r1 = float(sig(pA1p / pB1p, 3))                 # as the challenge states it
odds0 = p1_x0 / (1 - p1_x0)                     # the rest at full precision (D24)
odds_t = p1_target / (1 - p1_target)
q_odds = odds_t / odds0
ln_q, ln_r = math.log(q_odds), math.log(r1)
n_hand = ln_q / ln_r
val.add("s74-p1-oddsB", f(1 - p1_x0, 3))
val.add("s74-p1-oddsTB", f(1 - p1_target, 3))
val.add("s74-p1-odds0", sig(odds0, 3))
val.add("s74-p1-oddsT", sig(odds_t, 3))
val.add("s74-p1-q", sig(q_odds, 3))
val.add("s74-p1-lnq", sig(ln_q, 3))
val.add("s74-p1-lnr", sig(ln_r, 3))
val.add("s74-p1-nhand", sig(n_hand, 3))
N_HAND = math.ceil(n_hand)
val.add("s74-p1-Nhand-word", NUM_WORD[N_HAND])
assert N_HAND == P1_N   # the constant-ratio estimate and the full stepping agree on the count
# the ratio at the first and last boiling temperatures of the stepping, to show how far it drifts
T_hi, T_lo = float(f(p1_steps[0][1], 1)), float(f(p1_steps[-1][1], 1))
val.add("s74-p1-T-hi", f(T_hi, 1))
val.add("s74-p1-T-lo", f(T_lo, 1))
val.add("s74-p1-r-hi", sig(pA(T_hi) / pB(T_hi), 3))
val.add("s74-p1-r-lo", sig(pA(T_lo) / pB(T_lo), 3))

val.write()
print("ch07_04: wrote", len(val.items), "values;", "plates", len(steps), "P1 plates", P1_N,
      "ideal eutectic", round(Te_id, 2), round(xe_id, 4), "T_bub", round(T_bub, 2), "T_dew", round(T_dew, 2))
