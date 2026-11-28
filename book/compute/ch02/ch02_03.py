"""Section 2.3 Heat capacity and enthalpy: every number, both figures and their data.

Writes compute/out/ch02_03.tex (values for the text, table, boxes, exercises, solutions, alt
text and long descriptions) and figures/ch02_03_cp_gases.{pdf,svg,csv},
figures/ch02_03_u_h.{pdf,svg,csv}.

Registry values used: the gas constant (k_B N_A) and the NIST Shomate heat-capacity
coefficients of N2, CO2 and Ar (registry/data.json, species/*/cp_shomate). In the book the
Shomate letters A, B, C, D, E are written c_0, c_1, c_2, c_3, c_-2 (the subscript is the power of
tau = T/(1000 K)), because A-E already have meanings in Part I (notation proposal in the writer
note). Input conditions (amounts, temperatures) are chosen here, once, and reach the text through
\\val like every computed result. All gases are treated as ideal.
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
from registry import ROOT, Values, gas_constant, species  # noqa: E402

R = gas_constant()          # J K-1 mol-1 (exact: k_B N_A)
TREF = 1000.0               # K, the Shomate scale: tau = T/(1000 K)

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"

SHOMATE = {g: species(g, "cp_shomate") for g in ("N2", "CO2", "Ar")}


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    d = max(d, 0)
    return f"{round(x, d):.{d}f}"


def dec(x, d):
    """x with d decimals; a minus sign is written by the TeX source where needed."""
    return f"{x:.{d}f}"


def coeffs(gas, T):
    """Shomate set (dict) valid at temperature T (K); a set ends where the next begins."""
    for s in SHOMATE[gas]:
        if s["T_min"] - 1e-9 <= T <= s["T_max"] + 1e-9:
            return s
    raise ValueError(f"{gas}: no Shomate set for {T} K")


def cp(gas, T):
    """Molar heat capacity at constant pressure, J K-1 mol-1 (NIST Shomate form)."""
    s, t = coeffs(gas, T), T / TREF
    return s["A"] + s["B"] * t + s["C"] * t**2 + s["D"] * t**3 + s["E"] / t**2


def dH_terms(s, Ti, Tf):
    """The five terms of Delta H_m (J mol-1) for one Shomate set between Ti and Tf:
    (1000 K) [c0 dtau + c1 d(tau^2)/2 + c2 d(tau^3)/3 + c3 d(tau^4)/4 - c_-2 d(1/tau)]."""
    a, b = Ti / TREF, Tf / TREF
    return [TREF * s["A"] * (b - a),
            TREF * s["B"] * (b**2 - a**2) / 2,
            TREF * s["C"] * (b**3 - a**3) / 3,
            TREF * s["D"] * (b**4 - a**4) / 4,
            -TREF * s["E"] * (1 / b - 1 / a)]


def dH(gas, Ti, Tf):
    """Molar enthalpy change (J mol-1) on heating at constant pressure from Ti to Tf (one set)."""
    s = coeffs(gas, Ti)
    assert Ti >= s["T_min"] - 1e-9 and Tf <= s["T_max"] + 1e-9, (gas, Ti, Tf)
    return sum(dH_terms(s, Ti, Tf))


# Check the integration against numerical quadrature and against the NIST enthalpy tables
# printed next to the coefficients (H - H298.15 in kJ/mol, recorded in the registry "check").
_T = np.linspace(300.0, 1000.0, 20001)
_num = np.sum(0.5 * (np.array([cp("CO2", x) for x in _T[1:]]) +
                     np.array([cp("CO2", x) for x in _T[:-1]])) * np.diff(_T))
assert abs(_num - dH("CO2", 300.0, 1000.0)) < 0.05, _num
assert abs(dH("CO2", 300.0, 1000.0) / 1e3 - (33.40 - 0.07)) < 0.02
assert abs(dH("N2", 300.0, 500.0) / 1e3 - (5.91 - 0.05)) < 0.02
assert abs(cp("N2", 300.0) - 29.12) < 0.01 and abs(cp("CO2", 1000.0) - 54.30) < 0.02

val = Values("ch02_03")
val.add("s23-R", sig(R, 4))
val.add("s23-tref", f"{TREF:.0f}")

# ---------------------------------------------------------------------------------------
# Lead: 1.00 mol of nitrogen at 298 K warmed by 10.0 K, at constant volume and at constant p
# (C_V,m = C_p,m - R for an ideal gas; C_p,m at 298.15 K from the Shomate fit)
# ---------------------------------------------------------------------------------------
cp_n2 = cp("N2", 298.15)
cv_n2 = cp_n2 - R
lead_n, lead_dT = 1.00, 10.0
val.add("s23-lead-n", "1.00")
val.add("s23-lead-T", "298")
val.add("s23-lead-dT", "10.0")
val.add("s23-lead-qV", sig(lead_n * cv_n2 * lead_dT))
val.add("s23-lead-qp", sig(lead_n * cp_n2 * lead_dT))
val.add("s23-lead-w", sig(lead_n * R * lead_dT))          # n R dT, J (magnitude of the work)
val.add("s23-cp-n2", sig(cp_n2, 4))
val.add("s23-cv-n2", sig(cv_n2, 4))

# ---------------------------------------------------------------------------------------
# Ideal-gas limits: monatomic (translation only) and linear (translation + rotation)
# ---------------------------------------------------------------------------------------
val.add("s23-cvm-mono", sig(1.5 * R, 4))
val.add("s23-cpm-mono", sig(2.5 * R, 5))                  # 5 s.f., compared with argon
val.add("s23-cp-ar", sig(cp("Ar", 298.15), 5))
val.add("s23-ar-Tmin", f"{SHOMATE['Ar'][0]['T_min']:.0f}")
val.add("s23-ar-Tmax", f"{SHOMATE['Ar'][0]['T_max']:.0f}")
assert max(abs(cp("Ar", x) - cp("Ar", 298.15)) for x in (298.0, 1000.0, 6000.0)) < 1e-4
val.add("s23-cpm-lin", sig(3.5 * R, 4))
val.add("s23-cvm-lin", sig(2.5 * R, 4))

# Quick example: 0.500 mol of argon in a sealed rigid flask, 298 K -> 348 K
qe_n, qe_Ti, qe_Tf = 0.500, 298.0, 348.0
qe_q = qe_n * 1.5 * R * (qe_Tf - qe_Ti)
qe_dH = qe_n * 2.5 * R * (qe_Tf - qe_Ti)
val.add("s23-qe-n", "0.500")
val.add("s23-qe-Ti", "298")
val.add("s23-qe-Tf", "348")
val.add("s23-qe-dT", f"{qe_Tf - qe_Ti:.0f}")
val.add("s23-qe-q", sig(qe_q))
val.add("s23-qe-dH", sig(qe_dH))
val.add("s23-qe-nrdt", sig(qe_n * R * (qe_Tf - qe_Ti)))      # Delta(pV) = n R Delta T, J
assert abs(qe_q + qe_n * R * (qe_Tf - qe_Ti) - qe_dH) < 1e-9

# ---------------------------------------------------------------------------------------
# Temperature dependence (figure 2.x and text)
# ---------------------------------------------------------------------------------------
FT0, FT1 = 300.0, 1000.0
val.add("s23-fT0", f"{FT0:.0f}")
val.add("s23-fT1", f"{FT1:.0f}")
val.add("s23-n2-cp300", sig(cp("N2", FT0), 4))
val.add("s23-n2-cp1000", sig(cp("N2", FT1), 4))
val.add("s23-co2-cp300", sig(cp("CO2", FT0), 4))
val.add("s23-co2-cp1000", sig(cp("CO2", FT1), 4))
val.add("s23-co2-rise-pct", f"{100 * (cp('CO2', FT1) / cp('CO2', FT0) - 1):.0f}")
val.add("s23-n2-rise-pct", f"{100 * (cp('N2', FT1) / cp('N2', FT0) - 1):.0f}")

# Table of coefficients, rounded to 4 decimals (the NIST values carry 6-7 significant figures)
TABLE = [("n2a", SHOMATE["N2"][0]), ("n2b", SHOMATE["N2"][1]), ("co2", SHOMATE["CO2"][0])]
for tag, s in TABLE:
    val.add(f"s23-tab-{tag}-Tmin", f"{s['T_min']:.0f}")
    val.add(f"s23-tab-{tag}-Tmax", f"{s['T_max']:.0f}")
    for key, letter in (("c0", "A"), ("c1", "B"), ("c2", "C"), ("c3", "D"), ("cm2", "E")):
        x = round(s[letter], 4)
        val.add(f"s23-tab-{tag}-{key}", ("-" if x < 0 else "") + dec(abs(x), 4))
# the same coefficients as plain magnitudes, for use inside equations (sign written in TeX)
for key, letter in (("c0", "A"), ("c1", "B"), ("c2", "C"), ("c3", "D"), ("cm2", "E")):
    val.add(f"s23-co2-{key}", dec(abs(SHOMATE["CO2"][0][letter]), 4))
    val.add(f"s23-n2a-{key}", dec(abs(SHOMATE["N2"][0][letter]), 4))

# ---------------------------------------------------------------------------------------
# Worked example: 2.00 mol of carbon dioxide heated at constant pressure, 300 K -> 1000 K
# ---------------------------------------------------------------------------------------
ex_n, ex_Ti, ex_Tf = 2.00, 300.0, 1000.0
s = coeffs("CO2", ex_Ti)
ta, tb = ex_Ti / TREF, ex_Tf / TREF
terms = dH_terms(s, ex_Ti, ex_Tf)
ex_dHm = sum(terms)
ex_q = ex_n * ex_dHm
ex_cp_i = cp("CO2", ex_Ti)
ex_qconst = ex_n * ex_cp_i * (ex_Tf - ex_Ti)
ex_w = -ex_n * R * (ex_Tf - ex_Ti)
val.add("s23-ex-n", "2.00")
val.add("s23-ex-Ti", "300")
val.add("s23-ex-Tf", "1000")
val.add("s23-ex-taui", "0.300")
val.add("s23-ex-tauf", "1.000")
val.add("s23-ex-d1", dec(tb - ta, 3))
val.add("s23-ex-d2", dec(tb**2 - ta**2, 3))
val.add("s23-ex-d3", dec(tb**3 - ta**3, 3))
val.add("s23-ex-d4", dec(tb**4 - ta**4, 4))
val.add("s23-ex-dinv", dec(abs(1 / tb - 1 / ta), 3))       # 1/tau_f - 1/tau_i is negative
assert 1 / tb - 1 / ta < 0
for k, t in enumerate(terms):                                # kJ mol-1, 2 decimals
    val.add(f"s23-ex-t{k}", ("-" if t < 0 else "") + dec(abs(t) / 1e3, 2))
val.add("s23-ex-dHm", dec(ex_dHm / 1e3, 2))
val.add("s23-ex-q", sig(ex_q / 1e3))
val.add("s23-ex-cpi", sig(ex_cp_i, 4))
val.add("s23-ex-dT", f"{ex_Tf - ex_Ti:.0f}")
val.add("s23-ex-qconst", sig(ex_qconst / 1e3))
val.add("s23-ex-low-pct", f"{100 * (1 - ex_qconst / ex_q):.0f}")
val.add("s23-ex-w", sig(ex_w / 1e3))                         # kJ, signed
val.add("s23-ex-wmag", sig(-ex_w / 1e3))
# Delta U from the unrounded q and w, rounded once (D24, PC-031, version 2). The text shows q and w
# with one more digit each, so that the printed sum reproduces the result.
val.add("s23-ex-q4", sig(ex_q / 1e3, 4))
val.add("s23-ex-wmag4", sig(-ex_w / 1e3, 4))
val.add("s23-ex-dU", dec((ex_q + ex_w) / 1e3, 1))
assert dec(float(sig(ex_q / 1e3, 4)) - float(sig(-ex_w / 1e3, 4)), 1) == dec((ex_q + ex_w) / 1e3, 1)
# Your turn: 1.00 mol of nitrogen, 300 K -> 500 K (first N2 set, valid to 500 K)
yt_n, yt_Ti, yt_Tf = 1.00, 300.0, 500.0
yt_q = yt_n * dH("N2", yt_Ti, yt_Tf)
val.add("s23-yt-n", "1.00")
val.add("s23-yt-Ti", "300")
val.add("s23-yt-Tf", "500")
val.add("s23-yt-q", sig(yt_q / 1e3))

# Closing: error of a constant heat capacity over a 10 K step for CO2 near room temperature
c_Ti, c_Tf = 298.15, 308.15
c_err = 1 - cp("CO2", c_Ti) * (c_Tf - c_Ti) / dH("CO2", c_Ti, c_Tf)
val.add("s23-small-T", "298")
val.add("s23-small-dT", "10")
val.add("s23-small-err", sig(100 * c_err, 1))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 helium in a rigid container (monatomic ideal gas), 293 K -> 373 K
e1_n, e1_Ti, e1_Tf = 0.250, 293.0, 373.0
e1_q = e1_n * 1.5 * R * (e1_Tf - e1_Ti)
val.add("s23-e1-n", "0.250")
val.add("s23-e1-Ti", "293")
val.add("s23-e1-Tf", "373")
val.add("s23-e1-dT", f"{e1_Tf - e1_Ti:.0f}")
val.add("s23-e1-q", sig(e1_q))

# E3 math skill: f(x) = k0 + k1 x - km2/x^2, integral from 1 to 2, slope of the antiderivative
k0, k1, km2, xa, xb = 3, 4, 2, 1, 2
e3_int = k0 * (xb - xa) + k1 * (xb**2 - xa**2) / 2 + km2 * (1 / xb - 1 / xa)
e3_f2 = k0 + k1 * xb - km2 / xb**2
for key, x in (("k0", k0), ("k1", k1), ("km2", km2), ("xa", xa), ("xb", xb)):
    val.add(f"s23-e3-{key}", str(x))
val.add("s23-e3-k1half", str(k1 // 2))
val.add("s23-e3-t0", str(k0 * (xb - xa)))
val.add("s23-e3-t1", str(k1 * (xb**2 - xa**2) // 2))
val.add("s23-e3-tm2", sig(abs(km2 * (1 / xb - 1 / xa)), 1))
val.add("s23-e3-int", sig(e3_int, 1))
val.add("s23-e3-f2", sig(e3_f2, 3))
assert e3_int == 8 and km2 * (1 / xb - 1 / xa) < 0

# E4 nitrogen at constant pressure, 2.00 mol, 298 K -> 348 K, constant C_p,m(298.15 K)
e4_n, e4_Ti, e4_Tf = 2.00, 298.0, 348.0
e4_q = e4_n * cp_n2 * (e4_Tf - e4_Ti)
e4_w = -e4_n * R * (e4_Tf - e4_Ti)
val.add("s23-e4-n", "2.00")
val.add("s23-e4-Ti", "298")
val.add("s23-e4-Tf", "348")
val.add("s23-e4-dT", f"{e4_Tf - e4_Ti:.0f}")
val.add("s23-e4-q", sig(e4_q / 1e3))
val.add("s23-e4-w", sig(e4_w / 1e3))
val.add("s23-e4-dU", sig((e4_q + e4_w) / 1e3))

# E5 C_p,m of nitrogen as a slope: enthalpy rise between 400 K and 500 K
e5_Ta, e5_Tb = 400.0, 500.0
e5_dH = dH("N2", e5_Ta, e5_Tb)
e5_slope = e5_dH / (e5_Tb - e5_Ta)
e5_cpmid = cp("N2", 0.5 * (e5_Ta + e5_Tb))
val.add("s23-e5-Ta", "400")
val.add("s23-e5-Tb", "500")
val.add("s23-e5-Tmid", f"{0.5 * (e5_Ta + e5_Tb):.0f}")
val.add("s23-e5-dT", f"{e5_Tb - e5_Ta:.0f}")
val.add("s23-e5-dH", sig(e5_dH / 1e3, 3))
val.add("s23-e5-slope", sig(e5_slope, 3))
val.add("s23-e5-cpmid", sig(e5_cpmid, 3))

# P1 carbon dioxide, 0.500 mol, 400 K -> 800 K at constant pressure
p1_n, p1_Ti, p1_Tf = 0.500, 400.0, 800.0
p1_terms = dH_terms(coeffs("CO2", p1_Ti), p1_Ti, p1_Tf)
p1_dHm = sum(p1_terms)
p1_q = p1_n * p1_dHm
p1_w = -p1_n * R * (p1_Tf - p1_Ti)
p1_cpmid = cp("CO2", 0.5 * (p1_Ti + p1_Tf))
p1_qmid = p1_n * p1_cpmid * (p1_Tf - p1_Ti)
val.add("s23-p1-n", "0.500")
val.add("s23-p1-Ti", "400")
val.add("s23-p1-Tf", "800")
val.add("s23-p1-Tmid", f"{0.5 * (p1_Ti + p1_Tf):.0f}")
val.add("s23-p1-dT", f"{p1_Tf - p1_Ti:.0f}")
val.add("s23-p1-taui", "0.400")
val.add("s23-p1-tauf", "0.800")
for k, t in enumerate(p1_terms):
    val.add(f"s23-p1-t{k}", ("-" if t < 0 else "") + dec(abs(t) / 1e3, 2))
val.add("s23-p1-dHm", dec(p1_dHm / 1e3, 2))
val.add("s23-p1-q", sig(p1_q / 1e3))
val.add("s23-p1-w", sig(p1_w / 1e3))
val.add("s23-p1-dU", sig((p1_q + p1_w) / 1e3))
val.add("s23-p1-wpct", f"{100 * -p1_w / p1_q:.0f}")
val.add("s23-p1-cpmid", sig(p1_cpmid, 4))
val.add("s23-p1-qmid", sig(p1_qmid / 1e3))
val.add("s23-p1-mid-pct", sig(100 * abs(1 - p1_qmid / p1_q), 1))
val.add("s23-p1-mid-dir", "below" if p1_qmid < p1_q else "above")

# P2 the same heat into nitrogen at constant volume and at constant pressure
p2_n, p2_T, p2_q = 1.00, 298.0, 500.0
p2_dTV = p2_q / (p2_n * cv_n2)
p2_dTp = p2_q / (p2_n * cp_n2)
val.add("s23-p2-n", "1.00")
val.add("s23-p2-T", "298")
val.add("s23-p2-q", f"{p2_q:.0f}")
val.add("s23-p2-dTV", sig(p2_dTV))
val.add("s23-p2-dTp", sig(p2_dTp))
val.add("s23-p2-TfV", f"{p2_T + p2_dTV:.0f}")
val.add("s23-p2-Tfp", f"{p2_T + p2_dTp:.0f}")
val.add("s23-p2-w", sig(p2_n * R * p2_dTp))                 # J given up as work at constant p
val.add("s23-p2-dU", sig(p2_n * cv_n2 * p2_dTp))

# ---------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

# Figure 1: C_p,m against T for argon, nitrogen and carbon dioxide, with 5/2 R and 7/2 R
CP_YLIM = (15, 60)          # axis range, used by the plot and its long description
T = np.linspace(FT0, FT1, 141)
curves = [("CO2", "carbon dioxide", GARNET, "-"), ("N2", "nitrogen", BLUE, (0, (5, 2))),
          ("Ar", "argon", DGOLD, (0, (6, 2, 1.5, 2)))]
fig, ax = plt.subplots(figsize=(3.25, 2.45))
for level, name in ((2.5 * R, "$\\frac{5}{2}R$"), (3.5 * R, "$\\frac{7}{2}R$")):
    ax.axhline(level, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
    # 5/2 R label above its line, 7/2 R label below its line (nitrogen runs above it there)
    above = level < 25
    ax.text(FT0 + 8 if above else FT1 - 8, level + (0.5 if above else -0.6), name,
            ha="left" if above else "right", va="bottom" if above else "top", fontsize=8,
            color=SLATEB)
for gas, name, color, ls in curves:
    y = [cp(gas, x) for x in T]
    ax.plot(T, y, color=color, lw=1.5, ls=ls)
lab = {"CO2": (640, cp("CO2", 640) - 1.2, "left", "top"),
       "N2": (480, cp("N2", 480) + 1.0, "left", "bottom"),
       "Ar": (560, 2.5 * R - 1.3, "left", "top")}
for gas, name, color, ls in curves:
    x, y, ha, va = lab[gas]
    ax.text(x, y, name, color=color, ha=ha, va=va, fontsize=8)
ax.set_xlim(FT0, FT1)
ax.set_ylim(*CP_YLIM)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Molar heat capacity,\n$C_{p,\\mathrm{m}}$/(J K$^{-1}$ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch02_03_cp_gases." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch02_03_cp_gases.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Argon, Cp,m/(J K-1 mol-1)", "Nitrogen, Cp,m/(J K-1 mol-1)",
                "Carbon dioxide, Cp,m/(J K-1 mol-1)"])
    for x in np.arange(FT0, FT1 + 1, 100.0):
        w.writerow([f"{x:.0f}", f"{cp('Ar', x):.2f}", f"{cp('N2', x):.2f}", f"{cp('CO2', x):.2f}"])

val.add("s23-fig-cp-alt", (
    "Graph of molar heat capacity against temperature: argon stays flat, nitrogen rises "
    f"slightly, and carbon dioxide rises by {100 * (cp('CO2', FT1) / cp('CO2', FT0) - 1):.0f} percent."))
val.add("s23-fig-cp-long", (
    f"The horizontal axis shows temperature from {FT0:.0f} to {FT1:.0f} K, the vertical axis the "
    f"molar heat capacity at constant pressure from {CP_YLIM[0]} to {CP_YLIM[1]} J per kelvin "
    "per mole. Two dotted "
    f"horizontal lines mark five halves of R, {sig(2.5 * R, 4)}, and seven halves of R, "
    f"{sig(3.5 * R, 4)}. The dash-dot curve for argon lies on the lower line at every "
    f"temperature. The dashed curve for nitrogen starts on the upper line, at "
    f"{sig(cp('N2', FT0), 4)}, and rises slowly to {sig(cp('N2', FT1), 4)} at {FT1:.0f} K. The "
    f"solid curve for carbon dioxide starts higher, at {sig(cp('CO2', FT0), 4)}, and rises "
    f"steeply, then more gently, to {sig(cp('CO2', FT1), 4)} at {FT1:.0f} K."))

# Figure 2: U_m and H_m of a monatomic ideal gas against T (both measured from U_m at T = 0)
UH_XLIM, UH_YLIM = (0, 1000), (0, 22)   # axis ranges, used by the plot and its long description
T2 = np.linspace(UH_XLIM[0], UH_XLIM[1], 11)
Um, Hm = 1.5 * R * T2 / 1e3, 2.5 * R * T2 / 1e3
sT0, sT1 = 500.0, 700.0      # slope triangles drawn between these temperatures (labels inside axes)
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.plot(T2, Hm, color=GARNET, lw=1.5)
ax.plot(T2, Um, color=BLUE, lw=1.5, ls=(0, (5, 2)))
for f, color, name in ((2.5 * R, GARNET, "H"), (1.5 * R, BLUE, "U")):
    y0, y1 = f * sT0 / 1e3, f * sT1 / 1e3
    ax.plot([sT0, sT1, sT1], [y0, y0, y1], color=SLATEB, lw=0.7)
    ax.text(0.5 * (sT0 + sT1), y0 - 0.25, f"{sT1 - sT0:.0f} K", ha="center", va="top", fontsize=7.5)
    ax.text(sT1 + 15, 0.5 * (y0 + y1), f"{sig((y1 - y0), 3)} kJ mol$^{{-1}}$", ha="left",
            va="center", fontsize=7.5)
ax.text(330, 2.5 * R * 330 / 1e3 + 0.9, "$H_\\mathrm{m}$, slope $\\frac{5}{2}R$", color=GARNET,
        ha="right", va="bottom", fontsize=8)
ax.text(330, 1.5 * R * 330 / 1e3 - 0.7, "$U_\\mathrm{m}$, slope $\\frac{3}{2}R$", color=BLUE,
        ha="left", va="top", fontsize=8)
ax.set_xlim(*UH_XLIM)
ax.set_ylim(*UH_YLIM)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Molar energy/(kJ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch02_03_u_h." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch02_03_u_h.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Internal energy above T = 0/(kJ mol-1)",
                "Enthalpy above T = 0/(kJ mol-1)"])
    for x, u, h in zip(T2, Um, Hm):
        w.writerow([f"{x:.0f}", f"{u:.3f}", f"{h:.3f}"])
dU_tri, dH_tri = 1.5 * R * (sT1 - sT0) / 1e3, 2.5 * R * (sT1 - sT0) / 1e3
val.add("s23-tri-dT", f"{sT1 - sT0:.0f}")
val.add("s23-tri-dU", sig(dU_tri))
val.add("s23-tri-dH", sig(dH_tri))
val.add("s23-tri-cv", sig(dU_tri * 1e3 / (sT1 - sT0), 4))
val.add("s23-fig-uh-alt", (
    "Graph of molar internal energy and enthalpy of a monatomic ideal gas against temperature: "
    "two straight lines, the enthalpy line steeper."))
val.add("s23-fig-uh-long", (
    f"The horizontal axis shows temperature from {UH_XLIM[0]} to {UH_XLIM[1]} K, the vertical "
    f"axis molar energy from {UH_YLIM[0]} to {UH_YLIM[1]} kJ per mole, measured from the "
    "internal energy at zero temperature. Both "
    "lines start at the origin. The dashed line for the internal energy rises with slope three "
    f"halves of R and reaches {sig(1.5 * R * UH_XLIM[1] / 1e3, 4)} kJ per mole at "
    f"{UH_XLIM[1]} K. The solid line for the "
    f"enthalpy rises with slope five halves of R and reaches {sig(2.5 * R * UH_XLIM[1] / 1e3, 4)} "
    "kJ per mole. Slope "
    f"triangles between {sT0:.0f} and {sT1:.0f} K show rises of {sig(dU_tri)} and "
    f"{sig(dH_tri)} kJ per mole over the same {sT1 - sT0:.0f} K."))

# values are pasted into TeX: no comment or special characters 
for key, text in val.items:
    t = text
    assert not any(c in t for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("Cp N2 298.15 %.3f, CO2 %.3f, Ar %.4f; 5/2R %.4f" % (cp_n2, cp("CO2", 298.15),
                                                          cp("Ar", 298.15), 2.5 * R))
print("example: dHm %.2f kJ/mol, q %.2f kJ, const %.2f kJ, w %.2f, dU %.2f" % (
    ex_dHm / 1e3, ex_q / 1e3, ex_qconst / 1e3, ex_w / 1e3, (ex_q + ex_w) / 1e3))
print("terms", [round(t / 1e3, 3) for t in terms])
print("your turn %.3f kJ; small-step error %.3f %%" % (yt_q / 1e3, 100 * c_err))
print("P1 dHm %.3f q %.3f w %.3f qmid %.3f" % (p1_dHm / 1e3, p1_q / 1e3, p1_w / 1e3, p1_qmid / 1e3))
