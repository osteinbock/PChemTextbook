"""Section 4.1 Spontaneous change and molecular arrangements: every number, figure and answer.

Editor, 2026-11-12: rounding with the shared sig() of compute/registry.py (the local copy is
gone; no printed value changed); totals in the Worked example and Your turn are the sums of
the printed terms (numbers flag N1); log10 2 printed to five decimals in P2 (N3); signed
freezer temperature (N5); finer CSV near the peak for N = 1000 (N7); P2(a) asks for one given
half, as P2(c) does (pedagogy P15).

Writes compute/out/ch04_01.tex (values for the text, boxes, table, exercises, solutions, alt
text and long descriptions), figures/ch04_01_microstates.{pdf,svg,csv} (the narrowing of the
distribution of microstates) and figures/src/ch04_01_values.tex (the counts drawn into the
TikZ schematic of four molecules in two halves).

Registry inputs: k_B and N_A (R = k_B N_A, exact); the zero of the Celsius scale; the measured
standard combustion enthalpy of methane; the combustion enthalpy and molar mass of glucose;
formation enthalpies of KCl(s), K+(aq) and Cl-(aq); the molar mass, liquid heat capacity and
saturation enthalpies of water; the molar mass of argon.

Counting model: N distinguishable molecules of an ideal gas in a box of two equal halves; every
one of the 2^N arrangements is equally probable. Counts and probabilities are exact integers and
fractions (math.comb); the plotted curves use the log-gamma function for large N.

Chosen conditions (temperatures, amounts, heats) are set here, once, and reach the text through
\\val like every computed result. A temperature converted from degrees Celsius keeps the decimal
places of its input (formatting.md section 7) and is used in the arithmetic as printed, so the
printed steps reproduce the printed answers. Products and quotients are rounded to the
significant figures of the least precise factor; sums and differences to the decimal place of
the least precise term.

Registry check flags (work/ch04/flags_registry.json): N1 (supercooled water) and the copper
blocks concern examples this section does not use (freezing and finite bodies belong to 4.2);
N2, N3, N8, N9 concern 4.3 and N4-N7, N10 concern 4.2 and 4.4 data that this script does not
read. No value used here is affected.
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

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

R = gas_constant()                  # J K-1 mol-1 (exact: k_B N_A)
KB = const("k_B")                   # J K-1
NA = const("N_A")                   # mol-1
T0 = DATA["standards"]["T_celsius_zero"]["value"]      # K, zero of the Celsius scale
LN2 = math.log(2)

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"


def dp(x, d):
    """x rounded to d decimal places (sums and differences), sign kept."""
    return f"{round(x, d):.{d}f}"


def sci(x, n=3):
    """(mantissa, exponent) strings of x in scientific notation with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = round(x / 10 ** e, n - 1)
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}", f"{e}"


def sci_log10(lg, n=3):
    """Mantissa and exponent of 10**lg for a base-10 logarithm lg too large for a float."""
    e = int(math.floor(lg))
    m = round(10 ** (lg - e), n - 1)
    if m >= 10:
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}", f"{e}"


def kelvin(theta):
    """Celsius temperature (integer degrees) to kelvin with the same decimal places (none)."""
    return round(theta + T0)


def kelvin1(theta):
    """Celsius temperature with one decimal to kelvin with one decimal, rounded half up."""
    from decimal import Decimal, ROUND_HALF_UP
    return float((Decimal(str(theta)) + Decimal(str(T0))).quantize(Decimal("0.1"),
                                                                   rounding=ROUND_HALF_UP))


val = Values("ch04_01")


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def add_sci_log(key, lg, n=3):
    m, e = sci_log10(lg, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)


def p_near(N, lo=0.45, hi=0.55):
    """Exact probability that the fraction in the left half lies in [lo, hi]."""
    k = sum(math.comb(N, n) for n in range(N + 1) if lo - 1e-12 <= n / N <= hi + 1e-12)
    return k / 2 ** N


def w_rel(N, n):
    """W(n)/W(N/2) for real-valued n (log-gamma), N even."""
    lg = math.lgamma
    return math.exp(2 * lg(N / 2 + 1) - lg(n + 1) - lg(N - n + 1))


# ---------------------------------------------------------------------------------------
# Lead: probability that all molecules of a mole of gas are in one given half (or flask)
# ---------------------------------------------------------------------------------------
LOG2 = math.log10(2)
mole_lg = NA * LOG2                                   # 1/P = 2^N_A = 10^(N_A log10 2)
add_sci("s41-mole-lg", mole_lg)                       # 1.81 x 10^23
val.add("s41-log2", sig(LOG2, 3))                     # 0.301
add_sci("s41-NA", NA, 4)                              # 6.022 x 10^23

# ---------------------------------------------------------------------------------------
# The direction of change: coffee and room; potassium chloride dissolving
# ---------------------------------------------------------------------------------------
# Chapter editor 2026-11-12 (chapter flag C1): the cup and the room are stated as Section 4.2
# states them, 80.0 and 20.0 degC (353.2 K, 293.2 K), so the chapter prints one cup.
COFFEE_C, ROOM_C = 80.0, 20.0                         # degrees Celsius (chosen), one decimal
T_COFFEE, T_ROOM = kelvin1(COFFEE_C), kelvin1(ROOM_C)  # 353.2 K, 293.2 K
val.add("s41-coffee-theta", f"{COFFEE_C:.1f}")
val.add("s41-room-theta", f"{ROOM_C:.1f}")
val.add("s41-coffee-T", f"{T_COFFEE:.1f}")
val.add("s41-room-T", f"{T_ROOM:.1f}")
dH_kcl = (species("K+", "dHf_298_aq") + species("Cl-", "dHf_298_aq")
          - species("KCl", "dHf_298_s"))              # kJ mol-1, +17.464
val.add("s41-kcl-dH", dp(dH_kcl, 2))                  # 2 decimals: least precise term (ions)

# ---------------------------------------------------------------------------------------
# Four molecules in two halves (figure, Math note, probabilities)
# ---------------------------------------------------------------------------------------
N4 = 4
W4 = {n: math.comb(N4, n) for n in range(N4 + 1)}    # by number in the left half
val.add("s41-four-total", f"{2 ** N4}")
for n in range(N4 + 1):
    val.add(f"s41-four-w{n}", f"{W4[n]}")
assert sum(W4.values()) == 2 ** N4
val.add("s41-mn-fact4", f"{math.factorial(4)}")
val.add("s41-mn-fact2", f"{math.factorial(2)}")
val.add("s41-mn-den", f"{math.factorial(2) * math.factorial(2)}")
assert math.factorial(4) // (math.factorial(2) ** 2) == W4[2]
val.add("s41-four-p-all", f"{W4[4] / 2 ** N4:.4f}")   # exact: 0.0625
val.add("s41-four-p-even", f"{W4[2] / 2 ** N4:.3f}")  # exact: 0.375
assert W4[4] / 16 == 0.0625 and W4[2] / 16 == 0.375

# ---------------------------------------------------------------------------------------
# Table: total microstates, probability all on the left, probability 0.45-0.55 on the left
# ---------------------------------------------------------------------------------------
TAB_N = [4, 10, 100, 1000]
for N in TAB_N:
    k = f"s41-tab-{N}"
    tot = 2 ** N
    if tot < 10000:
        val.add(k + "-W", f"{tot}")
    else:
        add_sci_log(k + "-W", N * LOG2)
    if N == 4:
        val.add(k + "-pall", f"{1 / tot:.4f}")       # exact decimal, 0.0625
    else:
        add_sci_log(k + "-pall", -N * LOG2)
    val.add(k + "-pnear", f"{p_near(N):.4f}")
val.add("s41-near-lo", "0.45")
val.add("s41-near-hi", "0.55")
val.add("s41-ten-w-even", f"{math.comb(10, 5)}")
val.add("s41-ten-total", f"{2 ** 10}")
# two flasks, ten molecules: all in one flask or the other, 2 of 1024 arrangements
val.add("s41-ten-snap", f"{2 ** 10 // 2}")            # one snapshot in 512

# ---------------------------------------------------------------------------------------
# Figure: W(N_L)/W(N/2) against N_L/N for N = 10 and N = 1000 (N = 100 is in the table)
# ---------------------------------------------------------------------------------------
FIG_N = [10, 100, 1000]


def frac_where(N, level):
    """Distance in N_L/N from 1/2 at which W/W(N/2) falls to level (continuous log-gamma)."""
    lo, hi = N / 2, float(N)
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if w_rel(N, mid) > level:
            lo = mid
        else:
            hi = mid
    return (0.5 * (lo + hi)) / N - 0.5


hw = {N: frac_where(N, 0.5) for N in FIG_N}
val.add("s41-hw-10", sig(hw[10], 2))
val.add("s41-hw-1000", sig(hw[1000], 2))
val.add("s41-hw-ratio", sig(hw[10] / hw[1000], 2))
# a hundredfold increase in N narrows the peak tenfold (1/sqrt(N)), within 5 percent at N = 10
assert abs(hw[10] / hw[1000] / 10 - 1) < 0.05
assert abs(hw[100] / hw[1000] / math.sqrt(10) - 1) < 0.01

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
fig, ax = plt.subplots(figsize=(3.25, 2.3))
x10 = np.arange(0, 11) / 10
y10 = [math.comb(10, n) / math.comb(10, 5) for n in range(11)]
ax.plot(x10, y10, color=GARNET, lw=1.3, marker="o", ms=3.2)
n1000 = np.arange(0, 1001)
ax.plot(n1000 / 1000, [w_rel(1000, float(n)) for n in n1000], color=BLUE, lw=1.4,
        ls=(0, (5, 2)))
# direct labels: N = 10 outside its curve, N = 1000 between the spike and the N = 10 curve
ax.text(0.5 - hw[10] - 0.04, 0.5, r"$N$ = 10", color=GARNET, ha="right", va="center")
ax.text(0.56, 0.25, r"$N$ = 1000", color=BLUE, ha="left", va="center")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1.08)
ax.set_xlabel(r"Fraction in the left half, $N_\mathrm{L}/N$")
ax.set_ylabel(r"Relative count, $W/W_\mathrm{even}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch04_01_microstates." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch04_01_microstates.csv"), "w", newline="", encoding="utf-8") as fh:
    wcsv = csv.writer(fh)
    wcsv.writerow(["Molecules N", "Number in left half", "Fraction in left half",
                   "W relative to the even split"])
    # N = 1000: every molecule for fractions 0.40 to 0.60, where the peak is; every 25 outside
    rows = [(10, n) for n in range(11)] + [(1000, n) for n in range(1001)
                                           if 400 <= n <= 600 or n % 25 == 0]
    for N, n in rows:
        r = math.comb(N, n) / math.comb(N, N // 2)
        wcsv.writerow([N, n, f"{n / N:.3f}", f"{r:.3e}" if r < 1e-3 else f"{r:.4f}"])

edge = frac_where(1000, 1e-3)                         # W below 1/1000 of its peak beyond this
val.add("s41-fig-alt", (
    "Graph of relative numbers of microstates against the fraction in the left half: a broad "
    "peak at one half for 10 molecules, a narrow spike for 1000."))
val.add("s41-fig-long", (
    "The horizontal axis shows the fraction of the molecules that are in the left half, from 0 "
    "to 1, and the vertical axis the number of microstates divided by its value at the even "
    "split, from 0 to 1. Both curves peak at 1 at a fraction of one half. The solid curve for 10 "
    "molecules, with circles at the eleven possible fractions, is broad: it falls to half its "
    f"peak about {sig(hw[10], 2)} from the center, and at fractions 0 and 1 it is still "
    f"{sig(1 / math.comb(10, 5), 2)}. The dashed curve for 1000 molecules is a narrow spike that "
    f"falls to half its peak only {sig(hw[1000], 2)} from the center and is below a thousandth "
    f"of its peak outside fractions {0.5 - edge:.2f} to {0.5 + edge:.2f}."))

# ---------------------------------------------------------------------------------------
# Entropy: Boltzmann constant, R ln 2, k_B ln 2 (derivation and text)
# ---------------------------------------------------------------------------------------
val.add("s41-kB-m", f"{KB / 1e-23:.6f}")              # 1.380649, exact
val.add("s41-kB-e", "-23")
val.add("s41-R", f"{R:.4f}")                          # 8.3145 J K-1 mol-1, for worked steps
val.add("s41-ln2", f"{LN2:.4f}")                      # 0.6931
RLN2 = R * LN2
val.add("s41-Rln2", f"{RLN2:.3f}")                    # 5.763 J K-1 mol-1 (R exact)
add_sci("s41-kBln2", KB * LN2, 3)                     # 9.57 x 10^-24 J K-1

# Misconception: a shuffled deck of 52 cards
deck = math.factorial(52)
add_sci("s41-cards-W", float(deck), 3)                # 8.07 x 10^67
val.add("s41-cards-lnW", sig(math.log(deck), 4))      # 156.4
add_sci("s41-cards-S", KB * math.log(deck), 3)        # 2.16 x 10^-21 J K-1
add_sci("s41-cards-ratio", RLN2 / (KB * math.log(deck)), 2)

# ---------------------------------------------------------------------------------------
# Entropy of the surroundings. Quick example: combustion of methane at 298.15 K
# ---------------------------------------------------------------------------------------
ch4 = DATA["species"]["CH4"]["dHc_298_g_measured"]
T_STD = float(re.search(r"T = ([\d.]+) K", ch4["conditions"]).group(1))   # 298.15 K
assert T_STD == 298.15
dHc_ch4 = ch4["value"]                                # kJ mol-1, -890.7
val.add("s41-qe-T", f"{T_STD:.2f}")
val.add("s41-qe-dH", f"{dHc_ch4:.1f}")
dSsur_ch4 = -dHc_ch4 * 1e3 / T_STD                    # J K-1 mol-1, 4 s.f. (890.7)
val.add("s41-qe-dSsur", sig(dSsur_ch4, 4))            # 2987
val.add("s41-qe-ratio", sig(dSsur_ch4 / RLN2, 2))     # about 520 times R ln 2

# ---------------------------------------------------------------------------------------
# Worked example: the first 1.00 kJ leaving a cup of coffee at 353 K for a room at 293 K
# ---------------------------------------------------------------------------------------
ex_q = 1.00e3                                         # J
val.add("s41-ex-q", "1.00")
ex_mass = 250.0                                       # g of coffee, taken as water
val.add("s41-ex-mass", "250")
ex_n = ex_mass / species("H2O", "molar_mass")
cp_w = species("H2O", "cp_liquid_298K_1bar")          # J K-1 mol-1
val.add("s41-ex-M", f"{species('H2O', 'molar_mass'):.2f}")   # 18.02 g mol-1 (4 s.f.)
ex_n = ex_mass / float(f"{species('H2O', 'molar_mass'):.2f}")  # as printed
val.add("s41-ex-n", sig(ex_n, 3))
val.add("s41-ex-cp", sig(cp_w, 4))                    # 75.33, as Section 4.2 prints it (C1)
ex_C = float(sig(ex_n, 3)) * float(sig(cp_w, 4))       # J K-1, used unrounded in one step
val.add("s41-ex-dT", sig(ex_q / ex_C, 2))             # about 0.96 K
val.add("s41-ex-dTdiff", f"{T_COFFEE - T_ROOM:.1f}")  # 60.0 K
ex_dShot = -ex_q / T_COFFEE
ex_dScold = ex_q / T_ROOM
ex_dStot = ex_q * (T_COFFEE - T_ROOM) / (T_COFFEE * T_ROOM)
assert abs(ex_dShot + ex_dScold - ex_dStot) < 1e-12
val.add("s41-ex-dShot", sig(ex_dShot, 3))             # -2.83 J K-1
val.add("s41-ex-dScold", sig(ex_dScold, 3))           # +3.41 J K-1
# total = sum of the two printed terms, to their last common decimal place (numbers flag N1)
val.add("s41-ex-dStot", dp(float(sig(ex_dShot, 3)) + float(sig(ex_dScold, 3)), 2))   # 0.58
val.add("s41-ex-prod", f"{T_COFFEE * T_ROOM:.2f}")    # K2 (product of the printed temperatures)
# Your turn: 1.00 kJ from the room into a glass of ice water at 0.0 degrees C (273.2 K)
YT_C = 0.0
T_ICE = kelvin1(YT_C)
val.add("s41-yt-theta", f"{YT_C:.1f}")
val.add("s41-yt-T", f"{T_ICE:.1f}")
val.add("s41-yt-dStot", dp(float(sig(-ex_q / T_ROOM, 3)) + float(sig(ex_q / T_ICE, 3)), 2))  # 0.25

# ---------------------------------------------------------------------------------------
# Exercises
# ---------------------------------------------------------------------------------------
# E1 six molecules in two halves
e1_N = 6
val.add("s41-e1-total", f"{2 ** e1_N}")
val.add("s41-e1-even", f"{math.comb(e1_N, 3)}")
val.add("s41-e1-fact6", f"{math.factorial(6)}")
val.add("s41-e1-fact3", f"{math.factorial(3)}")
val.add("s41-e1-den", f"{math.factorial(3) ** 2}")
val.add("s41-e1-p-even", f"{math.comb(e1_N, 3) / 2 ** e1_N:.4f}")    # exact 0.3125
val.add("s41-e1-p-one", f"{2 / 2 ** e1_N:.5f}")                      # exact 0.03125
val.add("s41-e1-one-count", "2")

# E2 0.500 mol argon spreads from a 1.00 L bulb into an evacuated 2.00 L bulb (volume x3)
e2_n, e2_V1, e2_V2 = 0.500, 1.00, 2.00
val.add("s41-e2-n", "0.500")
val.add("s41-e2-V1", "1.00")
val.add("s41-e2-V2", "2.00")
val.add("s41-e2-Vtot", "3.00")
val.add("s41-e2-ratio", "3")
val.add("s41-e2-ln3", f"{math.log(3):.4f}")
e2_dS = e2_n * R * math.log((e2_V1 + e2_V2) / e2_V1)
val.add("s41-e2-dS", sig(e2_dS, 3))                   # 4.57 J K-1

# E3 two separate samples: 1.00 mol N2 doubles its volume, 1.00 mol He triples its volume
e3_n = 1.00
val.add("s41-e3-n", "1.00")
e3_a = e3_n * R * math.log(2)
e3_b = e3_n * R * math.log(3)
val.add("s41-e3-dS2", sig(e3_a, 3))                   # 5.76
val.add("s41-e3-dS3", sig(e3_b, 3))                   # 9.13
val.add("s41-e3-sum", sig(e3_a + e3_b, 3))            # 14.9
val.add("s41-e3-R6", sig(R * math.log(6), 3))         # 14.9
val.add("s41-e3-ln6", f"{math.log(6):.4f}")
assert sig(e3_a + e3_b, 3) == sig(R * math.log(6), 3)

# E4 glucose oxidized at body temperature, 37 degrees C
e4_C = 37
e4_T = kelvin(e4_C)                                   # 310 K
dHc_glu = species("C6H12O6", "dHc_298_s")             # kJ mol-1
M_glu = species("C6H12O6", "molar_mass")              # g mol-1
val.add("s41-e4-theta", f"{e4_C}")
val.add("s41-e4-T", f"{e4_T}")
val.add("s41-e4-dH", f"{dHc_glu:.1f}")
e4_dS = -dHc_glu * 1e3 / e4_T
val.add("s41-e4-dS", sig(e4_dS, 3))                   # J K-1 mol-1 (3 s.f.: 310 K)
val.add("s41-e4-dS-kJ", sig(e4_dS / 1e3, 3))
val.add("s41-e4-M", f"{M_glu:.2f}")
val.add("s41-e4-dSg", sig(e4_dS / M_glu, 3))   # J K-1 per gram, unrounded e4_dS (D24, PC-031)

# E5 10.0 g of water evaporates from a towel at 25 degrees C (298 K)
e5_C, e5_m = 25, 10.0
e5_T = kelvin(e5_C)
row = [r for r in species("H2O", "saturation_enthalpies") if r["T"] == 298.15][0]
dHvap = row["h_vapor"] - row["h_liquid"]              # kJ mol-1 at 298.15 K
val.add("s41-e5-theta", f"{e5_C}")
val.add("s41-e5-T", f"{e5_T}")
val.add("s41-e5-m", "10.0")
val.add("s41-e5-dHvap", sig(dHvap, 4))                # 43.99 kJ mol-1
e5_n = e5_m / species("H2O", "molar_mass")
val.add("s41-e5-M", f"{species('H2O', 'molar_mass'):.4f}")
val.add("s41-e5-n", sig(e5_n, 3))
e5_q = float(sig(e5_n, 3)) * float(sig(dHvap, 4))     # kJ absorbed by the water
val.add("s41-e5-dH", sig(e5_q, 3))
e5_dS = -float(sig(e5_q, 3)) * 1e3 / e5_T
val.add("s41-e5-dSsur", sig(e5_dS, 3))                # J K-1, negative

# E6 2.50 kJ leaks from a kitchen at 22 degrees C into a freezer at -18 degrees C
e6_q = 2.50e3
e6_Th, e6_Tc = kelvin(22), kelvin(-18)                # 295 K, 255 K
val.add("s41-e6-q", "2.50")
val.add("s41-e6-th-hot", "22")
val.add("s41-e6-th-cold", "-18")                      # signed; siunitx sets the minus
val.add("s41-e6-Thot", f"{e6_Th}")
val.add("s41-e6-Tcold", f"{e6_Tc}")
val.add("s41-e6-dShot", sig(-e6_q / e6_Th, 3))        # -8.47
val.add("s41-e6-dScold", sig(e6_q / e6_Tc, 3))        # +9.80
val.add("s41-e6-dStot", sig(e6_q * (e6_Th - e6_Tc) / (e6_Th * e6_Tc), 3))   # 1.33

# E7 potassium chloride dissolving at 25 degrees C (298 K)
val.add("s41-e7-kcl", f"{species('KCl', 'dHf_298_s'):.3f}")
val.add("s41-e7-k", f"{species('K+', 'dHf_298_aq'):.2f}")
val.add("s41-e7-cl", f"{species('Cl-', 'dHf_298_aq'):.2f}")
val.add("s41-e7-T", f"{e5_T}")                        # 298 K
e7_dS = -float(dp(dH_kcl, 2)) * 1e3 / e5_T
val.add("s41-e7-dSsur", sig(e7_dS, 3))                # -58.6 J K-1 mol-1
val.add("s41-e7-dSsur-mag", sig(-e7_dS, 3))

# ---------------------------------------------------------------------------------------
# Problems
# ---------------------------------------------------------------------------------------
# P1 1.00 kJ passes into a large body at 300 K from bodies at 400, 310 and 301 K
p1_q, p1_Tc = 1.00e3, 300.0
val.add("s41-p1-q", "1.00")
val.add("s41-p1-Tcold", "300")
for key, Th in (("a", 400.0), ("b", 310.0), ("c", 301.0)):
    val.add(f"s41-p1-T{key}", f"{Th:.0f}")
    val.add(f"s41-p1-dT{key}", f"{Th - p1_Tc:.0f}")
    val.add(f"s41-p1-dS{key}", sig(p1_q * (Th - p1_Tc) / (Th * p1_Tc), 3))
    val.add(f"s41-p1-ap{key}", sig(p1_q * (Th - p1_Tc) / p1_Tc ** 2, 3))
val.add("s41-p1-Tsq", f"{p1_Tc ** 2:.0f}")

# P2 (a) 20 molecules in a nanoscale pore; (b) air in a 1.00 micrometer cube at 1.00 bar, 298 K
p2_N = 20
add_sci("s41-p2-total", float(2 ** p2_N), 3)          # 1.05 x 10^6
add_sci("s41-p2-pone", 1 / 2 ** p2_N, 3)              # one given half: 9.54 x 10^-7
p2_V = (1.00e-6) ** 3                                  # m3
p2_p, p2_T = 1.00e5, 298.0                             # Pa, K
p2_Nair = p2_p * p2_V / (KB * p2_T)
val.add("s41-p2-side", "1.00")
val.add("s41-p2-p", "1.00")
val.add("s41-p2-T", "298")
add_sci("s41-p2-V", p2_V, 3)                          # 1.00 x 10^-18 m3
add_sci("s41-p2-kT", KB * p2_T, 4)                    # 4.114 x 10^-21 J
add_sci("s41-p2-Nair", p2_Nair, 3)                    # 2.43 x 10^7
p2_log2 = f"{LOG2:.5f}"                                # 0.30103, printed in the step
p2_lg = float(sci(p2_Nair, 3)[0]) * 10 ** int(sci(p2_Nair, 3)[1]) * float(p2_log2)
add_sci("s41-p2-lg", p2_lg, 3)                        # 7.32 x 10^6 (2.43e7 x 0.30103)
val.add("s41-p2-log2", p2_log2)

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
val.write()

# Values drawn into the TikZ schematic of four molecules in two halves: for every arrangement,
# its column (number in the left half, 4 to 0), its row, and the labels in each half.
import itertools  # noqa: E402
mol = "ABCD"
lines = []
for col, nl in enumerate(range(N4, -1, -1)):
    for row, left in enumerate(itertools.combinations(mol, nl)):
        right = "".join(c for c in mol if c not in left)
        lines.append(f"{col}/{row}/{''.join(left) or '{}'}/{right or '{}'}")
with open(os.path.join(ROOT, "figures", "src", "ch04_01_values.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch04/ch04_01.py; do not edit.\n")
    fh.write("\\def\\fourarrangements{%s}\n" % ",".join(lines))
    fh.write("\\def\\fourcounts{%s}\n" % ",".join(f"{c}/{nl}/{W4[nl]}" for c, nl in
                                                  enumerate(range(N4, -1, -1))))
    fh.write("\\def\\fourtotal{%d}\n" % 2 ** N4)

print("mole lg %.4g; KCl dH %.3f; hw" % (mole_lg, dH_kcl), {N: round(hw[N], 4) for N in FIG_N}, 'edge', round(edge, 4))
print("pnear", {N: round(p_near(N), 5) for N in TAB_N})
print("CH4 dSsur %.2f J/K/mol (x %.0f R ln2); coffee dT %.3f K, dStot %.4f; yt %.4f"
      % (dSsur_ch4, dSsur_ch4 / RLN2, ex_q / ex_C, ex_dStot, ex_q * (T_ROOM - T_ICE) / (T_ROOM * T_ICE)))
print("E2 %.4f E3 %.4f+%.4f E4 %.1f E5 dHvap %.4f n %.4f q %.4f dS %.3f E6 %.4f E7 %.3f P2 N %.4g lg %.4g"
      % (e2_dS, e3_a, e3_b, e4_dS, dHvap, e5_n, e5_q, e5_dS,
         e6_q * (e6_Th - e6_Tc) / (e6_Th * e6_Tc), e7_dS, p2_Nair, p2_lg))
