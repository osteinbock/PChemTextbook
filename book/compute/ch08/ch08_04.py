"""Section 8.4 Calculating equilibrium compositions: every number, the figure and its data.

Writes compute/out/ch08_04.tex (values for the text, the worked example, the In practice box,
exercises, solutions, alt text and long description) and figures/ch08_04_ammonia.{pdf,svg,csv}.

Registry values used (registry/data.json):
  species.NO2 and N2O4: dHf_298_g, S_298_g (JANAF) for K at 298.15 K (chapter rule);
    janaf_gibbs_table at 350 K (E3).
  species.NH3.janaf_gibbs_table: dGf at 600, 700, 800 K (K of N2 + 3 H2 <=> 2 NH3 = 2 dGf).
  species.CH4, CO, CO2.janaf_gibbs_table, H2O.janaf_gibbs_table_gas and _gas_high: steam
    reforming and water-gas shift at 1000 K, the shift at 600 K, water dissociation at 1500 K.
  species.N2, H2, NH3: Tc, pc (van der Waals a, b by Section 1.4; second virial coefficient
    B = b - a/RT; ln phi = Bp/RT, Section 5.4).
  species.C2H4O2.ionization_goldberg (pK of acetic acid); species.H2O.pKw_iapws_table (25 degC).
  materials.haber_bosch: operating temperature and pressure ranges, world production,
    population share, energy share (added by the 8.4 writer, Royal Society 2020, p. 6).

Chapter rules (packet): dG_r at 298.15 K from dHf and S (dH - T dS), printed to 0.01 kJ mol-1;
K computed from the printed dG_r and printed to two significant figures; above 298.15 K, dG_r
from the JANAF dGf columns, printed the same way. Compositions are computed from K as printed,
so that every printed result follows from the printed inputs. Mole fractions carry two
significant figures (three where the text compares close values).

Registry check (work/ch08/flags_registry.json): N1, the 176 Mt production figure is for 2018 (the
Figure 2 note on p. 6 of the source); the year is set here (PROD_YEAR) and printed with the
number. N2, K is dimensionless: no K is printed with a unit. N3 concerns Kb of ammonia, not used.

Stated assumptions, chosen here once: the converter at 700 K and 200 bar (the chapter's
conditions; Sections 3.3, 5.3, 8.2); the steam reformer example at 1000 K and 1 bar with three
moles of steam per mole of methane (an illustration, not a plant's conditions); the shift
reactor of P1 at 600 K.
"""
import cmath
import csv
import math
import os
import sys
from fractions import Fraction

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                 # J K-1 mol-1
T_STD = 298.15                     # K, exact standard temperature
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLDB = "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch08_04")
MAT = DATA["materials"]["haber_bosch"]


# ---------------------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------------------
def sci(x, n=2):
    """Mantissa and exponent strings of x in scientific notation, mantissa to n figures."""
    e = math.floor(math.log10(abs(x)))
    m = x / 10 ** e
    ms = sig(m, n)
    if float(ms) >= 10:                 # 9.96 -> 10.0: move to the next decade
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


def sci_float(ms, es):
    return float(ms) * 10 ** int(es)


def dgf(sp, T, key="janaf_gibbs_table"):
    for r in DATA["species"][sp][key]["value"]:
        if abs(r["T"] - T) < 1e-9:
            return r["dGf"]
    raise KeyError((sp, T))


def dgf_h2o(T):
    for key in ("janaf_gibbs_table_gas", "janaf_gibbs_table_gas_high"):
        try:
            return dgf("H2O", T, key)
        except KeyError:
            pass
    raise KeyError(T)


def K_from_dG(dG_kJ, T):
    """K from a printed dG_r in kJ mol-1 (string or float)."""
    return math.exp(-float(dG_kJ) * 1000.0 / (R * T))


def bisect(f, lo, hi, tol=1e-9):
    """Root of f in (lo, hi) by bisection; f(lo) and f(hi) differ in sign. Returns root,
    steps and the list of midpoints with the sign of f there (for the printed steps)."""
    flo = f(lo)
    assert flo * f(hi) < 0
    steps, trace = 0, []
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        trace.append((mid, fm))
        if flo * fm <= 0:
            hi = mid
        else:
            lo, flo = mid, fm
        steps += 1
    return 0.5 * (lo + hi), steps, trace


def pct(x):
    return sig(100 * x, 2)


# ---------------------------------------------------------------------------------------
# 1. Dinitrogen tetroxide at 298.15 K (Worked example), chapter rule for K
# ---------------------------------------------------------------------------------------
dH = 2 * species("NO2", "dHf_298_g") - species("N2O4", "dHf_298_g")            # kJ mol-1
dS = 2 * species("NO2", "S_298_g") - species("N2O4", "S_298_g")                 # J K-1 mol-1
dG = dH - T_STD * dS / 1000.0
dG_s = f"{dG:.2f}"
K_n = K_from_dG(dG_s, T_STD)
K_n_s = sig(K_n, 2)
Kn = float(K_n_s)                                   # K as printed, used below
val.add("s84-n-T", f"{T_STD:.2f}")
val.add("s84-n-dG", dG_s)
val.add("s84-n-K", K_n_s)


def n2o4_x(K, p):
    """Fraction dissociated x = xi/mol for 1 mol N2O4 at p (bar): 4 x^2 p = K (1 - x^2)."""
    return math.sqrt(K / (K + 4 * p))


ex_p1, ex_p2 = 1.00, 0.100
for tag, p in (("a", ex_p1), ("b", ex_p2)):
    x = n2o4_x(Kn, p)
    xs = sig(x, 2)
    y = 2 * float(xs) / (1 + float(xs))
    val.add(f"s84-ex-p{tag}", f"{p:.2f}" if p >= 1 else f"{p:.3f}")
    val.add(f"s84-ex-c{tag}", sig(4 * p + Kn, 3))      # coefficient of x^2: 4p/pÂ° + K
    val.add(f"s84-ex-x{tag}", xs)
    val.add(f"s84-ex-pct{tag}", f"{100 * float(xs):.0f}")
    val.add(f"s84-ex-y{tag}", sig(y, 2))
# Your turn: pressure at which half is dissociated, p/pÂ° = K (1 - x^2)/(4 x^2) with x = 1/2
yt_p = Kn * (1 - 0.25) / (4 * 0.25)
val.add("s84-yt-p", sig(yt_p, 2))
# the dissociated fraction rises as the pressure falls, by this factor between 1 and 0.1 bar
assert float(sig(n2o4_x(Kn, ex_p2), 2)) > 2 * float(sig(n2o4_x(Kn, ex_p1), 2))

# ---------------------------------------------------------------------------------------
# 2. Ammonia synthesis: K at 600, 700, 800 K from JANAF; the converter at 700 K, 200 bar
# ---------------------------------------------------------------------------------------
T_C, P_C = 700.0, 200.0                # K, bar: the chapter's converter conditions (stated)
val.add("s84-T", f"{T_C:.0f}")
val.add("s84-p", f"{P_C:.0f}")
K_nh3 = {}
for T in (600.0, 700.0, 800.0):
    dGr = f"{2 * dgf('NH3', T):.2f}"
    ms, es = sci(K_from_dG(dGr, T), 2)
    K_nh3[T] = sci_float(ms, es)
    t = f"{T:.0f}"
    val.add(f"s84-K{t}-dG", dGr)
    val.add(f"s84-K{t}-mant", ms)
    val.add(f"s84-K{t}-exp", es)
val.add("s84-dfG700", f"{dgf('NH3', 700.0):.2f}")
K7 = K_nh3[700.0]


def nh3_x_closed(K, p, a=0.0):
    """Extent x = xi/mol for a feed of 1 mol N2, 3 mol H2 and a mol Ar at p (bar), ideal gases.
    Square root of 4 x^2 (4 + a - 2x)^2 = 27 K p^2 (1 - x)^4 gives
    2x (4 + a - 2x) = s (1 - x)^2 with s = sqrt(27 K) p, a quadratic in x."""
    s = math.sqrt(27 * K) * p
    # (4 + s) x^2 - (2(4 + a) + 2 s) x + s = 0, smaller root in (0, 1)
    A, B, C = 4 + s, -(2 * (4 + a) + 2 * s), s
    x = (-B - math.sqrt(B * B - 4 * A * C)) / (2 * A)
    assert 0 < x < 1
    return x


def y_nh3(x, a=0.0, h=3.0):
    return 2 * x / (1 + h + a - 2 * x)


def lnQ_nh3(x, p, h=3.0, a=0.0):
    """ln of the ideal-gas quotient for a feed of 1 mol N2, h mol H2, a mol Ar."""
    n = 1 + h + a - 2 * x
    return (2 * math.log(2 * x) + 2 * math.log(n) - math.log(1 - x) - 3 * math.log(h - 3 * x)
            - 2 * math.log(p))


def nh3_x_bisect(K, p, h=3.0, a=0.0, tol=1e-9):
    hi = min(1.0, h / 3.0)
    return bisect(lambda x: lnQ_nh3(x, p, h, a) - math.log(K), 1e-300, hi * (1 - 1e-15), tol)


P_LOW = 1.0                            # bar, the contrast case
x200 = nh3_x_closed(K7, P_C)
x1 = nh3_x_closed(K7, P_LOW)
assert abs(nh3_x_bisect(K7, P_C)[0] - x200) < 1e-7
s200 = math.sqrt(27 * K7) * P_C
val.add("s84-cl-s", sig(s200, 3))                     # s = sqrt(27 K) p/pÂ° at 200 bar
s200p = float(sig(s200, 3))
# with the printed s the quadratic (4 + s) x^2 - (8 + 2 s) x + s = 0
A, B, C = 4 + s200p, -(8 + 2 * s200p), s200p
x200p = (-B - math.sqrt(B * B - 4 * A * C)) / (2 * A)
# the quadratic formula simplifies to x = 1 -/+ 2/sqrt(4 + s) (text)
assert abs(x200p - (1 - 2 / math.sqrt(4 + s200p))) < 1e-12
val.add("s84-cl-x2", sig(1 + 2 / math.sqrt(4 + s200p), 3))   # the root above 1
x200_s = sig(x200p, 3)
val.add("s84-cl-x", x200_s)
y200 = y_nh3(float(x200_s))
y200_s = sig(y200, 2)
val.add("s84-y200", y200_s)
val.add("s84-conv200", f"{100 * float(x200_s):.0f}")    # percent of N2 (and H2) converted
x1_s = sig(x1, 3)                       # one precision wherever it is printed (numbers N7)
y1 = y_nh3(float(x1_s))
y1_s = sig(y1, 2)
val.add("s84-x1", x1_s)
val.add("s84-y1", y1_s)
val.add("s84-plow", f"{P_LOW:.0f}")
# (p/p°)^2 between 1 bar and 200 bar, printed as Section 8.2 prints it (s82-q-fac, 4.00 x 10^4)
val.add("s84-pfac-mant", sci((P_C / P_LOW) ** 2, 3)[0])
val.add("s84-pfac-exp", sci((P_C / P_LOW) ** 2, 3)[1])
val.add("s84-yratio", f"{float(y200_s) / float(y1_s):.0f}")
# the general-chemistry "x is small" approximation, 4x(2 - x) = s(1 - x)^2 -> 8x = s
s1 = math.sqrt(27 * K7) * P_LOW
val.add("s84-sm-s1", sig(s1, 3))
val.add("s84-sm-x1", sig(float(sig(s1, 3)) / 8, 3))
val.add("s84-sm-x200", sig(s200p / 8, 3))
assert s200p / 8 > 1
assert abs(x200p - x200) < 2e-3

# inert gas in a 1:3 feed: a mol of argon (stated) keeps both sides perfect squares, so the
# square root still gives a quadratic, 2x(4 + a - 2x) = s(1 - x)^2 (pedagogy P5)
A_AR = 0.40                               # mol argon with 1 mol N2 and 3 mol H2 (stated)
x_ar = nh3_x_closed(K7, P_C, a=A_AR)
assert abs(nh3_x_bisect(K7, P_C, a=A_AR)[0] - x_ar) < 1e-7
y_ar_s = sig(y_nh3(float(sig(x_ar, 3)), a=A_AR), 2)
val.add("s84-ar-a", f"{A_AR:.2f}")
val.add("s84-ar-n0", f"{4 + A_AR:.2f}")   # total amount before reaction, mol
val.add("s84-ar-y", y_ar_s)
assert float(y_ar_s) < float(y200_s)

# the 1:2 feed (less hydrogen): a genuine quartic, solved by bisection
H_Q = 2.0
XQ_HI = min(Fraction(1), Fraction(int(H_Q), 3))     # hydrogen runs out first: 2/3
TOL_Q = 1e-3                                        # stop when the interval is this narrow
# Bisection as the text describes it: the ends are never evaluated (Q is 0 at x = 0 and
# infinite at x = 2/3, so Q - K is negative at the lower end and positive at the upper end);
# each step evaluates Q only at the midpoint.  n steps shrink the interval by 2^n.
lo_q, hi_q, trq = 0.0, float(XQ_HI), []
nq = math.ceil(math.log2((hi_q - lo_q) / TOL_Q))
for _ in range(nq):
    mid = 0.5 * (lo_q + hi_q)
    fm = lnQ_nh3(mid, P_C, h=H_Q) - math.log(K7)    # sign of Q - K (ln is monotonic)
    trq.append((mid, fm))
    if fm > 0:
        hi_q = mid
    else:
        lo_q = mid
xq = 0.5 * (lo_q + hi_q)
width_q = hi_q - lo_q
assert width_q < TOL_Q
xq_true = nh3_x_bisect(K7, P_C, h=H_Q)[0]
assert sig(xq, 3) == sig(xq_true, 3)                 # ten steps already fix the printed figures
val.add("s84-q-h", f"{H_Q:.0f}")
val.add("s84-q-hi", f"{XQ_HI.numerator}/{XQ_HI.denominator}")
# the first three midpoints, with Q above (+) or below (-) K
for i, (mid, fm) in enumerate(trq[:3], 1):
    lnq = fm + math.log(K7)
    qm, qe = sci(math.exp(lnq), 2)
    val.add(f"s84-q-m{i}", sig(mid, 3))
    val.add(f"s84-q-Q{i}-mant", qm)
    val.add(f"s84-q-Q{i}-exp", qe)
    val.add(f"s84-q-side{i}", "above" if fm > 0 else "below")
assert trq[0][1] > 0 and trq[1][1] < 0 and trq[2][1] < 0   # text: above K, then below twice
val.add("s84-q-n", f"{nq}")
val.add("s84-q-2n", f"{2 ** nq}")   # 1024 (four digits ungrouped, D25)
val.add("s84-q-tol", sig(TOL_Q, 1))
wm, we = sci(width_q, 2)
val.add("s84-q-w-mant", wm)
val.add("s84-q-w-exp", we)
xq_s = sig(xq, 3)
val.add("s84-q-x", xq_s)
yq = y_nh3(float(xq_s), h=H_Q)
val.add("s84-q-y", sig(yq, 2))
# check by back-insertion: Q at the printed root against K
Qback = math.exp(lnQ_nh3(float(xq_s), P_C, h=H_Q))
qbm, qbe = sci(Qback, 2)
val.add("s84-q-back-mant", qbm)
val.add("s84-q-back-exp", qbe)
# all four roots of the quartic 4 x^2 (3 - 2x)^2 - K p^2 (1 - x)(2 - 3x)^3 = 0
P1 = np.polynomial.Polynomial([0, 0, 4]) * np.polynomial.Polynomial([3, -2]) ** 2
P2 = K7 * P_C ** 2 * np.polynomial.Polynomial([1, -1]) * np.polynomial.Polynomial([2, -3]) ** 3
roots = (P1 - P2).roots()
real = sorted(r.real for r in roots if abs(r.imag) < 1e-9)
inside = [r for r in real if 0 < r < 2 / 3]
assert len(inside) == 1 and abs(inside[0] - xq_true) < 1e-6
outside = [r for r in real if not 0 < r < 2 / 3]
val.add("s84-q-nreal", {4: "four", 2: "two"}[len(real)])
val.add("s84-q-out", ", ".join(sig(r, 2) for r in outside[:-1]) + ", and " + sig(outside[-1], 2)
        if len(outside) > 2 else " and ".join(sig(r, 2) for r in outside))
print("quartic real roots", real)

# ---------------------------------------------------------------------------------------
# 3. Figure: equilibrium ammonia mole fraction against pressure, 600, 700, 800 K, 1:3 feed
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
PMIN, PMAX = 1.0, 1000.0
p_lo, p_hi = MAT["operating_pressure"]["value"]["low"], MAT["operating_pressure"]["value"]["high"]
t_lo, t_hi = MAT["operating_temperature"]["value"]["low"], MAT["operating_temperature"]["value"]["high"]
pv = np.logspace(0, 3, 61)
curves = {T: np.array([y_nh3(nh3_x_closed(K_nh3[T], p)) for p in pv]) for T in K_nh3}
fig, ax = plt.subplots(figsize=(3.25, 2.5))
ax.axvspan(p_lo, p_hi, color=GOLDB, lw=0, zorder=0)
ax.text(math.sqrt(p_lo * p_hi), 0.97, "industrial\nrange", ha="center", va="top", fontsize=7,
        color=SLATE)
style = {600.0: (GARNET, "-"), 700.0: (BLUE, (0, (5, 2))), 800.0: (DGOLD, (0, (6, 2, 1.5, 2)))}
for T in (600.0, 700.0, 800.0):
    c, ls = style[T]
    ax.plot(pv, curves[T], color=c, ls=ls, lw=1.4, zorder=2)
lab = {600.0: 25.0, 700.0: 45.0, 800.0: 600.0}     # bar: where each label sits on its curve
for T, x in lab.items():
    ax.text(x, y_nh3(nh3_x_closed(K_nh3[T], x)), f"{T:.0f} K", color=style[T][0], fontsize=8,
            ha="center", va="center", zorder=3,
            bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))
ax.plot([P_C], [y_nh3(nh3_x_closed(K7, P_C))], ls="none", marker="o", ms=4.5, mfc=NAVY, mec=NAVY,
        zorder=4)
ax.set_xscale("log")
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
ax.set_xlim(PMIN, PMAX)
ax.set_ylim(0, 1.0)
ax.set_xlabel("Pressure, $p$/bar")
ax.set_ylabel("Ammonia mole fraction, $x$(NH$_3$)")   # v2 (PC-069): x_B for gas mixtures
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch08_04_ammonia." + ext))
plt.close(fig)
pcsv = [1, 2, 5, 10, 20, 50, 100, 150, 200, 300, 500, 1000]
with open(os.path.join(FIG, "ch08_04_ammonia.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Pressure/bar", "x(NH3) at 600 K", "x(NH3) at 700 K", "x(NH3) at 800 K"])
    for p in pcsv:
        w.writerow([f"{p}"] + [f"{y_nh3(nh3_x_closed(K_nh3[T], p)):.4f}" for T in (600.0, 700.0, 800.0)])
yf = {(T, p): sig(y_nh3(nh3_x_closed(K_nh3[T], p)), 2) for T in K_nh3 for p in (1.0, 200.0, 1000.0)}
T_FIG = sorted(K_nh3)                               # 600, 700, 800 K
val.add("s84-fT1", f"{T_FIG[0]:.0f}")
val.add("s84-fT3", f"{T_FIG[-1]:.0f}")
val.add("s84-y200pct", f"{100 * float(y200_s):.0f}")
val.add("s84-f-y600-200", yf[(600.0, 200.0)])
val.add("s84-f-y800-200", yf[(800.0, 200.0)])
val.add("s84-plo", f"{p_lo}")
val.add("s84-phi", f"{p_hi}")
val.add("s84-tlo", f"{t_lo}")
val.add("s84-thi", f"{t_hi}")
val.add("s84-tlo-K", f"{t_lo + 273.15:.0f}")
val.add("s84-thi-K", f"{t_hi + 273.15:.0f}")
val.add("s84-fig-alt", (
    "Graph of equilibrium ammonia mole fraction against pressure on a logarithmic axis: the "
    "fraction rises with pressure and is lower at higher temperature."))
val.add("s84-fig-long", (
    f"The horizontal axis shows the total pressure from 1 to 1000 bar on a logarithmic scale, the "
    f"vertical axis the mole fraction of ammonia from 0 to 1. Three curves, computed for a feed "
    f"of nitrogen and hydrogen in the ratio 1 to 3 treated as ideal gases, rise from near zero at "
    f"1 bar. The solid curve for 600 kelvin lies highest, reaching {yf[(600.0, 200.0)]} at 200 bar "
    f"and {yf[(600.0, 1000.0)]} at 1000 bar. The dashed curve for 700 kelvin reaches "
    f"{yf[(700.0, 200.0)]} at 200 bar, marked by a filled circle, the converter conditions, and "
    f"{yf[(700.0, 1000.0)]} at 1000 bar. The dash-dot curve for 800 kelvin lies lowest, with "
    f"{yf[(800.0, 200.0)]} at 200 bar and {yf[(800.0, 1000.0)]} at 1000 bar. A shaded band from "
    f"{p_lo} to {p_hi} bar marks the pressures of industrial converters."))

# ---------------------------------------------------------------------------------------
# 4. Simultaneous equilibria: steam reforming (1) and water-gas shift (2) at 1000 K, 1 bar
# ---------------------------------------------------------------------------------------
T_R, P_R, STEAM = 1000.0, 1.0, 3.0


def K_sr_wgs(T):
    g1 = f"{dgf('CO', T) - dgf('CH4', T) - dgf_h2o(T):.2f}"
    g2 = f"{dgf('CO2', T) - dgf('CO', T) - dgf_h2o(T):.2f}"
    return g1, g2


# how the two constants move with T (text). Three figures, as Section 8.2 prints the shift K
# (exr-ch08-shf-shift: 4.23 at 800 K; numbers N4 and the editor's brief)
T_TREND = (800.0, 1200.0)
val.add("s84-r-Tlo", f"{T_TREND[0]:.0f}")
val.add("s84-r-Thi", f"{T_TREND[1]:.0f}")
for Tt in T_TREND:
    ga, gb = K_sr_wgs(Tt)
    km, ke = sci(K_from_dG(ga, Tt), 3)
    val.add(f"s84-r-K1-{Tt:.0f}-mant", km)
    val.add(f"s84-r-K1-{Tt:.0f}-exp", ke)
    val.add(f"s84-r-K2-{Tt:.0f}", sig(K_from_dG(gb, Tt), 3))
g1, g2 = K_sr_wgs(T_R)
K1 = float(sig(K_from_dG(g1, T_R), 2))
K2 = float(sig(K_from_dG(g2, T_R), 2))
val.add("s84-r-T", f"{T_R:.0f}")
val.add("s84-r-p", f"{P_R:.0f}")
val.add("s84-r-steam", f"{STEAM:.0f}")
val.add("s84-r-n0tot", f"{1 + STEAM:.0f}")     # mol of feed: 1 mol CH4 plus the steam
val.add("s84-r-dG1", g1)
val.add("s84-r-dG2", g2)
val.add("s84-r-K1", sig(K1, 2))
val.add("s84-r-K2", sig(K2, 2))


def ref_amounts(x1, x2, steam=STEAM):
    return {"CH4": 1 - x1, "H2O": steam - x1 - x2, "CO": x1 - x2, "H2": 3 * x1 + x2, "CO2": x2}


def g_sr(x1, x2, p=P_R, steam=STEAM):
    n = ref_amounts(x1, x2, steam)
    nt = 1 + steam + 2 * x1
    return (math.log(n["CO"]) + 3 * math.log(n["H2"]) - math.log(n["CH4"]) - math.log(n["H2O"])
            + 2 * math.log(p / nt) - math.log(K1))


def g_wgs(x1, x2, steam=STEAM, K=None):
    n = ref_amounts(x1, x2, steam)
    return (math.log(n["CO2"]) + math.log(n["H2"]) - math.log(n["CO"]) - math.log(n["H2O"])
            - math.log(K2 if K is None else K))


def x2_of_x1(x1):
    """Inner bisection: the shift extent at a trial reforming extent; 0 < x2 < x1 (CO >= 0)."""
    hi = min(x1, STEAM - x1)
    return bisect(lambda x2: g_wgs(x1, x2), hi * 1e-12, hi * (1 - 1e-12), 1e-12)[0]


r1, n_outer, _ = bisect(lambda x1: g_sr(x1, x2_of_x1(x1)), 1e-9, 1 - 1e-12, 1e-10)
r2 = x2_of_x1(r1)
print("reformer root", r1, r2)
def both(v):
    try:
        return [g_sr(v[0], v[1]), g_wgs(v[0], v[1])]
    except ValueError:                 # a trial step outside the allowed region
        return [1e3, 1e3]


fs = fsolve(both, [0.9 * r1, 0.9 * r2])          # cross-check with a library routine
assert abs(fs[0] - r1) < 1e-6 and abs(fs[1] - r2) < 1e-6
r1s, r2s = sig(r1, 3), sig(r2, 3)      # both extents to three figures (numbers N1)
val.add("s84-r-x1", r1s)
val.add("s84-r-x2", r2s)
nr = ref_amounts(float(r1s), float(r2s))
ntot = 1 + STEAM + 2 * float(r1s)
val.add("s84-r-ntot", sig(ntot, 3))
for sp in nr:
    val.add(f"s84-r-y-{sp.lower()}", sig(nr[sp] / ntot, 2))
val.add("s84-r-ch4-left", f"{100 * nr['CH4']:.1f}")       # percent of the methane left
val.add("s84-r-h2-per-ch4", sig(nr["H2"] / 1.0, 3))        # mol H2 per mol CH4 fed
# back-insertion check with the printed extents
q1 = math.exp(g_sr(float(r1s), float(r2s)) + math.log(K1))
q2 = math.exp(g_wgs(float(r1s), float(r2s)) + math.log(K2))
val.add("s84-r-Q1", sig(q1, 2))
val.add("s84-r-Q2", sig(q2, 2))
val.add("s84-r-nouter", f"{n_outer}")
# reforming alone (no shift), for the coupling sentence: x2 = 0
ra1 = bisect(lambda x1: (math.log(x1) + 3 * math.log(3 * x1) - math.log(1 - x1)
                         - math.log(STEAM - x1) + 2 * math.log(P_R / (1 + STEAM + 2 * x1))
                         - math.log(K1)), 1e-9, 1 - 1e-12, 1e-12)[0]
val.add("s84-r-alone-left", f"{100 * (1 - ra1):.1f}")       # percent of methane left
val.add("s84-r-alone-h2", sig(3 * float(sig(ra1, 3)), 3))   # mol H2 per mol CH4
print("reforming alone:", ra1)
print("reformer 1000 K 1 bar:", r1, r2, nr, q1, q2)


def reform_alone(p):
    return bisect(lambda x1: (math.log(x1) + 3 * math.log(3 * x1) - math.log(1 - x1)
                              - math.log(STEAM - x1) + 2 * math.log(p / (1 + STEAM + 2 * x1))
                              - math.log(K1)), 1e-9, 1 - 1e-12, 1e-12)[0]


# at 10 bar: pressure opposes reforming, and there the shift pulls the reforming forward
# (science S6: at 1 bar the shift leaves slightly more methane, at 10 bar less)
P_R10 = 10.0
rr1 = bisect(lambda x1: g_sr(x1, x2_of_x1(x1), p=P_R10), 1e-9, 1 - 1e-12, 1e-10)[0]
ra10 = reform_alone(P_R10)
val.add("s84-r-p10", f"{P_R10:.0f}")
val.add("s84-r-ch4-left10", f"{100 * (1 - rr1):.1f}")
val.add("s84-r-alone-left10", f"{100 * (1 - ra10):.1f}")
assert (1 - ra1) < nr["CH4"] and (1 - ra10) > (1 - rr1)
print(f"  at {P_R10} bar: x1 = {rr1:.4f}, CH4 left {1 - rr1:.4f}; alone {1 - ra10:.4f}")

# ---------------------------------------------------------------------------------------
# 5. Nonideal gases at the converter: fugacity coefficients from van der Waals B (estimate)
# ---------------------------------------------------------------------------------------
R_L = R / 100.0                                   # L bar K-1 mol-1


def vdw_B(gas, T):
    Tc, pc = species(gas, "Tc"), species(gas, "pc")
    b = R_L * Tc / (8 * pc)
    a = 27 * R_L ** 2 * Tc ** 2 / (64 * pc)
    return b - a / (R_L * T)                      # L mol-1


def phis(T, p):
    out = {}
    for g in ("N2", "H2", "NH3"):
        B = vdw_B(g, T)
        Bcm = float(sig(B * 1000.0, 2))           # printed B in cm3 mol-1
        out[g] = (Bcm, math.exp(Bcm / 1000.0 * p / (R_L * T)))
    return out


ph = phis(T_C, P_C)
for g, (Bcm, phi) in ph.items():
    val.add(f"s84-fug-B-{g.lower()}", f"{Bcm:g}" if Bcm > 0 else f"{-Bcm:g}")
    val.add(f"s84-fug-phi-{g.lower()}", sig(phi, 3))
phi_p = {g: float(sig(ph[g][1], 3)) for g in ph}
Kphi = phi_p["NH3"] ** 2 / (phi_p["N2"] * phi_p["H2"] ** 3)
Kphi_s = sig(Kphi, 2)
val.add("s84-fug-Kphi", Kphi_s)
Kid = K7 / float(Kphi_s)                          # what the ideal-gas quotient must now reach
xf = nh3_x_closed(Kid, P_C)
yfug = y_nh3(xf)
val.add("s84-fug-y", sig(yfug, 2))
val.add("s84-fug-inv", sig(1 / float(Kphi_s), 2))
assert ph["NH3"][0] < 0 < ph["N2"][0] and ph["H2"][0] > 0
print("fugacity:", ph, Kphi, yfug)

# ---------------------------------------------------------------------------------------
# 6. In practice: Haber-Bosch numbers
# ---------------------------------------------------------------------------------------
# flags_registry N1: the 176 Mt figure is for 2018 (source p. 6, Figure 2 note); the year is
# read from materials.haber_bosch.world_ammonia_production_year (added by the 8.4 editor)
val.add("s84-prod", f"{MAT['world_ammonia_production']['value']}")
val.add("s84-prod-year", f"{MAT['world_ammonia_production_year']['value']}")
val.add("s84-energy-pct", f"{100 * MAT['energy_share']['value']:.1f}")
val.add("s84-nh3-Tc", sig(species('NH3', 'Tc'), 3))           # K, measured (Section 1.4); three figures in prose (D24)
assert MAT["population_fed_share"]["value"] == 0.5    # printed in words, "about half"
# chapter editor (flag C21): the history years reach the text through \val, checked against the
# registry's sourced statement (history.bosch-basf-oppau-1913)
HIST = DATA["history"]["bosch-basf-oppau-1913"]["statement"]
for key, year in (("s84-hist-bosch", "1908"), ("s84-hist-plant", "1913")):
    assert year in HIST, (key, year)
    val.add(key, year)

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 (set up only): 2 SO2 + O2 <=> 2 SO3 with 2 mol SO2, 1 mol O2 and 4 mol N2 (stated feed)
E1_FEED = {"SO2": 2, "O2": 1, "N2": 4}           # mol (stated feed)
val.add("s84-e1-so2", f"{E1_FEED['SO2']}")
val.add("s84-e1-o2", f"{E1_FEED['O2']}")
val.add("s84-e1-n2", f"{E1_FEED['N2']}")
val.add("s84-e1-tot", f"{sum(E1_FEED.values())}")
assert E1_FEED["SO2"] / 2 == E1_FEED["O2"] / 1     # both reactants run out at x = 1 (solution)

# E5 (set up only, two extents; pedagogy P6): methanol from carbon dioxide,
# CO + 2 H2 <=> CH3OH (1) and CO2 + H2 <=> CO + H2O (2), feed 1 mol CO2 and 3 mol H2 (stated)
E5_FEED = {"CO2": 1, "H2": 3}
val.add("s84-e5-co2", f"{E5_FEED['CO2']}")
val.add("s84-e5-h2", f"{E5_FEED['H2']}")
val.add("s84-e5-tot", f"{sum(E5_FEED.values())}")
assert E5_FEED["H2"] == 3 * E5_FEED["CO2"]      # solution: 2 xi1 + xi2 <= 3 xi2 <= n(H2)(0)

# E2: 2 H2O <=> 2 H2 + O2 at 1500 K and 1 bar; 1 mol H2O; small-extent approximation
T_E2 = 1500.0
P_E2 = 1.0
e2_dfG = f"{-dgf_h2o(T_E2):.2f}"                  # printed magnitude (exercise)
g_e2 = f"{2 * float(e2_dfG):.2f}"                 # from the printed value (numbers N2)
m2, e2 = sci(K_from_dG(g_e2, T_E2), 3)                 # v2 (D24): three figures, so that K/4 follows
K_e2 = K_from_dG(g_e2, T_E2)                     # v2 (D24, PC-031): K unrounded, rounded once at display
xi_e2 = (K_e2 / 4) ** (1 / 3)
xi_e2m, xi_e2e = sci(xi_e2, 2)
xi_e2p = sci_float(xi_e2m, xi_e2e)
val.add("s84-e2-T", f"{T_E2:.0f}")
val.add("s84-e2-p", f"{P_E2:.0f}")
val.add("s84-e2-dG", g_e2)
val.add("s84-e2-dfG", e2_dfG)                            # magnitude; printed with a minus sign
val.add("s84-e2-K-mant", m2)
val.add("s84-e2-K-exp", e2)
val.add("s84-e2-K4-mant", sci(K_e2 / 4, 2)[0])
val.add("s84-e2-K4-exp", sci(K_e2 / 4, 2)[1])
val.add("s84-e2-xi-mant", xi_e2m)
val.add("s84-e2-xi-exp", xi_e2e)
fr_m, fr_e = sci(2 * xi_e2, 2)                     # fraction of the water dissociated
val.add("s84-e2-fr-mant", fr_m)
val.add("s84-e2-fr-exp", fr_e)
# exact solution, for the check: 4 xi^3 = K (1 - 2 xi)^2 (1 + xi)
xi_ex = bisect(lambda z: 4 * z ** 3 - K_e2 * (1 - 2 * z) ** 2 * (1 + z), 0, 0.5, 1e-16)[0]
val.add("s84-e2-dev", sig(abs(xi_ex / xi_e2 - 1) * 100, 1))   # percent

# E3: N2O4 at 350 K and 1.00 bar, dG_r from the JANAF dGf columns
T_E3 = 350.0
g_e3 = f"{2 * dgf('NO2', T_E3) - dgf('N2O4', T_E3):.2f}"
K_e3 = float(sig(K_from_dG(g_e3, T_E3), 2))
x_e3 = sig(n2o4_x(K_e3, 1.0), 2)
val.add("s84-e3-T", f"{T_E3:.0f}")
val.add("s84-e3-dG", g_e3)
val.add("s84-e3-dfG-no2", f"{dgf('NO2', T_E3):.3f}")
val.add("s84-e3-dfG-n2o4", f"{dgf('N2O4', T_E3):.3f}")
val.add("s84-e3-K", sig(K_e3, 2))
val.add("s84-e3-c", sig(K_e3 + 4, 3))
val.add("s84-e3-x", x_e3)
val.add("s84-e3-y", sig(2 * float(x_e3) / (1 + float(x_e3)), 2))

# E4: ammonia at 700 K and 200 bar with a 1:4 feed, against 1:3 and 1:2
xe4, ne4, _ = nh3_x_bisect(K7, P_C, h=4.0)
xe4_s = sig(xe4, 3)
val.add("s84-e4-h", "4")
val.add("s84-e4-x", xe4_s)
val.add("s84-e4-y", sig(y_nh3(float(xe4_s), h=4.0), 2))
val.add("s84-e4-hi", f"{min(1.0, 4.0 / 3.0):g}")       # nitrogen runs out first
# the 1:3 feed has the largest fraction (ideal gases), checked on a fine grid
ys = {h: y_nh3(nh3_x_bisect(K7, P_C, h=h)[0], h=h) for h in np.arange(2.0, 4.01, 0.05)}
assert abs(max(ys, key=ys.get) - 3.0) < 0.06
assert float(sig(y_nh3(float(xe4_s), h=4.0), 2)) <= float(y200_s)

# P1: water-gas shift at 600 K on the reformer gas (methane carried along unchanged)
T_P1 = 600.0
g_p1 = f"{dgf('CO2', T_P1) - dgf('CO', T_P1) - dgf_h2o(T_P1):.2f}"
K_p1 = float(sig(K_from_dG(g_p1, T_P1), 3))      # three figures, as Section 8.2 prints it (28.4)
n0 = {k: float(sig(v, 3)) for k, v in nr.items()}
# printed feed amounts (mol per mol of methane fed): CO, H2O, H2, CO2
for k in ("CO", "H2O", "H2", "CO2", "CH4"):
    val.add(f"s84-p1-n-{k.lower()}", sig(nr[k], 3))


def g_p1f(z):
    return (math.log((n0["CO2"] + z) * (n0["H2"] + z)) - math.log((n0["CO"] - z) * (n0["H2O"] - z))
            - math.log(K_p1))


# quadratic (K - 1) z^2 - [K (CO + H2O) + CO2 + H2] z + K CO H2O - CO2 H2 = 0
qa = K_p1 - 1
qb = -(K_p1 * (n0["CO"] + n0["H2O"]) + n0["CO2"] + n0["H2"])
qc = K_p1 * n0["CO"] * n0["H2O"] - n0["CO2"] * n0["H2"]
zs = sorted([(-qb - math.sqrt(qb * qb - 4 * qa * qc)) / (2 * qa),
             (-qb + math.sqrt(qb * qb - 4 * qa * qc)) / (2 * qa)])
lo_z, hi_z = -min(n0["CO2"], n0["H2"]), min(n0["CO"], n0["H2O"])
zin = [z for z in zs if lo_z < z < hi_z]
assert len(zin) == 1
z = zin[0]
assert abs(bisect(g_p1f, lo_z + 1e-12, hi_z - 1e-12, 1e-12)[0] - z) < 1e-8
val.add("s84-p1-T", f"{T_P1:.0f}")
val.add("s84-p1-dG", g_p1)
val.add("s84-p1-K", sig(K_p1, 3))
val.add("s84-p1-qa", sig(qa, 3))
val.add("s84-p1-qb", sig(-qb, 3))
val.add("s84-p1-qc", sig(qc, 3))
val.add("s84-p1-zout", sig([w for w in zs if w != z][0], 2))
zp = float(sig(z, 3))                          # printed extent of the shift
val.add("s84-p1-z", sig(z, 3))
val.add("s84-p1-co-left", f"{n0['CO'] - zp:.3f}")
val.add("s84-p1-co-pct", f"{100 * zp / n0['CO']:.0f}")
val.add("s84-p1-h2", f"{n0['H2'] + zp:.2f}")
val.add("s84-p1-hi", sig(hi_z, 3))
print("P1:", K_p1, n0, z, zs)

# P2: the fugacity estimate at 700 K and 300 bar
P_P2 = 300.0
ph2 = phis(T_C, P_P2)
RT_L = float(sig(R_L * T_C, 4))                     # printed RT in L bar mol-1
php2 = {}
for g, (Bcm, phi) in ph2.items():
    lnphi = float(sig(Bcm / 1000.0 * P_P2 / RT_L, 2))    # from the printed B (text) and RT
    val.add(f"s84-p2-lnphi-{g.lower()}", sig(lnphi, 2))
    php2[g] = float(sig(math.exp(lnphi), 3))
    val.add(f"s84-p2-phi-{g.lower()}", sig(php2[g], 3))
Kphi2 = sig(php2["NH3"] ** 2 / (php2["N2"] * php2["H2"] ** 3), 2)
val.add("s84-p2-p", f"{P_P2:.0f}")
val.add("s84-p2-RT", sig(R_L * T_C, 4))
val.add("s84-p2-Kphi", Kphi2)


def x_from_s(s):
    """Root in (0, 1) of (4 + s) x^2 - (8 + 2s) x + s = 0 (1:3 feed)."""
    A_, B_ = 4 + s, -(8 + 2 * s)
    return (-B_ - math.sqrt(B_ * B_ - 4 * A_ * s)) / (2 * A_)


s_id = sig(math.sqrt(27 * K7) * P_P2, 3)
val.add("s84-p2-s-id", s_id)
val.add("s84-p2-x-id", sig(x_from_s(float(s_id)), 3))
val.add("s84-p2-y-id", sig(y_nh3(float(sig(x_from_s(float(s_id)), 3))), 2))
Kid2m, Kid2e = sci(K7 / float(Kphi2), 2)
Kid2 = sci_float(Kid2m, Kid2e)
val.add("s84-p2-Keff-mant", Kid2m)
val.add("s84-p2-Keff-exp", Kid2e)
# v2 (PC-236): K/K_phi is the quotient with the pressure factor (p°/p)^2; the mole-fraction quotient
# itself is (K/K_phi)(p/p°)^2
val.add("s84-p2-Qx", sig(Kid2 * P_P2 ** 2, 2))   # from the printed K/K_phi, as s below
s_re = sig(math.sqrt(27 * Kid2) * P_P2, 3)
val.add("s84-p2-s-re", s_re)
val.add("s84-p2-x-re", sig(x_from_s(float(s_re)), 3))
val.add("s84-p2-y-re", sig(y_nh3(float(sig(x_from_s(float(s_re)), 3))), 2))

# P3: acetic acid at 1.0e-6 mol kg-1, 25 degC: cubic with water's own ions
# chapter editor (flag C2): pKa to two decimals and Ka from that printed value, as Section 8.3
pK = float(f'{DATA["species"]["C2H4O2"]["ionization_goldberg"]["value"]["pK"]:.2f}')   # 4.76
T_P3 = 25                                           # degC (stated), a row of the IAPWS table
pKw = [r["pKw"] for r in DATA["species"]["H2O"]["pKw_iapws_table"]["value"] if r["t"] == T_P3][0]
Ka_m, Ka_e = sci(10 ** -pK, 3)                      # v2 (D24, PC-031): full precision, shown with a guard digit
Ka = 10 ** -pK
Kw_m, Kw_e = sci(10 ** -pKw, 3)
Kw = 10 ** -pKw
# 1.0e-7 mol kg-1, low enough that water's own ions change the pH (science S8)
cA = 1.0e-7
val.add("s84-p3-c-mant", sci(cA, 2)[0])
val.add("s84-p3-c-exp", sci(cA, 2)[1])
val.add("s84-p3-pK", f"{pK}")
val.add("s84-p3-pKw", f"{pKw}")
val.add("s84-p3-t", f"{T_P3}")
val.add("s84-p3-Ka-mant", Ka_m)
val.add("s84-p3-Ka-exp", Ka_e)
val.add("s84-p3-Kw-mant", Kw_m)
val.add("s84-p3-Kw-exp", Kw_e)
h_approx = math.sqrt(Ka * cA)
val.add("s84-p3-ha-mant", sci(h_approx, 3)[0])
val.add("s84-p3-ha-exp", sci(h_approx, 3)[1])
val.add("s84-p3-pHa", f"{-math.log10(h_approx):.2f}")    # v2 (D24, PC-031): unrounded


def cubic(hh):
    return hh ** 3 + Ka * hh ** 2 - (Ka * cA + Kw) * hh - Ka * Kw


hroot, nh, _ = bisect(lambda u: cubic(10 ** u), -9.0, -5.0, 1e-9)   # bisect on log10 h
hh = 10 ** hroot
hm, he = sci(hh, 3)
val.add("s84-p3-h-mant", hm)
val.add("s84-p3-h-exp", he)
val.add("s84-p3-pH", f"{-math.log10(hh):.2f}")          # v2 (D24, PC-031): unrounded root
frac_ion = Ka / (Ka + hh)
val.add("s84-p3-ion-pct", f"{100 * frac_ion:.0f}")
oh = Kw / hh
val.add("s84-p3-oh-mant", sci(oh, 2)[0])
val.add("s84-p3-oh-exp", sci(oh, 2)[1])
# share of the hydrogen ion that water supplies (equal to the hydroxide ion), percent
val.add("s84-p3-water-pct", f"{100 * oh / hh:.0f}")
# without water's ions: the weak-acid quadratic h^2 + Ka h - Ka c = 0
h_nw = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * cA)) / 2
val.add("s84-p3-pH-nowater", f"{-math.log10(h_nw):.2f}")
assert h_approx > cA                                # part (a): more H+ than the acid holds
assert abs(-math.log10(h_nw) + math.log10(sci_float(hm, he))) > 0.1   # water's ions matter
print("P3:", Ka, Kw, h_approx, hh, -math.log10(hh), frac_ion)

val.write()
print("values written:", len(val.items))
