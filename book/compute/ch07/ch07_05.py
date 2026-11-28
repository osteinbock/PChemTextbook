"""Section 7.5 Real solutions and activities: every number, both figures and their data.

Writes compute/out/ch07_05.tex (values for the text, boxes, exercises, solutions, alt text and long
descriptions) and figures/ch07_05_dh.{pdf,svg,csv}, figures/ch07_05_ethw.{pdf,svg,csv}.

Registry values used (registry/data.json):
  species.NaCl.activity_osmotic_hamer_wu (gamma_pm and phi of NaCl(aq), 298.15 K, Hamer and Wu 1972);
  species.CaCl2.activity_osmotic_goldberg_nuttall (gamma_pm, phi, a_w of CaCl2(aq), 298.15 K;
    added by this writer, Goldberg and Nuttall 1978, Table 20);
  species.H2O.relative_permittivity_fernandez, debye_huckel_A_phi_fernandez (IAPWS R8-97);
  constants e, epsilon_0, k_B, N_A; species.H2O.molar_mass, liquid_states_1bar;
  materials.ethanol_water.vle_101kPa_kamihama; species.C2H5OH.antoine_webbook;
  species.H2O.vapor_pressure_curve; species.C12H22O11.molar_mass;
  materials.food_water_activity.* (added by this writer, Government of Manitoba tables).

Methods, stated once:
  A_DH (log10, molality scale, written with I/b°, so dimensionless) from the constants,
    A = (1/ln 10)(2 pi N_A rho_w b°)^(1/2) [e^2/(4 pi eps0 eps_r k_B T)]^(3/2),
  with eps_r and the amount density of Fernandez's 298.144 K row (25 °C on IPTS-68, the temperature
  of the activity tables); checked against 3 A_phi/ln 10 of the same source (registry flag note:
  Hamer and Wu's 0.5108 rests on older constants and is not used). The text prints A_DH = 0.510,
  and every student-facing limiting-law value is computed from that printed value.
  Water activity of NaCl solutions from the osmotic coefficient, ln a_w = -2 b M_w phi.
  Ethanol-water activities from the isobaric data: a_i = y_i p / p_i*, gamma_i = a_i / x_i, with
  p* of ethanol from the WebBook Antoine fit and of water by interpolating ln p linearly in 1/T in
  the IAPWS-95 table (5 K grid). The x = 0.018 point lies 1.55 K above the Antoine range (a short
  extrapolation; the y uncertainty there, 0.056, dominates). Version 2 (PC-830): a reviewer's
  independent check of that point against the reference equation of state for ethanol (Schroeder et
  al. 2014) gave a pure-ethanol vapor pressure 0.65 percent lower than this extrapolation and an
  activity coefficient 0.65 percent higher, far inside the one-figure value printed (Section 7.2
  uses the same point).
Precision (formatting.md section 7, D24, version 2): computed values are carried at full precision
and rounded once, for printing; a printed intermediate is never fed back into a later step. Data
the text or a prompt states (A_DH = 0.510, the measured gamma_pm of the tables, the vapor pressures,
molar masses and constants given in the prompts) are used as stated.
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
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

R = gas_constant()
T = 298.15
LN10 = math.log(10.0)
M_W = species("H2O", "molar_mass") / 1000.0          # kg mol-1
M_SUC = species("C12H22O11", "molar_mass") / 1000.0  # kg mol-1
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch07_05")


def f(x, d):
    """x with d decimals."""
    return f"{x:.{d}f}"


def pr(s):
    """The float of a printed string."""
    return float(s)


# ---------------------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------------------
NACL = {r["m"]: r for r in species("NaCl", "activity_osmotic_hamer_wu")}
CACL2 = {r["m"]: r for r in species("CaCl2", "activity_osmotic_goldberg_nuttall")}
EPS = {r["T"]: r for r in species("H2O", "relative_permittivity_fernandez")}
APHI = {r["T"]: r["A_phi"] for r in species("H2O", "debye_huckel_A_phi_fernandez")}

# CaCl2 water-activity column is consistent with its osmotic coefficients (transcription check)
for m, r in CACL2.items():
    # tolerance: phi is printed to four decimals and a_w to six
    assert abs(math.exp(-3 * m * M_W * r["phi"]) - r["a_w"]) < 3 * m * M_W * 5e-5 + 1e-6, (m, r)


def A_dh(Tk):
    """Debye-Hueckel constant (log10, I/b°) from the constants and Fernandez's eps_r, rho."""
    e, eps0, kB, NA = const("e"), const("epsilon_0"), const("k_B"), const("N_A")
    row = EPS[Tk]
    rho_w = row["rho"] * 1000.0 * M_W                 # kg m-3
    return (1 / LN10) * math.sqrt(2 * math.pi * NA * rho_w * 1.0) * (
        e * e / (4 * math.pi * eps0 * row["eps_r"] * kB * Tk)) ** 1.5


A25 = A_dh(298.144)
assert abs(A25 - 3 * APHI[298.144] / LN10) < 2e-5, (A25, 3 * APHI[298.144] / LN10)
A_PR = sig(A25, 3)                                    # "0.510", used in every student step
A = pr(A_PR)
val.add("s75-A", A_PR)
val.add("s75-T", "298.15")
# running prose, where the exact standard temperature is not the point (D24, formatting.md section 7)
val.add("s75-T-r", "298")
val.add("s75-bstd", "1")      # mol kg-1, standard molality (definition)
val.add("s75-cstd", "1")      # mol L-1, standard concentration (definition)
val.add("s75-eps", sig(EPS[298.144]["eps_r"], 3))
# temperature dependence (Fernandez A_phi, as 3 A_phi/ln 10)
A_lo, A_hi = 3 * APHI[273.15] / LN10, 3 * APHI[373.124] / LN10
assert abs(A_lo - A_dh(273.15)) < 2e-4 and abs(A_hi - A_dh(373.124)) < 2e-4
val.add("s75-A-Tlo", sig(273.15, 3))
val.add("s75-A-Thi", sig(373.124, 3))
val.add("s75-A-lo", sig(A_lo, 3))
val.add("s75-A-hi", sig(A_hi, 3))
val.add("s75-eps-lo", sig(EPS[273.15]["eps_r"], 3))
val.add("s75-eps-hi", sig(EPS[373.124]["eps_r"], 3))
assert A_hi > A25 > A_lo


def dh(b, zz, I_per_b, a=A):
    """limiting-law gamma_pm for molality b of a salt with |z+z-| = zz and I = I_per_b * b."""
    return 10 ** (-a * zz * math.sqrt(I_per_b * b))


# ---------------------------------------------------------------------------------------
# Lead and the solvent: saturated NaCl, water activity against the ideal count
# ---------------------------------------------------------------------------------------
m_sat = max(NACL)
phi_sat = NACL[m_sat]["phi"]
aw_sat = math.exp(-2 * m_sat * M_W * phi_sat)
xw_sat = (1 / M_W) / (1 / M_W + 2 * m_sat)
val.add("s75-sat-b", f(m_sat, 3))
val.add("s75-sat-aw", f(aw_sat, 3))
val.add("s75-sat-xw", f(xw_sat, 3))
val.add("s75-sat-rh", f(100 * aw_sat, 1))
val.add("s75-sat-rhid", f(100 * xw_sat, 1))
sat_g = aw_sat / xw_sat                               # full precision (D24)
val.add("s75-sat-g", f(sat_g, 3))
val.add("s75-sat-nw", f(1 / M_W, 2))                 # mol water per kg (as P2 and Section 4.3)
val.add("s75-sat-nion", f(2 * m_sat, 2))
val.add("s75-sat-gpm", f(NACL[m_sat]["gamma_pm"], 2))
assert sat_g < 1
# printed x_w follows from the printed amounts
assert f(pr(f(1 / M_W, 2)) / (pr(f(1 / M_W, 2)) + pr(f(2 * m_sat, 2))), 3) == f(xw_sat, 3)

# ---------------------------------------------------------------------------------------
# Ethanol-water at 101.3 kPa: activities and activity coefficients
# ---------------------------------------------------------------------------------------
ANT = species("C2H5OH", "antoine_webbook")[0]
VPW = species("H2O", "vapor_pressure_curve")
import re  # noqa: E402
_cond = DATA["materials"]["ethanol_water"]["vle_101kPa_kamihama"]["conditions"]
_pm = re.search(r"p = ([0-9.]+) kPa", _cond)
assert _pm, _cond
P_TOT = float(_pm.group(1))                           # kPa, the data set's pressure (registry)


def pstar_eth(Tk):
    return 100.0 * 10 ** (ANT["A"] - ANT["B"] / (Tk + ANT["C"]))     # kPa


def pstar_w(Tk):
    rows = sorted(VPW, key=lambda r: r["T"])
    for a, b in zip(rows, rows[1:]):
        if a["T"] <= Tk <= b["T"]:
            t = (1 / Tk - 1 / a["T"]) / (1 / b["T"] - 1 / a["T"])
            return 100.0 * math.exp(math.log(a["p"]) + t * (math.log(b["p"]) - math.log(a["p"])))
    raise ValueError(Tk)


EW = []
for r in DATA["materials"]["ethanol_water"]["vle_101kPa_kamihama"]["value"]:
    x, y, Tk = r["x_ethanol"], r["y_ethanol"], r["T"]
    gE = y * P_TOT / (x * pstar_eth(Tk))
    gW = (1 - y) * P_TOT / ((1 - x) * pstar_w(Tk))
    EW.append((x, Tk, y, gE, gW))
# registry note values: x = 0.488: 1.259, 1.464
row = [e for e in EW if abs(e[0] - 0.488) < 1e-9][0]
assert abs(row[3] - 1.259) < 2e-3 and abs(row[4] - 1.464) < 2e-3
val.add("s75-ew-p", f(P_TOT, 1))
val.add("s75-ew-x", f(row[0], 3))
val.add("s75-ew-T", f(row[1], 2))
val.add("s75-ew-gE", sig(row[3], 3))
val.add("s75-ew-gW", sig(row[4], 3))
dil = EW[0]
val.add("s75-ew-x0", f(dil[0], 3))
val.add("s75-ew-gE0", sig(dil[3], 1))          # one figure, as 7.2 prints the same Henry slope (C9)
# the TRC uncertainty of y at the most dilute point, from the registry's uncertainty note
_unc =DATA["materials"]["ethanol_water"]["vle_101kPa_kamihama"]["uncertainty"]
_m = re.search(r"([0-9.]+) K and ([0-9.]+) in y at x = ([0-9.]+)", _unc)
assert _m and float(_m.group(3)) == dil[0], _unc
val.add("s75-ew-unc-pct", sig(100 * float(_m.group(2)) / dil[2], 1))
val.add("s75-ew-xmax", f(EW[-1][0], 3))
val.add("s75-ew-gW1", sig(EW[-1][4], 3))
assert all(e[3] > 0.99 and e[4] > 0.99 for e in EW)

# Figure 2: gamma of ethanol and of water against x_ethanol
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
EW_XLIM, EW_YLIM = (0, 1), (0.6, 5.6)
fig, ax = plt.subplots(figsize=(3.25, 2.45))
ax.axhline(1.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.text(0.5, 1.0 - 0.1, "ideal solution (Raoult's law)", ha="center", va="top", fontsize=7.5,
        color=SLATEB)
xs = [e[0] for e in EW]
ax.plot(xs, [e[3] for e in EW], color=GARNET, lw=1.3, ls="-", marker="o", ms=3.0, zorder=3)
ax.plot(xs, [e[4] for e in EW], color=BLUE, lw=1.3, ls=(0, (5, 2)), marker="s", ms=3.0, zorder=3)
ax.text(0.08, 4.6, "ethanol", color=GARNET, ha="left", va="center")
ax.text(0.80, 2.75, "water", color=BLUE, ha="center", va="bottom")
ax.set_xlim(*EW_XLIM)
ax.set_ylim(*EW_YLIM)
ax.set_xlabel("Mole fraction of ethanol in the liquid, $x_\\mathrm{ethanol}$")
ax.set_ylabel("Activity coefficient")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_05_ethw." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch07_05_ethw.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Mole fraction of ethanol, liquid", "Boiling point/K",
                "Mole fraction of ethanol, vapor", "Ethanol, activity coefficient",
                "Water, activity coefficient"])
    for x, Tk, y, gE, gW in EW:
        w.writerow([f(x, 3), f(Tk, 2), f(y, 3), f(gE, 3), f(gW, 3)])
Tmin = min(e[1] for e in EW)
Tmax = max(e[1] for e in EW)
val.add("s75-ew-Tmin", f(Tmin, 2))
val.add("s75-ew-Tmax", f(Tmax, 2))
val.add("s75-ew-n", str(len(EW)))
val.add("s75-ew-alt", (
    "Graph of activity coefficients against the mole fraction of ethanol: both lie above 1 and "
    "each falls to 1 as its own component becomes pure."))
val.add("s75-ew-long", (
    f"The horizontal axis shows the mole fraction of ethanol in the liquid from 0 to 1, the "
    f"vertical axis the activity coefficient from {EW_YLIM[0]} to {EW_YLIM[1]}. A dotted horizontal "
    "line at 1 marks the ideal solution. "
    f"The ethanol coefficient (circles, solid line) is about {sig(dil[3], 1)} in the most dilute "
    f"mixture, x = {f(dil[0], 3)}, falls steeply to {sig(row[3], 3)} at x = {f(row[0], 3)}, and "
    f"reaches 1 as the liquid approaches pure ethanol. The water coefficient (squares, dashed "
    f"line) is 1 at the water-rich end, rises slowly to {sig(row[4], 3)} at x = {f(row[0], 3)} and "
    f"to {sig(EW[-1][4], 3)} at x = {f(EW[-1][0], 3)}. Both curves stay at or above 1 everywhere."))

# ---------------------------------------------------------------------------------------
# The solute: molality against mole fraction
# ---------------------------------------------------------------------------------------
xb_b = 0.100
xb_x = xb_b * M_W / (1 + xb_b * M_W)
xb_approx = xb_b * M_W
val.add("s75-xb-b", f(xb_b, 3))
val.add("s75-xb-pct", sig(100 * (xb_approx / xb_x - 1), 2))

# ---------------------------------------------------------------------------------------
# Ions: NaCl at 0.0100, ionic strength, quick example, the Coulomb energy
# ---------------------------------------------------------------------------------------
val.add("s75-ca-g2", sig(CACL2[0.01]["gamma_pm"], 3))
# quick example: 0.150 NaCl + 0.0100 MgSO4 per kg
qe_na, qe_mg = 0.150, 0.0100
qe_I_na = 0.5 * (qe_na * 1 + qe_na * 1)
qe_I_mg = 0.5 * (qe_mg * 4 + qe_mg * 4)
qe_I = qe_I_na + qe_I_mg
val.add("s75-qe-na", f(qe_na, 3))
val.add("s75-qe-mg", f(qe_mg, 4))
val.add("s75-qe-Ina", f(qe_I_na, 3))
val.add("s75-qe-Img", f(qe_I_mg, 4))
val.add("s75-qe-I", f(qe_I, 3))
val.add("s75-qe-share", f(100 * qe_I_mg / qe_I, 0))
val.add("s75-qe-ions", f(100 * 2 * qe_mg / (2 * qe_mg + 2 * qe_na), 0))
# Coulomb energy of two monovalent ions at their mean spacing, in units of k_B T
rho_w = species("H2O", "liquid_states_1bar")[2]
assert abs(rho_w["T"] - 298.15) < 1e-9
RHO_W = rho_w["rho"] * 1000 * M_W                     # kg m-3


def coulomb_ratio(b):
    n = 2 * b * RHO_W * const("N_A")                  # ions per m3 (solution volume ~ water)
    r = n ** (-1 / 3)
    E = const("e") ** 2 / (4 * math.pi * const("epsilon_0") * EPS[298.144]["eps_r"] * r)
    return r, E / (const("k_B") * T)


def debye_length(I):
    """thickness of the ionic atmosphere (Debye length) in water at 298.15 K, I in mol kg-1."""
    kappa2 = (2 * const("e") ** 2 * const("N_A") * RHO_W * I
              / (const("epsilon_0") * EPS[298.144]["eps_r"] * const("k_B") * T))
    return 1 / math.sqrt(kappa2)


val.add("s75-dl-I1", "0.00100")
val.add("s75-dl-I2", "0.100")
val.add("s75-dl-1", sig(debye_length(0.001) * 1e9, 2))
val.add("s75-dl-2", sig(debye_length(0.1) * 1e9, 2))
assert abs(debye_length(0.001) / debye_length(0.1) - 10) < 1e-9
r1, c1 = coulomb_ratio(0.100)
val.add("s75-cb-b", f(0.100, 3))
val.add("s75-cb-r", sig(r1 * 1e9, 2))
val.add("s75-cb-ratio", sig(c1, 2))
assert 0.2 < c1 < 0.5

# ---------------------------------------------------------------------------------------
# Limiting law against the data: NaCl in the text
# ---------------------------------------------------------------------------------------
for key, b in (("1", 0.001), ("2", 0.01), ("3", 0.1)):
    g_dh = dh(b, 1, 1)
    val.add(f"s75-na-b{key}", {"1": "0.00100", "2": "0.0100", "3": "0.100"}[key])
    val.add(f"s75-na-dh{key}", sig(g_dh, 3))
    val.add(f"s75-na-g{key}", sig(NACL[b]["gamma_pm"], 3))
    val.add(f"s75-na-dev{key}", sig(100 * (1 - g_dh / NACL[b]["gamma_pm"]), 2))
# "within ... of the measured value at 0.00100": the difference in the third decimal
val.add("s75-na-diff1", f(abs(dh(0.001, 1, 1) - NACL[0.001]["gamma_pm"]), 3))

# Figure 1: log10 gamma_pm against sqrt(I/b°), NaCl and CaCl2, with the limiting-law lines
DH_X, DH_Y = (0, 0.6), (-0.42, 0.02)
na_pts = [(math.sqrt(m), math.log10(r["gamma_pm"])) for m, r in sorted(NACL.items()) if m <= 0.3 + 1e-9]
ca_pts = [(math.sqrt(3 * m), math.log10(r["gamma_pm"])) for m, r in sorted(CACL2.items())
          if 3 * m <= 0.36 + 1e-9]
fig, ax = plt.subplots(figsize=(3.25, 2.55))
xv = np.linspace(0, DH_X[1], 50)
ax.axhline(0.0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.plot(xv, -A25 * 1 * xv, color=GARNET, lw=1.2, ls="-", zorder=2)
ax.plot(xv, -A25 * 2 * xv, color=BLUE, lw=1.2, ls=(0, (5, 2)), zorder=2)
ax.plot(*zip(*na_pts), ls="none", marker="o", ms=3.4, color=GARNET, zorder=3)
ax.plot(*zip(*ca_pts), ls="none", marker="s", ms=3.4, color=BLUE, zorder=3)
ax.text(0.50, -0.100, "NaCl", color=GARNET, ha="center", va="center")
ax.text(0.50, -0.318, "CaCl$_2$", color=BLUE, ha="center", va="center")
# limiting-law labels set along their lines (angle in data coordinates), clear of the lines
for zz, x0, dy, col, va in ((1, 0.345, 0.012, GARNET, "bottom"), (2, 0.075, -0.016, BLUE, "top")):
    ax.text(x0, -A25 * zz * x0 + dy, f"limiting law, $|z_+z_-|={zz}$", color=col, ha="left", va=va,
            fontsize=7.5, rotation=math.degrees(math.atan(-A25 * zz)), rotation_mode="anchor",
            transform_rotates_text=True)
ax.set_xlim(*DH_X)
ax.set_ylim(*DH_Y)
ax.set_xlabel("Square root of ionic strength, $(I/b^\\circ)^{1/2}$".replace("^\\circ", "°"))
ax.set_ylabel("Log of mean activity coefficient, $\\log_{10}\\,\\gamma_\\pm$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_05_dh." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch07_05_dh.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Salt", "Molality/(mol kg⁻¹)", "Square root of I/b°",
                "Mean activity coefficient, measured", "log10 of mean activity coefficient, measured",
                "log10 of mean activity coefficient, limiting law"])
    for m, r in sorted(NACL.items()):
        if m <= 0.3 + 1e-9:
            x = math.sqrt(m)
            w.writerow(["NaCl", f"{m:g}", f(x, 4), f"{r['gamma_pm']}", f(math.log10(r["gamma_pm"]), 4),
                        f(-A25 * x, 4)])
    for m, r in sorted(CACL2.items()):
        if 3 * m <= 0.36 + 1e-9:
            x = math.sqrt(3 * m)
            w.writerow(["CaCl2", f"{m:g}", f(x, 4), f"{r['gamma_pm']}", f(math.log10(r["gamma_pm"]), 4),
                        f(-2 * A25 * x, 4)])
na_last = max(m for m in NACL if m <= 0.3 + 1e-9)
ca_last = max(m for m in CACL2 if 3 * m <= 0.36 + 1e-9)
val.add("s75-fig-na-max", f"{na_last:g}")
val.add("s75-fig-ca-max", f"{ca_last:g}")
val.add("s75-fig-na-lgmax", f(math.log10(NACL[na_last]["gamma_pm"]), 3).lstrip("-"))
val.add("s75-fig-na-dhmax", f(A25 * math.sqrt(na_last), 3))
val.add("s75-fig-ca-lgmax", f(math.log10(CACL2[ca_last]["gamma_pm"]), 3).lstrip("-"))
val.add("s75-fig-ca-dhmax", f(2 * A25 * math.sqrt(3 * ca_last), 3))
# the dashed CaCl2 line leaves the plot at the bottom; describe the last square where it is visible
ca_exit = DH_Y[0] / (-2 * A25)
ca_vis = max(m for m in CACL2 if math.sqrt(3 * m) <= ca_exit)
assert ca_exit < math.sqrt(3 * ca_last)
val.add("s75-fig-alt", (
    "Graph of log mean activity coefficient against square root of ionic strength: "
    "NaCl and CaCl2 meet their limiting-law lines near zero, then bend above."))
assert len(dict(val.items)["s75-fig-alt"]) <= 155
val.add("s75-fig-long", (
    f"The horizontal axis shows the square root of I/b° from {DH_X[0]} to {DH_X[1]}, the vertical "
    f"axis log10 of the mean activity coefficient from −{abs(DH_Y[0])} to {DH_Y[1]}. A dotted "
    "line marks zero. Two straight lines start at the origin: the limiting law "
    f"for a 1:1 salt (solid), slope −{sig(A25, 3)}, and for CaCl2 (dashed), twice as steep. "
    "Measured NaCl values (circles) lie on the solid line at the smallest ionic strengths "
    "and curve above it as the ionic strength grows; at "
    f"{na_last:g} mol/kg they reach −{f(math.log10(NACL[na_last]['gamma_pm']), 3).lstrip('-')} "
    f"against −{f(A25 * math.sqrt(na_last), 3)} on the line. Measured CaCl2 values (squares) "
    "start on the dashed line, fall faster than NaCl, and bend above their line; at "
    f"{ca_vis:g} mol/kg of CaCl2 (ionic strength {3 * ca_vis:g} mol/kg) they "
    f"reach −{f(math.log10(CACL2[ca_vis]['gamma_pm']), 3).lstrip('-')} "
    f"against −{f(2 * A25 * math.sqrt(3 * ca_vis), 3)} on the line, which leaves the bottom of the "
    f"plot near a square root of {f(ca_exit, 2)}. The last squares, at {ca_last:g} mol/kg "
    f"(ionic strength {3 * ca_last:g} mol/kg), reach "
    f"−{f(math.log10(CACL2[ca_last]['gamma_pm']), 3).lstrip('-')}."))
assert len(dict(val.items)["s75-fig-long"].split()) <= 150

# ---------------------------------------------------------------------------------------
# Worked example: CaCl2 at 0.00100 and 0.0100 mol kg-1; Your turn: NaCl at 0.0100
# ---------------------------------------------------------------------------------------
for key, b, bs in (("a", 0.001, "0.00100"), ("b", 0.01, "0.0100")):
    I = 0.5 * (b * 4 + 2 * b * 1)
    sq = sig(math.sqrt(I), 3)
    lg = -A * 2 * math.sqrt(I)                        # full precision (D24, PC-031); A as stated
    lg_s = sig(abs(lg), 3)
    g = 10 ** lg
    g_s = f(g, 3)
    gm = sig(CACL2[b]["gamma_pm"], 3)
    val.add(f"s75-ex-b{key}", bs)
    val.add(f"s75-ex-bCl{key}", {"a": "0.00200", "b": "0.0200"}[key])
    val.add(f"s75-ex-I{key}", {"a": "0.00300", "b": "0.0300"}[key])
    assert abs(I - pr(dict(val.items)[f"s75-ex-I{key}"])) < 1e-12
    val.add(f"s75-ex-sq{key}", sq)
    val.add(f"s75-ex-lg{key}", lg_s)
    val.add(f"s75-ex-g{key}", g_s)
    val.add(f"s75-ex-gm{key}", gm)
    val.add(f"s75-ex-dev{key}", sig(100 * (1 - g / CACL2[b]["gamma_pm"]), 2))
assert pr(dict(val.items)["s75-ex-deva"]) < 2 and pr(dict(val.items)["s75-ex-devb"]) > 5
# Your turn: NaCl at a molality the text does not quote (0.00500 mol kg-1)
yt_b = 0.005
yt_sq = sig(math.sqrt(yt_b), 3)
yt_lg = sig(A * math.sqrt(yt_b), 3)
yt_g = f(10 ** (-A * math.sqrt(yt_b)), 3)
yt_gm = sig(NACL[yt_b]["gamma_pm"], 3)
val.add("s75-yt-b", "0.00500")
val.add("s75-yt-sq", yt_sq)
val.add("s75-yt-lg", yt_lg)
val.add("s75-yt-g", yt_g)
val.add("s75-yt-gm", yt_gm)
val.add("s75-yt-dev", sig(100 * (1 - 10 ** (-A * math.sqrt(yt_b)) / NACL[yt_b]["gamma_pm"]), 2))

# ---------------------------------------------------------------------------------------
# In practice: water activity of foods
# ---------------------------------------------------------------------------------------
GROW = {r["group"]: r for r in DATA["materials"]["food_water_activity"]["growth_minimum_manitoba"]["value"]}
FOODS = {r["food"]: r for r in DATA["materials"]["food_water_activity"]["foods_manitoba"]["value"]}
val.add("s75-ip-bact", f(GROW["most gram-positive bacteria"]["a_w_min"], 2))
val.add("s75-ip-gneg", f(GROW["most gram-negative bacteria"]["a_w_min"], 2))
val.add("s75-ip-yeast", f(GROW["most yeasts"]["a_w_min"], 2))
val.add("s75-ip-mold", f(GROW["most molds"]["a_w_min"], 2))
xer = GROW["xerophilic molds and osmophilic yeasts"]
val.add("s75-ip-xlo", f(xer["a_w_min_low"], 2))
val.add("s75-ip-xhi", f(xer["a_w_max_high"], 2))
val.add("s75-ip-meat", f(FOODS["fresh meat and fish"]["a_w_low"], 2))
val.add("s75-ip-salami", f(FOODS["salami"]["a_w_low"], 2))
val.add("s75-ip-jamlo", f(FOODS["jams, marmalades, jellies"]["a_w_low"], 2))
val.add("s75-ip-jamhi", f(FOODS["jams, marmalades, jellies"]["a_w_high"], 2))
val.add("s75-ip-frlo", f(FOODS["dried fruits"]["a_w_low"], 2))
val.add("s75-ip-frhi", f(FOODS["dried fruits"]["a_w_high"], 2))
assert aw_sat < GROW["halophilic bacteria"]["a_w_min"] + 0.01

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 ethanol-water at x = 0.244 (101.3 kPa): activities and activity coefficients
e1 = [e for e in EW if abs(e[0] - 0.244) < 1e-9][0]
e1_x, e1_T, e1_y = e1[0], e1[1], e1[2]
# printed in bar at 1 atm, the chapter's one form for the atmospheric pressure (chapter editor, C7):
# the data set's 101.3 kPa is 1 atm to its four figures
ATM_BAR = DATA["standards"]["atm"]["value"] / 1e5
val.add("s75-atm", "1")
val.add("s75-atm-bar", f(ATM_BAR, 5))
e1_pE = sig(pstar_eth(e1_T) / 100.0, 4)                      # bar
e1_pW = sig(pstar_w(e1_T) / 100.0, 4)
e1_aE_v = e1_y * ATM_BAR / pr(e1_pE)            # vapor pressures as the prompt states them
e1_aW_v = (1 - e1_y) * ATM_BAR / pr(e1_pW)
e1_aE, e1_aW = sig(e1_aE_v, 3), sig(e1_aW_v, 3)
val.add("s75-e1-x", f(e1_x, 3))
val.add("s75-e1-T", f(e1_T, 2))
val.add("s75-e1-y", f(e1_y, 3))
val.add("s75-e1-yW", f(1 - e1_y, 3))
val.add("s75-e1-xW", f(1 - e1_x, 3))
val.add("s75-e1-pE", e1_pE)
val.add("s75-e1-pW", e1_pW)
val.add("s75-e1-ppE", sig(e1_y * ATM_BAR, 3))
val.add("s75-e1-ppW", sig((1 - e1_y) * ATM_BAR, 3))
val.add("s75-e1-aE", e1_aE)
val.add("s75-e1-aW", e1_aW)
val.add("s75-e1-gE", sig(e1_aE_v / e1_x, 3))
val.add("s75-e1-gW", sig(e1_aW_v / (1 - e1_x), 3))
assert e1_aE_v / e1_x > 1 and e1_aW_v / (1 - e1_x) > 1

# E-solute: a neutral solute on the molality scale (illustrative gamma_B, as in E3)
es_b, es_g = 0.500, 1.040
es_Mw = f(M_W * 1000, 4)                              # 18.0153 g mol-1, as printed elsewhere
es_nw_v = 1000 / pr(es_Mw)                            # mol of water per kg
es_nw = f(es_nw_v, 2)
es_ln = sig(math.log(es_g), 3)
es_mu = sig(R * T * math.log(es_g), 3)                # full precision (D24)
es_x_v = es_b / (es_nw_v + es_b)
es_xa_v = es_b * pr(es_Mw) / 1000
es_x, es_xa = sig(es_x_v, 3), sig(es_xa_v, 3)
val.add("s75-es-b", f(es_b, 3))
val.add("s75-es-g", f(es_g, 3))
val.add("s75-es-a", f(es_g * es_b, 3))
val.add("s75-es-ln", es_ln)
val.add("s75-es-mu", es_mu)
val.add("s75-es-Mw", es_Mw)
val.add("s75-es-nw", es_nw)
val.add("s75-es-x", es_x)
val.add("s75-es-xa", es_xa)
val.add("s75-es-pct", sig(100 * (es_xa_v / es_x_v - 1), 1))
assert es_nw == dict(val.items)["s75-sat-nw"]

# E2 ionic strength at 0.0200 mol kg-1
e2_b = 0.0200
val.add("s75-e2-b", "0.0200")
for k, (nu_p, z_p, nu_m, z_m) in {"nacl": (1, 1, 1, 1), "cacl2": (1, 2, 2, 1),
                                  "na2so4": (2, 1, 1, 2), "mgso4": (1, 2, 1, 2)}.items():
    I = 0.5 * (nu_p * e2_b * z_p**2 + nu_m * e2_b * z_m**2)
    val.add(f"s75-e2-I-{k}", f(I, 4))
    val.add(f"s75-e2-r-{k}", f"{I / e2_b:.0f}")

# E3 gamma_pm from illustrative single-ion coefficients for CaCl2
e3_gp, e3_gm = 0.60, 0.85
e3_ln = (math.log(e3_gp) + 2 * math.log(e3_gm)) / 3
e3_lnp, e3_lnm = f(math.log(e3_gp), 4), f(math.log(e3_gm), 4)
e3_lnpm = e3_ln                                       # full precision (D24)
val.add("s75-e3-gp", f(e3_gp, 2))
val.add("s75-e3-gm", f(e3_gm, 2))
val.add("s75-e3-lnp", e3_lnp.lstrip("-"))
val.add("s75-e3-lnm", e3_lnm.lstrip("-"))
val.add("s75-e3-ln", f(abs(e3_lnpm), 4))
val.add("s75-e3-g", f(math.exp(e3_lnpm), 3))
val.add("s75-e3-prod", f(e3_gp * e3_gm**2, 4))
assert f(math.exp(e3_lnpm), 3) == f((e3_gp * e3_gm**2) ** (1 / 3), 3)

# E4 limiting law for NaCl at 0.200 and 1.00 mol kg-1 against the measured values
# (0.200, not the 0.100 the text works; distinct from P1's 0.0200 and 0.0500)
for k, b, bs in (("a", 0.2, "0.200"), ("b", 1.0, "1.00")):
    sq = sig(math.sqrt(b), 3)
    g_v = 10 ** (-A * math.sqrt(b))                   # full precision (D24); A as stated
    lg = sig(A * math.sqrt(b), 3)
    g = f(g_v, 3)
    gm = f(NACL[b]["gamma_pm"], 3)
    val.add(f"s75-e4-b{k}", bs)
    val.add(f"s75-e4-sq{k}", sq)
    val.add(f"s75-e4-lg{k}", lg)
    val.add(f"s75-e4-g{k}", g)
    val.add(f"s75-e4-gm{k}", gm)
    val.add(f"s75-e4-dev{k}", sig(100 * (1 - g_v / NACL[b]["gamma_pm"]), 2))

# E5 jam treated as an ideal sucrose solution, 65.0 mass percent sucrose
e5_w = 65.0
n_s_v = e5_w / pr(f(M_SUC * 1000, 2))                # mol per 100 g, molar masses as stated
n_w_v = (100 - e5_w) / pr(f(M_W * 1000, 4))
n_s, n_w = sig(n_s_v, 4), sig(n_w_v, 4)
e5_x = n_w_v / (n_w_v + n_s_v)                       # full precision (D24)
val.add("s75-e5-w", f(e5_w, 1))
val.add("s75-e5-ww", f(100 - e5_w, 1))
val.add("s75-e5-Ms", f(M_SUC * 1000, 2))
val.add("s75-e5-Mw", f(M_W * 1000, 4))           # as P2 and Sections 3.1-4.3 print it
assert n_w == sig((100 - e5_w) / pr(f(M_W * 1000, 4)), 4)
val.add("s75-e5-ns", n_s)
val.add("s75-e5-nw", n_w)
val.add("s75-e5-x", f(e5_x, 3))
assert pr(f(e5_x, 3)) > GROW["most yeasts"]["a_w_min"]
assert FOODS["jams, marmalades, jellies"]["a_w_high"] <= GROW["most molds"]["a_w_min"]
val.add("s75-e5-glo", f(FOODS["jams, marmalades, jellies"]["a_w_low"] / e5_x, 2))
val.add("s75-e5-ghi", f(FOODS["jams, marmalades, jellies"]["a_w_high"] / e5_x, 2))

# E6 the share nu RT ln gamma_pm for CaCl2 and NaCl at 0.0100 mol kg-1
RT = R * T
val.add("s75-e6-RT", f"{RT:.0f}")                      # 2479: four digits ungrouped (D25)
E6 = {}
for k, nu, g in (("ca", 3, CACL2[0.01]["gamma_pm"]), ("na", 2, NACL[0.01]["gamma_pm"])):
    g_s = sig(g, 3)                                   # the measured value as the prompt states it
    ln_v = math.log(pr(g_s))
    ln_s = f(ln_v, 4)
    share = nu * RT * ln_v / 1000                     # full precision (D24)
    E6[k] = (ln_v, share)
    val.add(f"s75-e6-{k}-g", g_s)
    val.add(f"s75-e6-{k}-ln", ln_s.lstrip("-"))
    val.add(f"s75-e6-{k}-mu", sig(abs(share), 3))
val.add("s75-e6-lnratio", sig(E6["ca"][0] / E6["na"][0], 2))
val.add("s75-e5-basis", "100")     # g of liquid, the basis of the calculation
val.add("s75-gkg", "1000")         # g per kg
val.add("s75-e6-ratio", sig(E6["ca"][1] / E6["na"][1], 2))

# P1 molality at which the limiting law falls 5% below the measured NaCl value
p1 = []
for b, bs in ((0.02, "0.0200"), (0.05, "0.0500")):
    sq = sig(math.sqrt(b), 3)
    lg = sig(A * math.sqrt(b), 3)
    g_v = 10 ** (-A * math.sqrt(b))                   # full precision (D24); A as stated
    g = f(g_v, 3)
    gm = f(NACL[b]["gamma_pm"], 3)
    dev = 100 * (1 - g_v / NACL[b]["gamma_pm"])
    p1.append((b, bs, sq, lg, g, gm, dev))
for k, (b, bs, sq, lg, g, gm, dev) in zip(("a", "b"), p1):
    val.add(f"s75-p1-b{k}", bs)
    val.add(f"s75-p1-sq{k}", sq)
    val.add(f"s75-p1-lg{k}", lg)
    val.add(f"s75-p1-g{k}", g)
    val.add(f"s75-p1-gm{k}", gm)
    val.add(f"s75-p1-dev{k}", f(dev, 1))
da, db = p1[0][6], p1[1][6]                           # full precision (D24)
assert da < 5 < db
p1_b = 0.02 + (5 - da) / (db - da) * 0.03
val.add("s75-p1-pct", "5")
val.add("s75-p1-b", sig(p1_b, 2))
# the full table (every row) as a check: the 5% crossing lies between the same rows
rows = sorted(m for m in NACL if m <= 0.1)
devs = [(m, 1 - dh(m, 1, 1) / NACL[m]["gamma_pm"]) for m in rows]
assert [m for m, d in devs if d < 0.05][-1] == 0.02 and [m for m, d in devs if d >= 0.05][0] == 0.05

# P2 water activity of CaCl2 and NaCl solutions at 1.00 mol kg-1 against the ideal count
p2_b = 1.0
nw_v = 1000 / pr(f(M_W * 1000, 4))                    # molar mass as the prompt states it
nw_s = f(nw_v, 2)
aw_ca = CACL2[1.0]["a_w"]
aw_na = math.exp(-2 * p2_b * M_W * NACL[1.0]["phi"])
xw_ca = nw_v / (nw_v + 3 * p2_b)                      # full precision (D24)
xw_na = nw_v / (nw_v + 2 * p2_b)
val.add("s75-p2-b", "1.00")
val.add("s75-p2-nw", nw_s)
val.add("s75-p2-awca", f(aw_ca, 4))
val.add("s75-p2-awna", f(aw_na, 4))      # from Hamer and Wu's osmotic coefficient (registry derive)
val.add("s75-p2-Mw", f(M_W * 1000, 4))
val.add("s75-p2-xwca", f(xw_ca, 4))
val.add("s75-p2-xwna", f(xw_na, 4))
g_ca = aw_ca / xw_ca
g_na = aw_na / xw_na
val.add("s75-p2-gca", f(g_ca, 4))
val.add("s75-p2-gna", f(g_na, 4))
val.add("s75-p2-rhca", f(100 * aw_ca, 1))
val.add("s75-p2-rhna", f(100 * aw_na, 1))
assert g_ca < 1 < g_na
# share of the water-activity difference that the ideal count explains (full precision, D24)
p2_daw = aw_na - aw_ca
p2_dxw = xw_na - xw_ca
val.add("s75-p2-daw", f(p2_daw, 4))
val.add("s75-p2-dxw", f(p2_dxw, 4))
val.add("s75-p2-share", f(100 * p2_dxw / p2_daw, 0))

# P3 Coulomb energy at the mean ion spacing, 0.00100 and 0.100 mol kg-1 NaCl
val.add("s75-p3-rho", f(RHO_W, 1))
val.add("s75-p3-kT", sig(const("k_B") * T * 1e21, 3))      # in 1e-21 J
for k, b, bs in (("a", 0.001, "0.00100"), ("b", 0.1, "0.100")):
    n = 2 * b * RHO_W * const("N_A")
    r = n ** (-1 / 3)
    n_exp = int(math.floor(math.log10(n)))
    n_mant = sig(n / 10**n_exp, 3)                         # printed as n_mant x 10^n_exp m-3
    r_s = sig(r * 1e9, 3)                                  # nm, full precision (D24)
    val.add(f"s75-p3-n{k}-mant", n_mant)
    val.add(f"s75-p3-n{k}-exp", str(n_exp))
    # e^2/(4 pi eps0), eps_r and k_B T as the challenge states them; r unrounded
    e2_st = pr(sig(const("e") ** 2 / (4 * math.pi * const("epsilon_0")) * 1e28, 4)) * 1e-28
    E = e2_st / (pr(sig(EPS[298.144]["eps_r"], 3)) * r)
    E_s = sig(E * 1e21, 3)
    val.add(f"s75-p3-b{k}", bs)
    val.add(f"s75-p3-r{k}", r_s)
    val.add(f"s75-p3-E{k}", E_s)
    val.add(f"s75-p3-q{k}", sig(E * 1e21 / pr(sig(const("k_B") * T * 1e21, 3)), 2))
val.add("s75-p3-cuberoot", sig(100 ** (1 / 3), 3))
val.add("s75-p3-e2", sig(const("e") ** 2 / (4 * math.pi * const("epsilon_0")) * 1e28, 4))   # 1e-28 J m

# values are pasted into TeX: no comment or special characters (the {,} thousands group is allowed)
for key, text in val.items:
    t = text.replace("{,}", "")
    assert not any(c in t for c in "%#&_\\{}~$^"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
val.write()

print("A25 %.5f (3A_phi/ln10 %.5f) lo %.4f hi %.4f" % (A25, 3 * APHI[298.144] / LN10, A_lo, A_hi))
print("sat NaCl: a_w %.4f x_w %.4f g %.4f" % (aw_sat, xw_sat, aw_sat / xw_sat))
print("EW 0.488:", row, " dilute:", dil)
print("coulomb ratio at 0.1:", r1, c1)
print("P1 b:", p1_b, [(d[0], d[6]) for d in p1])
print("P2:", aw_ca, xw_ca, g_ca, aw_na, xw_na, g_na)
for k, v in val.items:
    if k.startswith(("s75-ex", "s75-yt", "s75-e", "s75-p", "s75-na")):
        print(k, v)
