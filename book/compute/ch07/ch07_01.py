"""Section 7.1 Partial molar quantities: every number, the figure and its data.

Writes compute/out/ch07_01.tex (values for the text, boxes, exercises, solutions, alt text and long
description) and figures/ch07_01_vpartial.{pdf,svg,csv}.

Registry values used (registry/data.json):
  materials.ethanol_water.density_formula_oiml  the OIML R 22 formula rho(w, t), fitted by OIML to
      measured densities; every ethanol-water density, molar volume and partial molar volume here
      comes from it (it reproduces every 1% row of the 25 degC table within 0.005 kg m-3)
  materials.ethanol_water.density_25C_oiml      the tabulated 25 degC densities, used only to check
      the formula (assert below)
  species.H2O.molar_mass, species.C2H5OH.molar_mass, species.NaCl.molar_mass, species.MgSO4.molar_mass
  species.NaCl / MgSO4 .partial_molar_volume_inf_25C_onuk   limiting partial molar volumes, 25 degC
  materials.ethanol_water.proof_definition_us_cfr          proof, 60 degF (15.56 degC)

Methods, stated once:
  Partial molar volumes from the fit, never from raw data: with v(w) = 1/rho the specific volume
  of a mixture of ethanol mass fraction w, the partial specific volumes are v + (1 - w) dv/dw
  (ethanol) and v - w dv/dw (water), and multiplying by the molar masses gives V_B (ethanol) and
  V_A (water). dv/dw is the analytic derivative of the OIML polynomial.
  Temperature: 25 degC on the IPTS-68 scale of the table (298.144 K on ITS-90; the registry notes
  that the 0.006 K changes densities by less than 0.002 kg m-3). The text writes 25 degC (298 K).
  Labels: water is A, ethanol is B; x_B is the mole fraction of ethanol.
  Precision (formatting.md section 7, D24, version 2): computed values are carried at full precision
  and rounded once, for printing; a printed intermediate is never fed back into a later step. Inputs
  that a problem states (the partial molar volumes, densities and chemical potentials given in the
  prompts) are used as stated, because they are the data of the exercise.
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
from registry import DATA, ROOT, Values, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch07_01")

EW = DATA["materials"]["ethanol_water"]
COEF = EW["density_formula_oiml"]["value"]
M_A = species("H2O", "molar_mass")          # g mol-1, water (A)
M_B = species("C2H5OH", "molar_mass")       # g mol-1, ethanol (B)
T_C = 25.0                                  # degC, the temperature of every ethanol-water value
T_K = 298                                   # K, 25 degC with the decimal places of its input
PROOF = EW["proof_definition_us_cfr"]["value"]
T_PROOF_C = PROOF["reference_T_degC"]       # 15.56 degC (60 degF), as the regulation states it


def dec(x, n):
    """x with n decimal places (half up), as a string."""
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def rnd(x, n):
    return float(dec(x, n))


# ---------------------------------------------------------------------------------------
# The OIML formula and its derivative
# ---------------------------------------------------------------------------------------
def rho(w, t=T_C):
    """Density in kg m-3 at ethanol mass fraction w and Celsius temperature t (OIML R 22)."""
    A, B = COEF["A"], COEF["B"]
    dt = t - 20.0
    r = A[0] + sum(A[k] * w ** k for k in range(1, 12))
    r += sum(B[k - 1] * dt ** k for k in range(1, 7))
    for i in range(1, 6):
        C = COEF["C%d" % i]
        r += sum(C[k - 1] * w ** k * dt ** i for k in range(1, len(C) + 1))
    return r


def drho_dw(w, t=T_C):
    A = COEF["A"]
    dt = t - 20.0
    d = sum(k * A[k] * w ** (k - 1) for k in range(1, 12))
    for i in range(1, 6):
        C = COEF["C%d" % i]
        d += sum(k * C[k - 1] * w ** (k - 1) * dt ** i for k in range(1, len(C) + 1))
    return d


def partials(w, t=T_C):
    """(V_A, V_B) in cm3 mol-1 at ethanol mass fraction w."""
    r = rho(w, t)
    v = 1000.0 / r                          # cm3 g-1
    dv = -1000.0 * drho_dw(w, t) / r ** 2   # cm3 g-1 per unit mass fraction
    return M_A * (v - w * dv), M_B * (v + (1.0 - w) * dv)


def x_of_w(w):
    return (w / M_B) / (w / M_B + (1.0 - w) / M_A)


def w_of_x(x):
    return x * M_B / (x * M_B + (1.0 - x) * M_A)


def Vm(x, t=T_C):
    """Molar volume of the mixture, cm3 mol-1."""
    return 1000.0 * (x * M_B + (1.0 - x) * M_A) / rho(w_of_x(x), t)


# check the formula against the stored table (within the table's rounding)
for row in EW["density_25C_oiml"]["value"]:
    assert abs(rho(row["w_percent"] / 100.0) - row["rho"]) < 0.0055, row
# check the analytic derivative against a central difference
for w in (0.1, 0.5, 0.9):
    assert abs(drho_dw(w) - (rho(w + 1e-6) - rho(w - 1e-6)) / 2e-6) < 1e-3

RHO_A = rho(0.0) / 1000.0                    # g mL-1, pure water at 25 degC
RHO_B = rho(1.0) / 1000.0                    # g mL-1, pure ethanol at 25 degC
assert abs(RHO_B * 1000 - species("C2H5OH", "liquid_density_298K_oiml")) < 0.005
VA_STAR = 1000.0 * M_A / rho(0.0)            # cm3 mol-1
VB_STAR = 1000.0 * M_B / rho(1.0)
VA_INF, _ = partials(1.0)                    # water at infinite dilution in ethanol
_, VB_INF = partials(0.0)                    # ethanol at infinite dilution in water

val.add("s71-T-C", f"{T_C:.0f}")
val.add("s71-T-K", f"{T_K}")
val.add("s71-MA", f"{M_A}")
val.add("s71-MB", f"{M_B}")
val.add("s71-rhoA", dec(RHO_A, 5))
val.add("s71-rhoB", dec(RHO_B, 5))
val.add("s71-VAstar", dec(VA_STAR, 2))
val.add("s71-VBstar", dec(VB_STAR, 2))
val.add("s71-VAinf", dec(VA_INF, 1))
val.add("s71-VBinf", dec(VB_INF, 1))
val.add("s71-VBinf-diff", dec(VB_STAR - VB_INF, 1))

# Text: the sag of V_m below the straight line joining the pure liquids, at x_B = 0.50 (full
# precision, rounded once)
X_SAG = 0.50
Vm_sag = Vm(X_SAG)
Vid_sag = (1 - X_SAG) * VA_STAR + X_SAG * VB_STAR
val.add("s71-sag-x", dec(X_SAG, 2))
val.add("s71-sag-Vm", dec(Vm_sag, 2))
val.add("s71-sag-dV", dec(Vid_sag - Vm_sag, 2))

# ---------------------------------------------------------------------------------------
# Lead: 50 mL of ethanol and 50 mL of water at 25 degC
# ---------------------------------------------------------------------------------------
LEAD_V = 50.0                                 # mL of each pure liquid
mB, mA = LEAD_V * RHO_B, LEAD_V * RHO_A
wl = mB / (mA + mB)
V_lead = (mA + mB) / (rho(wl) / 1000.0)
val.add("s71-lead-V", f"{LEAD_V:.0f}")
val.add("s71-lead-Vsum", f"{2 * LEAD_V:.0f}")
val.add("s71-lead-Vmix", dec(V_lead, 1))
val.add("s71-lead-dV", dec(2 * LEAD_V - V_lead, 1))

# ---------------------------------------------------------------------------------------
# Figure: partial molar volumes against x_B at 25 degC
# ---------------------------------------------------------------------------------------
ws = np.concatenate([np.linspace(0, 0.3, 601)[:-1], np.linspace(0.3, 1.0, 701)])
xs = np.array([x_of_w(w) for w in ws])
VA = np.array([partials(w)[0] for w in ws])
VB = np.array([partials(w)[1] for w in ws])
iB = int(np.argmin(VB))
iA = int(np.argmax(VA[: len(VA) // 2]))
x_min, VB_min, VA_max = xs[iB], VB[iB], VA[iA]
assert abs(xs[iA] - xs[iB]) < 0.003          # Gibbs-Duhem: the extremes coincide
assert VA_max > VA_STAR and VB_min < VB_INF
val.add("s71-fig-xmin", dec(x_min, 2))
val.add("s71-fig-VBmin", dec(VB_min, 1))
val.add("s71-fig-VAmax", dec(VA_max, 2))

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
YL_B, YL_A = (52.5, 60.3), (13.0, 19.0)     # top of (a) raised so its label clears the dotted line
fig, (axB, axA) = plt.subplots(2, 1, figsize=(3.25, 3.6), sharex=True,
                               gridspec_kw={"hspace": 0.12})
axB.axhline(VB_STAR, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
axB.plot(xs, VB, color=GARNET, lw=1.4, ls="-")
axB.text(0.98, VB_STAR + 0.15, "pure ethanol", ha="right", va="bottom", fontsize=8, color=SLATEB)
axB.annotate("minimum", xy=(x_min, VB_min), xytext=(0.22, 53.3), fontsize=8, color=SLATE,
             ha="left", va="center",
             arrowprops={"arrowstyle": "-", "color": SLATE, "lw": 0.6, "shrinkB": 2})
axB.set_ylim(*YL_B)
axB.set_ylabel("Ethanol, $V_\\mathrm{B}$/(cm$^3$ mol$^{-1}$)")
axB.text(0.02, 0.95, "(a)", transform=axB.transAxes, ha="left", va="top", fontsize=8)
axA.axhline(VA_STAR, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
axA.plot(xs, VA, color=BLUE, lw=1.4, ls=(0, (5, 2)))
axA.text(0.98, VA_STAR + 0.12, "pure water", ha="right", va="bottom", fontsize=8, color=SLATEB)
axA.annotate("maximum", xy=(xs[iA], VA_max), xytext=(0.22, 18.55), fontsize=8, color=SLATE,
             ha="left", va="center",
             arrowprops={"arrowstyle": "-", "color": SLATE, "lw": 0.6, "shrinkB": 2})
axA.set_ylim(*YL_A)
axA.set_ylabel("Water, $V_\\mathrm{A}$/(cm$^3$ mol$^{-1}$)")
axA.set_xlabel("Mole fraction of ethanol, $x_\\mathrm{B}$")
axA.set_xlim(0, 1)
axA.text(0.02, 0.05, "(b)", transform=axA.transAxes, ha="left", va="bottom", fontsize=8)
for ax in (axA, axB):
    ax.yaxis.set_label_coords(-0.13, 0.5)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_01_vpartial." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch07_01_vpartial.csv"), "w", newline="", encoding="utf-8") as fh:
    wr = csv.writer(fh)
    wr.writerow(["Mole fraction of ethanol, xB", "Ethanol, VB/(cm3 mol-1)",
                 "Water, VA/(cm3 mol-1)"])
    for x in [i / 40 for i in range(41)]:
        w = w_of_x(x)
        a, b = partials(w)
        wr.writerow([f"{x:.3f}", f"{b:.3f}", f"{a:.3f}"])

val.add("s71-fig-alt", (
    "Two-panel graph against the mole fraction of ethanol: where ethanol's partial molar volume "
    "falls to a minimum, water's rises to a maximum."))
val.add("s71-fig-long", (
    f"Both panels share a horizontal axis, the mole fraction of ethanol from 0 to 1, at {T_C:.0f} °C. "
    f"Panel (a), solid line: the partial molar volume of ethanol starts at {dec(VB_INF, 1)} "
    f"cm³ mol⁻¹ in very dilute solution, falls to a minimum of {dec(VB_min, 1)} cm³ mol⁻¹ at a "
    f"mole fraction of {dec(x_min, 2)}, then rises steadily and meets a dotted line at "
    f"{dec(VB_STAR, 2)} cm³ mol⁻¹, the molar volume of pure ethanol, at mole fraction 1. "
    f"Panel (b), dashed line: the partial molar volume of water starts at {dec(VA_STAR, 2)} "
    f"cm³ mol⁻¹, the molar volume of pure water marked by a dotted line, rises slightly to a maximum "
    f"of {dec(VA_max, 2)} cm³ mol⁻¹ at the same mole fraction where ethanol's has its minimum, then "
    f"falls, steeply at first, then more gently through a shoulder in the middle of the range, and "
    f"most steeply near pure ethanol, reaching {dec(VA_INF, 1)} cm³ mol⁻¹ in nearly pure ethanol. "
    "Both lines are "
    "computed from a formula fitted to measured densities."))

# ---------------------------------------------------------------------------------------
# Gibbs-Duhem in numbers (text): slopes at x_B = 0.5
# ---------------------------------------------------------------------------------------
X_GD = 0.30
h = 1e-5
dVB = (partials(w_of_x(X_GD + h))[1] - partials(w_of_x(X_GD - h))[1]) / (2 * h)
dVA = (partials(w_of_x(X_GD + h))[0] - partials(w_of_x(X_GD - h))[0]) / (2 * h)
assert abs(X_GD * dVB + (1 - X_GD) * dVA) < 1e-4 * abs(dVA)   # the fit obeys Gibbs-Duhem
val.add("s71-gd-x", dec(X_GD, 2))
val.add("s71-gd-xA", dec(1 - X_GD, 2))
# the text computes the water slope from the printed ethanol slope; it must match the fit's slope
assert dec(X_GD / (1 - X_GD) * rnd(dVB, 2), 2) == dec(-dVA, 2)
val.add("s71-gd-dVB", dec(dVB, 2))
val.add("s71-gd-dVA", dec(-dVA, 2))            # the text writes the minus sign

# Integrated form (text): V_A at x_B = 0.50 from V_A* and the ethanol curve alone,
# V_A(x) = V_A* - integral_0^x (x'/(1 - x')) (dV_B/dx') dx', trapezoids on a fine grid
X_GDI = 0.50
xg = np.linspace(0.0, X_GDI, 20001)
VBg = np.array([partials(w_of_x(x))[1] for x in xg])
dVBg = np.gradient(VBg, xg)
VA_int = VA_STAR - np.trapezoid(xg / (1 - xg) * dVBg, xg)
assert abs(VA_int - partials(w_of_x(X_GDI))[0]) < 0.002, (VA_int, partials(w_of_x(X_GDI))[0])
val.add("s71-gdi-x", dec(X_GDI, 2))
val.add("s71-gdi-VA", dec(VA_int, 2))

# ---------------------------------------------------------------------------------------
# Worked example: a laboratory rinse of 350 g ethanol and 150 g water
# ---------------------------------------------------------------------------------------
EX_mB, EX_mA = 350.0, 150.0                   # g
wx = EX_mB / (EX_mA + EX_mB)
nA, nB = EX_mA / M_A, EX_mB / M_B
xB_ex = nB / (nA + nB)
VA_ex, VB_ex = partials(wx)
VA_ex_p, VB_ex_p = rnd(VA_ex, 2), rnd(VB_ex, 2)
V_ex = nA * VA_ex_p + nB * VB_ex_p           # mL, from the V_A and V_B the prompt states
V_ex_true = (EX_mA + EX_mB) / (rho(wx) / 1000.0)
assert abs(V_ex - V_ex_true) < 0.15, (V_ex, V_ex_true)
VAs_ex = EX_mA / rnd(RHO_A, 5)
VBs_ex = EX_mB / rnd(RHO_B, 5)
Vsep = VAs_ex + VBs_ex
dV_ex = Vsep - V_ex
val.add("s71-ex-mB", f"{EX_mB:.0f}")
val.add("s71-ex-mA", f"{EX_mA:.0f}")
val.add("s71-ex-nA", dec(nA, 3))
val.add("s71-ex-nB", dec(nB, 3))
val.add("s71-ex-xB", dec(xB_ex, 3))
val.add("s71-ex-VA", dec(VA_ex_p, 2))
val.add("s71-ex-VB", dec(VB_ex_p, 2))
val.add("s71-ex-nAVA", dec(nA * VA_ex_p, 1))
val.add("s71-ex-nBVB", dec(nB * VB_ex_p, 1))
val.add("s71-ex-V", dec(V_ex, 1))
val.add("s71-ex-VAs", dec(VAs_ex, 1))
val.add("s71-ex-VBs", dec(VBs_ex, 1))
val.add("s71-ex-Vsep", dec(Vsep, 1))
val.add("s71-ex-dV", dec(dV_ex, 1))
val.add("s71-ex-pct", dec(100 * dV_ex / Vsep, 1))
# Your turn: 100 g ethanol and 400 g water, near the minimum of V_B
YT_mB, YT_mA = 100.0, 400.0
wy = YT_mB / (YT_mA + YT_mB)
# The partial molar volumes are printed to three decimals so that the one-decimal answer follows
# from them (with two decimals the printed inputs gave 517.3 mL against the fit's 517.41 mL).
nAy, nBy = YT_mA / M_A, YT_mB / M_B
VAy, VBy = (rnd(v, 3) for v in partials(wy))
Vy = nAy * VAy + nBy * VBy
Vy_true = (YT_mA + YT_mB) / (rho(wy) / 1000.0)
assert dec(Vy, 1) == dec(Vy_true, 1), (Vy, Vy_true)
Vsep_y = YT_mA / rnd(RHO_A, 5) + YT_mB / rnd(RHO_B, 5)    # densities as Example 7.1 states them
Vsep_y_true = YT_mA / RHO_A + YT_mB / RHO_B
assert dec(Vsep_y - Vy, 1) == dec(Vsep_y_true - Vy_true, 1)
val.add("s71-yt-mB", f"{YT_mB:.0f}")
val.add("s71-yt-mA", f"{YT_mA:.0f}")
val.add("s71-yt-xB", dec(nBy / (nAy + nBy), 3))
val.add("s71-yt-VA", dec(VAy, 3))
val.add("s71-yt-VB", dec(VBy, 3))
val.add("s71-yt-V", dec(Vy, 1))
val.add("s71-yt-dV", dec(Vsep_y - Vy, 1))
val.add("s71-yt-pct", dec(100 * (Vsep_y - Vy) / Vsep_y, 1))

# ---------------------------------------------------------------------------------------
# Misconception: limiting partial molar volumes of NaCl and MgSO4 in water, 25 degC
# ---------------------------------------------------------------------------------------
V_NACL = species("NaCl", "partial_molar_volume_inf_25C_onuk")
V_MGSO4 = species("MgSO4", "partial_molar_volume_inf_25C_onuk")
val.add("s71-mc-nacl", f"{V_NACL:.2f}")
val.add("s71-mc-mgso4", f"{abs(V_MGSO4):.2f}")    # the text writes the minus sign

# ---------------------------------------------------------------------------------------
# In practice: 80 proof (40% by volume) at 60 degF = 15.56 degC
# ---------------------------------------------------------------------------------------
ABV = 40.0                                         # percent by volume
V_bottle = 100.0                                   # mL of spirit, as the definition counts it
rB60, rA60 = rho(1.0, T_PROOF_C) / 1000.0, rho(0.0, T_PROOF_C) / 1000.0
mE = ABV / 100.0 * V_bottle * rB60                  # g of ethanol in 100 mL of spirit


def _f(w):
    return w * rho(w, T_PROOF_C) / 1000.0 * V_bottle - mE


lo, hi = 0.0, 1.0
for _ in range(80):
    mid = 0.5 * (lo + hi)
    lo, hi = (mid, hi) if _f(mid) < 0 else (lo, mid)
w40 = 0.5 * (lo + hi)
m_mix = V_bottle * rho(w40, T_PROOF_C) / 1000.0
mW = m_mix - mE
VW_sep = mW / rA60
V_sum = ABV / 100 * V_bottle + VW_sep
val.add("s71-ip-proof", f"{ABV * PROOF['proof_per_percent_by_volume']:.0f}")
val.add("s71-ip-abv", f"{ABV:.0f}")
val.add("s71-ip-Ftemp", f"{PROOF['reference_T_degF']}")
val.add("s71-ip-Ctemp", f"{T_PROOF_C:.2f}")
ZERO_C = DATA["standards"]["T_celsius_zero"]["value"]   # K; converted value keeps two decimals
val.add("s71-ip-Ktemp", dec(T_PROOF_C + ZERO_C, 2))
val.add("s71-ip-Vb", f"{V_bottle:.0f}")
val.add("s71-ip-VE", f"{ABV / 100 * V_bottle:.0f}")
val.add("s71-ip-VW", dec(VW_sep, 1))
val.add("s71-ip-Vsum", dec(VW_sep + ABV / 100 * V_bottle, 1))
val.add("s71-ip-excess", dec(VW_sep + ABV / 100 * V_bottle - V_bottle, 1))
val.add("s71-ip-wpct", dec(100 * w40, 1))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1: a liqueur base, 300 g ethanol + 700 g water
E1_mB, E1_mA = 300.0, 700.0
w1 = E1_mB / (E1_mA + E1_mB)
VA1, VB1 = (rnd(v, 2) for v in partials(w1))
nA1, nB1 = E1_mA / M_A, E1_mB / M_B
V1 = nA1 * VA1 + nB1 * VB1
# The inputs (V_A, V_B to two decimals, four figures) justify V to four figures, whole milliliters;
# the one-decimal result of the draft (1052.2 mL against the fit's 1051.93 mL) was not supported.
V1_true = (E1_mA + E1_mB) / (rho(w1) / 1000.0)
assert dec(V1, 0) == dec(V1_true, 0), (V1, V1_true)
VsA1, VsB1 = E1_mA / rnd(RHO_A, 5), E1_mB / rnd(RHO_B, 5)   # densities as Example 7.1 states them
assert dec(VsA1 + VsB1 - V1, 0) == dec(E1_mA / RHO_A + E1_mB / RHO_B - V1_true, 0)
val.add("s71-e1-mB", f"{E1_mB:.0f}")
val.add("s71-e1-mA", f"{E1_mA:.0f}")
val.add("s71-e1-VA", dec(VA1, 2))
val.add("s71-e1-VB", dec(VB1, 2))
val.add("s71-e1-nA", dec(nA1, 2))
val.add("s71-e1-nB", dec(nB1, 3))
val.add("s71-e1-nAVA", dec(nA1 * VA1, 1))
val.add("s71-e1-nBVB", dec(nB1 * VB1, 1))
val.add("s71-e1-V", dec(V1, 0))
val.add("s71-e1-VsA", dec(VsA1, 1))
val.add("s71-e1-VsB", dec(VsB1, 1))
val.add("s71-e1-Vsep", dec(VsA1 + VsB1, 1))
val.add("s71-e1-dV", dec(VsA1 + VsB1 - V1, 0))

# E2: finite-difference V_B from two densities, 1000 g water with 50.0 g and 60.0 g ethanol
E2_mA, E2_mB1, E2_mB2 = 1000.0, 50.0, 60.0
r1 = rnd(rho(E2_mB1 / (E2_mA + E2_mB1)) / 1000.0, 5)
r2 = rnd(rho(E2_mB2 / (E2_mA + E2_mB2)) / 1000.0, 5)
V21, V22 = (E2_mA + E2_mB1) / r1, (E2_mA + E2_mB2) / r2     # from the densities the prompt states
dn2 = (E2_mB2 - E2_mB1) / M_B
VB2 = (V22 - V21) / dn2
wmid = 0.5 * (E2_mB1 + E2_mB2) / (E2_mA + 0.5 * (E2_mB1 + E2_mB2))
VB2_fit = partials(wmid)[1]
assert abs(VB2 - VB2_fit) < 0.2, (VB2, VB2_fit)
val.add("s71-e2-mA", f"{E2_mA:.0f}")
val.add("s71-e2-mB1", f"{E2_mB1:.1f}")
val.add("s71-e2-mB2", f"{E2_mB2:.1f}")
val.add("s71-e2-r1", dec(r1, 5))
val.add("s71-e2-r2", dec(r2, 5))
val.add("s71-e2-V1", dec(V21, 2))
val.add("s71-e2-V2", dec(V22, 2))
val.add("s71-e2-dV", dec(V22 - V21, 2))
val.add("s71-e2-dn", dec(dn2, 4))
val.add("s71-e2-VB", dec(VB2, 1))
val.add("s71-e2-VBfit", dec(VB2_fit, 1))
val.add("s71-e2-xB", dec(x_of_w(wmid), 4))

# E3: 1.00 g of MgSO4 or NaCl dissolved in 1.000 L of water, about 0.008 and 0.017 mol kg-1, inside
# the 0.001-0.03 mol kg-1 range in which the registry's limiting values were measured (5.00 g gave
# 0.042 mol kg-1 for MgSO4, outside it). Results to two figures: the source's own table lists older
# MgSO4 values of -3.9 and -3.4 beside -4.74, and the infinite-dilution treatment is an estimate.
E3_m, E3_VL = 1.00, 1.000                     # g of salt; L of water
n_mg = E3_m / species("MgSO4", "molar_mass")
n_na = E3_m / species("NaCl", "molar_mass")
B_LO, B_HI = 0.001, 0.03     # mol kg-1, measured range in the registry entries' "conditions"
assert all(B_LO < n / (E3_VL * RHO_A) < B_HI for n in (n_mg, n_na))   # RHO_A in kg L-1
val.add("s71-e3-m", f"{E3_m:.2f}")
val.add("s71-e3-VL", f"{E3_VL:.3f}")
val.add("s71-e3-Mmg", f"{species('MgSO4', 'molar_mass')}")
val.add("s71-e3-Mna", f"{species('NaCl', 'molar_mass')}")
val.add("s71-e3-nmg", sig(n_mg, 3))
val.add("s71-e3-nna", sig(n_na, 3))
val.add("s71-e3-dVmg", sig(abs(n_mg * V_MGSO4), 2))
val.add("s71-e3-dVna", sig(n_na * V_NACL, 2))
assert sig(abs(n_mg * V_MGSO4), 2) == sig(abs(E3_m / species("MgSO4", "molar_mass") * V_MGSO4), 2)
assert sig(n_na * V_NACL, 2) == sig(E3_m / species("NaCl", "molar_mass") * V_NACL, 2)

# E4: Gibbs-Duhem estimate: V_A between x_B = 0.70 and 0.72
x41, x42 = 0.70, 0.72
VA41, VA42 = (rnd(partials(w_of_x(x))[0], 3) for x in (x41, x42))
VB41, VB42 = (partials(w_of_x(x))[1] for x in (x41, x42))
xm4 = 0.5 * (x41 + x42)
dVB4 = -((1 - xm4) / xm4) * (VA42 - VA41)
assert abs(dVB4 - (VB42 - VB41)) < 0.002, (dVB4, VB42 - VB41)
val.add("s71-e4-x1", dec(x41, 2))
val.add("s71-e4-x2", dec(x42, 2))
val.add("s71-e4-VA1", dec(VA41, 3))
val.add("s71-e4-VA2", dec(VA42, 3))
val.add("s71-e4-dVA", dec(abs(VA42 - VA41), 3))
val.add("s71-e4-xm", dec(xm4, 2))
val.add("s71-e4-xAm", dec(1 - xm4, 2))
val.add("s71-e4-dVB", dec(dVB4, 3))
val.add("s71-e4-dVBfit", dec(VB42 - VB41, 3))

# E6: chemical potentials in a benzene-toluene mixture at 298 K (computed as RT ln x, which the
# registry's Lee et al. data support for this pair within about 1% in vapor pressure), and the
# Gibbs energy of the mixture relative to the separate pure liquids; then the direction of flow.
from registry import gas_constant  # noqa: E402
R = gas_constant()
E6_nA, E6_nB = 1.00, 2.00                     # mol benzene (A), mol toluene (B), the labels of 7.4
xb6 = E6_nB / (E6_nA + E6_nB)
dmuA6 = rnd(R * T_K * math.log(1 - xb6) / 1000.0, 3)   # kJ mol-1, printed to 3 decimals
dmuB6 = rnd(R * T_K * math.log(xb6) / 1000.0, 3)
dG6 = E6_nA * dmuA6 + E6_nB * dmuB6
val.add("s71-e6-nA", dec(E6_nA, 2))
val.add("s71-e6-nB", dec(E6_nB, 2))
val.add("s71-e6-dmuA", dec(abs(dmuA6), 3))
val.add("s71-e6-dmuB", dec(abs(dmuB6), 3))
val.add("s71-e6-nAdmuA", dec(abs(E6_nA * dmuA6), 3))
val.add("s71-e6-nBdmuB", dec(abs(E6_nB * dmuB6), 3))
val.add("s71-e6-dG", dec(abs(dG6), 2))
E6_dmu, E6_dn = 0.15, 0.010                  # kJ mol-1 between two mixtures; mol moved
val.add("s71-e6-dmu12", f"{E6_dmu:.2f}")
val.add("s71-e6-dn", f"{E6_dn:.3f}")
val.add("s71-e6-dGmovekJ", sig(E6_dmu * E6_dn, 2))
val.add("s71-e6-dGmove", sig(E6_dmu * 1000 * E6_dn, 2))

# P1: tangent construction from molar volumes at x_B = 0.28, 0.30, 0.32
xs1 = (0.28, 0.30, 0.32)
Vms = [rnd(Vm(x), 4) for x in xs1]
slope1 = (Vms[2] - Vms[0]) / (xs1[2] - xs1[0])
VA_p1 = Vms[1] - xs1[1] * slope1
VB_p1 = Vms[1] + (1 - xs1[1]) * slope1
a_fit, b_fit = partials(w_of_x(0.30))
assert abs(VA_p1 - a_fit) < 0.01 and abs(VB_p1 - b_fit) < 0.02, (VA_p1, a_fit, VB_p1, b_fit)
slope1_p = slope1                             # full precision (D24); printed once below
for i, (x, v) in enumerate(zip(xs1, Vms)):
    val.add("s71-p1-x%d" % (i + 1), dec(x, 2))
    val.add("s71-p1-Vm%d" % (i + 1), dec(v, 4))
val.add("s71-p1-dVm", dec(Vms[2] - Vms[0], 4))
val.add("s71-p1-slope", dec(slope1_p, 3))
val.add("s71-p1-xslope", dec(xs1[1] * slope1_p, 3))
val.add("s71-p1-xAslope", dec((1 - xs1[1]) * slope1_p, 3))
val.add("s71-p1-VA", dec(VA_p1, 2))
val.add("s71-p1-VB", dec(VB_p1, 2))
Vid1 = (1 - xs1[1]) * rnd(VA_STAR, 2) + xs1[1] * rnd(VB_STAR, 2)
val.add("s71-p1-xA", dec(1 - xs1[1], 2))
val.add("s71-p1-Vid", dec(Vid1, 3))
val.add("s71-p1-dVid", dec(Vid1 - Vms[1], 2))

# P2: (d mu_B/d p)_T = V_B; ethanol in the worked-example mixture, pressure raised by 100 bar
P2_dp = 100.0                                 # bar
dmu_mix = VB_ex_p * 1e-6 * P2_dp * 1e5        # J mol-1, from the printed V_B
dmu_pure = rnd(VB_STAR, 2) * 1e-6 * P2_dp * 1e5
val.add("s71-p2-dp", f"{P2_dp:.0f}")
val.add("s71-p2-dmu", dec(dmu_mix, 0))
val.add("s71-p2-dmupure", dec(dmu_pure, 0))
val.add("s71-p2-diff", dec(dmu_pure - dmu_mix, 0))

val.write()

if __name__ == "__main__" and "-v" in sys.argv:
    for k, v in val.items:
        if "long" not in k and "alt" not in k:
            print(k, v)
