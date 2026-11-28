"""Section 2.4 Adiabatic changes: every number, the figure and its data.

Writes compute/out/ch02_04.tex (values for the text, table, boxes, exercises, solutions, alt text
and long description) and figures/ch02_04_adiabat.{pdf,svg,csv}.

Registry values used: the gas constant (k_B N_A); the adopted heat-capacity ratio of air and the
composition of dry air (U.S. Standard Atmosphere 1976); real-gas C_p,m and C_V,m at 298.15 K and
1 bar of He, Ar, N2 and CO2 (NIST WebBook fluid pages); Shomate fits of N2, O2, Ar and CO2 (only
for the check of a temperature-dependent heat capacity); the diesel compression-ratio range, the
air temperature in a diesel cylinder and the autoignition range of diesel fuel; the lowest layer
of the U.S. Standard Atmosphere 1976 (for the pressure at an altitude of 1 km). Input conditions
(amounts, temperatures, pressures, volumes) are chosen here, once, and reach the text through \\val
like every computed result. Gases are treated as ideal with constant heat capacities unless a
comment says otherwise.
"""
import csv
import math
from decimal import Decimal, ROUND_HALF_UP
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, species  # noqa: E402

R = gas_constant()          # J K-1 mol-1 (exact: k_B N_A)
BAR = 1e5                   # Pa per bar (definition)
LITRE = 1e-3                # m3 per L (definition)
ZERO_C = DATA["standards"]["T_celsius_zero"]["value"]   # 273.15 K
MAT = DATA["materials"]

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, SLATE, SLATEB = "#782F40", "#2E6DA4", "#2C2A29", "#565554"


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    d = max(d, 0)
    return f"{round(x, d):.{d}f}"


def V_ideal(n, T, p_bar):
    """Volume (L) of an ideal gas."""
    return n * R * T / (p_bar * BAR) / LITRE


def T_rev_V(Ti, ratio_Vi_Vf, cvm):
    """Reversible adiabatic change of an ideal gas: T_f = T_i (V_i/V_f)^(R/C_V,m)."""
    return Ti * ratio_Vi_Vf ** (R / cvm)


def T_rev_p(Ti, ratio_pf_pi, cpm):
    """Reversible adiabatic change of an ideal gas: T_f = T_i (p_f/p_i)^(R/C_p,m)."""
    return Ti * ratio_pf_pi ** (R / cpm)


def T_irr(Ti, pf_over_pi, cvm):
    """Adiabatic expansion of an ideal gas against a constant p_ex equal to the final pressure:
    n C_V,m (T_f - T_i) = -p_f (n R T_f/p_f - n R T_i/p_i)  ->  T_f = T_i (C_V,m + R p_f/p_i)/C_p,m."""
    return Ti * (cvm + R * pf_over_pi) / (cvm + R)


val = Values("ch02_04")

# Ideal-gas heat capacities of the simple models of Section 2.3
CV_MONO, CV_LIN = 1.5 * R, 2.5 * R
G_MONO, G_LIN = (CV_MONO + R) / CV_MONO, (CV_LIN + R) / CV_LIN     # 5/3, 7/5
val.add("s24-g-mono", f"{G_MONO:.3f}")
val.add("s24-g-lin", f"{G_LIN:.3f}")
val.add("s24-cvm-mono", sig(CV_MONO, 4))
val.add("s24-cvm-lin", sig(CV_LIN, 4))
val.add("s24-cpm-lin", sig(CV_LIN + R, 4))
val.add("s24-gm1-lin", f"{G_LIN - 1:.3f}")           # model exponent R/C_V,m = 2/5
val.add("s24-rcp-lin", sig(R / (CV_LIN + R), 4))      # model exponent R/C_p,m = 2/7

# Air: adopted gamma of the U.S. Standard Atmosphere, 1.400 (four significant figures; JSON
# stores it as 1.4). Molar mass of air: only the stored M0 = 28.9644 g/mol is used (pressure at
# 1 km); the normalized Shomate C_p,m of air (temperature check) is never combined with M.
G_AIR = MAT["dry_air"]["gamma"]["value"]
CV_AIR = R / (G_AIR - 1)
CP_AIR = G_AIR * CV_AIR
assert abs(G_AIR - G_LIN) < 1e-12
val.add("s24-g-air", f"{G_AIR:.3f}")
val.add("s24-gm1-air", f"{G_AIR - 1:.3f}")
val.add("s24-cvm-air", sig(CV_AIR, 4))
val.add("s24-cpm-air", sig(CP_AIR, 4))
val.add("s24-rcp-air", sig(R / CP_AIR, 4))           # (gamma - 1)/gamma = 2/7

# ---------------------------------------------------------------------------------------
# Common misconception: 1.00 mol of argon does 500 J of work inside adiabatic walls
# ---------------------------------------------------------------------------------------
mc_n, mc_w = 1.00, -500.0
mc_dT = mc_w / (mc_n * CV_MONO)
val.add("s24-mc-n", "1.00")
val.add("s24-mc-wmag", f"{-mc_w:.0f}")
val.add("s24-mc-dT", sig(mc_dT))                      # K, signed (negative)
val.add("s24-mc-dTmag", sig(-mc_dT))

# ---------------------------------------------------------------------------------------
# Table: measured C_p,m, C_V,m and gamma at 298.15 K and 1 bar against the simple models
# ---------------------------------------------------------------------------------------
TAB = [("he", "He", G_MONO), ("ar", "Ar", G_MONO), ("n2", "N2", G_LIN), ("co2", "CO2", G_LIN)]
gam = {}
for tag, gas, gmod in TAB:
    cp_, cv_ = species(gas, "cp_298K_1bar"), species(gas, "cv_298K_1bar")
    gam[tag] = cp_ / cv_
    val.add(f"s24-tab-{tag}-cp", f"{cp_:.2f}")
    val.add(f"s24-tab-{tag}-cv", f"{cv_:.2f}")
    val.add(f"s24-tab-{tag}-cpR", f"{cp_ / R:.3f}")
    val.add(f"s24-tab-{tag}-cvR", f"{cv_ / R:.3f}")
    val.add(f"s24-tab-{tag}-g", f"{cp_ / cv_:.3f}")
    val.add(f"s24-tab-{tag}-gmod", f"{gmod:.3f}")
assert abs(gam["n2"] - G_LIN) < 0.002 and abs(gam["ar"] - G_MONO) < 0.004
val.add("s24-tab-T", "298.15")                       # conditions of the registry entries
val.add("s24-tab-p", "1")
maxdev = max(abs(gam[t] / g - 1) for t, _, g in TAB[:3])     # He, Ar, N2 against the models
val.add("s24-tab-maxdev", sig(100 * maxdev, 1))
# real-gas C_p,m - C_V,m of CO2 at 1 bar exceeds R (attractions); quoted in the writer note only
co2_diff = species("CO2", "cp_298K_1bar") - species("CO2", "cv_298K_1bar")
val.add("s24-tab-co2-dpct", sig(100 * (co2_diff / R - 1), 1))   # percent above R (table note)

# ---------------------------------------------------------------------------------------
# Figure: isotherm and adiabat of 1.00 mol of air through 5.00 bar, 300 K
# ---------------------------------------------------------------------------------------
fg_n, fg_T, fg_p = 1.00, 300.0, 5.00
fg_Vi = V_ideal(fg_n, fg_T, fg_p)
fg_k = 4.0                                            # expansion to four times the volume
fg_Vf = fg_k * fg_Vi
fg_p_iso = fg_p / fg_k
fg_p_ad = fg_p * fg_k ** (-G_AIR)
fg_Tf = T_rev_V(fg_T, 1 / fg_k, CV_AIR)
fg_w_iso = -fg_n * R * fg_T * math.log(fg_k)
fg_w_ad = fg_n * CV_AIR * (fg_Tf - fg_T)
assert abs(fg_p_ad * (fg_Vf * LITRE) - fg_n * R * fg_Tf / BAR) < 1e-9   # p V = n R T at the end
val.add("s24-fg-n", "1.00")
val.add("s24-fg-T", "300")
val.add("s24-fg-p", "5.00")
val.add("s24-fg-Vi", sig(fg_Vi))
val.add("s24-fg-k", f"{fg_k:.0f}")
val.add("s24-fg-kword", {2: "two", 3: "three", 4: "four", 5: "five"}[int(fg_k)])
val.add("s24-fg-Vf", sig(fg_Vf))
val.add("s24-fg-piso", sig(fg_p_iso))
val.add("s24-fg-pad", sig(fg_p_ad))
val.add("s24-fg-Tf", sig(fg_Tf))
val.add("s24-fg-wiso", sig(fg_w_iso / 1e3))           # kJ, signed
val.add("s24-fg-wad", sig(fg_w_ad / 1e3))
val.add("s24-fg-wiso-mag", sig(-fg_w_iso / 1e3))
val.add("s24-fg-wad-mag", sig(-fg_w_ad / 1e3))
val.add("s24-fg-wad-pct", f"{100 * fg_w_ad / fg_w_iso:.0f}")

# ---------------------------------------------------------------------------------------
# Lead and worked example: air at the end of the compression stroke of a diesel engine
# ---------------------------------------------------------------------------------------
cr_lo, cr_hi = MAT["diesel_engine"]["compression_ratio_range"]["value"]
ai_lo, ai_hi = (x + ZERO_C for x in MAT["diesel_fuel_no2"]["autoignition_temperature"]["value"])
T_lit = MAT["diesel_engine"]["compressed_air_temperature_min"]["value"] + ZERO_C
ds_Ti, ds_pi, ds_r = 300.0, 1.00, 18.0                # chosen; 18 lies inside the range 14-22
assert cr_lo <= ds_r <= cr_hi
ds_fac = ds_r ** (G_AIR - 1)
ds_Tf = ds_Ti * ds_fac
ds_pfac = ds_r ** G_AIR
ds_pf = ds_pi * ds_pfac
ds_w = CV_AIR * (ds_Tf - ds_Ti)                       # J mol-1, work done on the air
assert abs(ds_pf - ds_pi * ds_r * ds_Tf / ds_Ti) < 1e-9
val.add("s24-cr-lo", f"{cr_lo:.0f}")
val.add("s24-cr-hi", f"{cr_hi:.0f}")
val.add("s24-ai-lo", f"{ai_lo:.0f}")
val.add("s24-ai-hi", f"{ai_hi:.0f}")
val.add("s24-ds-Tlit", f"{T_lit:.0f}")
val.add("s24-ds-Ti", f"{ds_Ti:.0f}")
val.add("s24-ds-pi", "1.00")
val.add("s24-ds-r", f"{ds_r:.0f}")
val.add("s24-ds-fac", sig(ds_fac, 4))
val.add("s24-ds-Tf", f"{ds_Tf:.0f}")
val.add("s24-ds-dT", f"{ds_Tf - ds_Ti:.0f}")
val.add("s24-ds-pfac", sig(ds_pfac))
val.add("s24-ds-pf", sig(ds_pf))
val.add("s24-ds-w", sig(ds_w / 1e3))
val.add("s24-ds-margin", f"{ds_Tf - ai_hi:.0f}")      # how far above the top of the range
# speed of sound in air at the intake temperature, sqrt(gamma R T / M), ideal gas; quoted only to
# show that pressure evens out in the gas much faster than a piston moves
M_AIR = MAT["dry_air"]["molar_mass"]["value"] / 1000.0     # kg mol-1, the stored M0
val.add("s24-sound", sig(math.sqrt(G_AIR * R * ds_Ti / M_AIR)))


# Check: the same compression with the heat capacity of air rising with temperature
# (Shomate fits of N2, O2, Ar and CO2, weighted by the mole fractions of dry air).
# Reversible adiabatic: C_V,m(T) dT/T = -R dV/V, so int_Ti^Tf C_V,m(T)/T dT = R ln(V_i/V_f).
def cp_shomate(gas, T):
    for s in species(gas, "cp_shomate"):
        if s["T_min"] - 1e-9 <= T <= s["T_max"] + 1e-9:
            t = T / 1000.0
            return s["A"] + s["B"] * t + s["C"] * t**2 + s["D"] * t**3 + s["E"] / t**2
    raise ValueError((gas, T))


COMP = {c["species"]: c["x"] for c in MAT["dry_air"]["composition"]["value"]
        if c["species"] in ("N2", "O2", "Ar", "CO2")}
XSUM = sum(COMP.values())


def cv_air_T(T):
    return sum(x * cp_shomate(g, T) for g, x in COMP.items()) / XSUM - R


def int_cv_over_T(Ti, Tf, steps=4000):
    T = np.linspace(Ti, Tf, steps + 1)
    f = np.array([cv_air_T(x) / x for x in T])
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(T)))


lo, hi = ds_Ti, 2000.0
target = R * math.log(ds_r)
for _ in range(60):
    mid = 0.5 * (lo + hi)
    lo, hi = (mid, hi) if int_cv_over_T(ds_Ti, mid) < target else (lo, mid)
ds_Tf_var = 0.5 * (lo + hi)
val.add("s24-ds-Tf-var", f"{ds_Tf_var:.0f}")
val.add("s24-ds-var-diff", f"{ds_Tf - ds_Tf_var:.0f}")
assert ds_Tf_var < ds_Tf and ds_Tf_var > ai_hi
val.add("s24-cv-air-300", sig(cv_air_T(300.0), 4))
val.add("s24-cv-air-950", sig(cv_air_T(950.0), 4))

# Your turn: the low end of the range of compression ratios
yt_r = float(cr_lo)
yt_Tf = ds_Ti * yt_r ** (G_AIR - 1)
val.add("s24-yt-Tf", f"{yt_Tf:.0f}")

# ---------------------------------------------------------------------------------------
# Quick example: a parcel of dry air rising from sea level to 1 km (U.S. Standard Atmosphere)
# ---------------------------------------------------------------------------------------
SA = MAT["us_standard_atmosphere"]
T0, P0, L = SA["T0"]["value"], SA["p0"]["value"], SA["lapse_rate_0_11km"]["value"] / 1000.0
RSTAR, G0 = SA["R_star"]["value"], SA["g0_prime"]["value"]
M0 = MAT["dry_air"]["molar_mass"]["value"] / 1000.0    # kg mol-1
qe_H = 1000.0                                          # m, geopotential altitude
qe_pf = P0 * (T0 / (T0 + L * qe_H)) ** (G0 * M0 / (RSTAR * L))
assert abs(qe_pf - 89874.6) < 1.0                      # USSA 1976 value at 1 km geopotential
qe_ratio = qe_pf / P0
qe_Tf = T_rev_p(T0, qe_ratio, CP_AIR)
val.add("s24-qe-alt", "1")
val.add("s24-qe-pi", sig(P0 / BAR, 4))
val.add("s24-qe-pf", sig(qe_pf / BAR, 3))
val.add("s24-qe-ratio", sig(qe_ratio, 3))
val.add("s24-qe-Ti", f"{T0:.2f}")
qe_Tf_s = f"{qe_Tf:.1f}"
val.add("s24-qe-Tf", qe_Tf_s)
# the drop is the difference of the printed temperatures, so the reader can reproduce it
qe_dT = (Decimal(f"{T0:.2f}") - Decimal(qe_Tf_s)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
val.add("s24-qe-dT", str(qe_dT))
val.add("s24-qe-fac", sig(qe_ratio ** (R / CP_AIR), 4))

# ---------------------------------------------------------------------------------------
# Irreversible adiabatic expansion in the text: argon, 300 K, 5.00 bar -> 1.00 bar
# ---------------------------------------------------------------------------------------
ir_T, ir_pi, ir_pf = 300.0, 5.00, 1.00
ir_Trev = T_rev_p(ir_T, ir_pf / ir_pi, CV_MONO + R)
ir_Tirr = T_irr(ir_T, ir_pf / ir_pi, CV_MONO)
val.add("s24-ir-T", "300")
val.add("s24-ir-pi", "5.00")
val.add("s24-ir-pf", "1.00")
val.add("s24-ir-Trev", f"{ir_Trev:.0f}")
val.add("s24-ir-Tirr", f"{ir_Tirr:.0f}")

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 gamma of an ideal gas with C_V,m = 5/2 R; temperature factor on doubling the volume
e1_fac_lin = 2.0 ** (-(G_LIN - 1))
e1_fac_mono = 2.0 ** (-(G_MONO - 1))
val.add("s24-e1-fac-lin", sig(e1_fac_lin))
val.add("s24-e1-fac-mono", sig(e1_fac_mono))

# E3 argon, 2.00 mol, 400 K, reversible adiabatic expansion 5.00 L -> 15.0 L
e3_n, e3_T, e3_Vi, e3_Vf = 2.00, 400.0, 5.00, 15.0
e3_Tf = T_rev_V(e3_T, e3_Vi / e3_Vf, CV_MONO)
e3_w = e3_n * CV_MONO * (e3_Tf - e3_T)
val.add("s24-e3-n", "2.00")
val.add("s24-e3-T", "400")
val.add("s24-e3-Vi", "5.00")
val.add("s24-e3-Vf", "15.0")
val.add("s24-e3-ratio", sig(e3_Vi / e3_Vf))
val.add("s24-e3-fac", sig((e3_Vi / e3_Vf) ** (2.0 / 3.0)))
val.add("s24-e3-Tf", f"{e3_Tf:.0f}")
val.add("s24-e3-dT", f"{e3_Tf - e3_T:.1f}")           # one guard digit: the printed product reproduces w
val.add("s24-e3-w", sig(e3_w / 1e3))

# E4 math skill: 3 x dy = -2 y dx, so (3/2) dy/y = -dx/x and y_f/y_i = (x_i/x_f)^(2/3)
e4_a, e4_b, e4_r = 3, 2, 8
e4_res = e4_r ** (-e4_b / e4_a)
val.add("s24-e4-a", str(e4_a))
val.add("s24-e4-b", str(e4_b))
val.add("s24-e4-r", str(e4_r))
val.add("s24-e4-cube", str(round(e4_r ** (1 / 3))))
val.add("s24-e4-res", sig(e4_res))
assert abs(e4_res - 0.25) < 1e-12

# E5 nitrogen compressed reversibly and adiabatically, 1.00 bar, 300 K -> 5.00 bar
e5_T, e5_pi, e5_pf = 300.0, 1.00, 5.00
e5_fac = (e5_pf / e5_pi) ** (R / (CV_LIN + R))
e5_Tf = e5_T * e5_fac
e5_vr = (e5_pi / e5_pf) ** (1 / G_LIN)
assert abs(e5_vr - (e5_pi / e5_pf) * (e5_Tf / e5_T)) < 1e-12
val.add("s24-e5-T", "300")
val.add("s24-e5-pi", "1.00")
val.add("s24-e5-pf", "5.00")
val.add("s24-e5-fac", sig(e5_fac, 4))
val.add("s24-e5-Tf", f"{e5_Tf:.0f}")
val.add("s24-e5-vr", sig(e5_vr))
val.add("s24-e5-inv-g", sig(1 / G_LIN, 4))
val.add("s24-e5-pr", sig(e5_pi / e5_pf))

# E6 slopes of the isotherm and the adiabat of helium at 2.00 bar and 10.0 L
e6_p, e6_V = 2.00, 10.0
val.add("s24-e6-p", "2.00")
val.add("s24-e6-V", "10.0")
val.add("s24-e6-siso", sig(e6_p / e6_V))             # magnitude, bar L-1
val.add("s24-e6-sad", sig(G_MONO * e6_p / e6_V))

# P1 nitrogen, 1.00 mol, 300 K, 4.00 bar: one step against 1.00 bar, and reversibly to 1.00 bar
p1_n, p1_T, p1_pi, p1_pf = 1.00, 300.0, 4.00, 1.00
p1_Tirr = T_irr(p1_T, p1_pf / p1_pi, CV_LIN)
p1_Trev = T_rev_p(p1_T, p1_pf / p1_pi, CV_LIN + R)
p1_wirr = p1_n * CV_LIN * (p1_Tirr - p1_T)
p1_wrev = p1_n * CV_LIN * (p1_Trev - p1_T)
p1_Vi, p1_Vf = V_ideal(p1_n, p1_T, p1_pi), V_ideal(p1_n, p1_Tirr, p1_pf)
assert abs(p1_wirr - (-p1_pf * BAR * (p1_Vf - p1_Vi) * LITRE)) < 1e-6
val.add("s24-p1-n", "1.00")
val.add("s24-p1-T", "300")
val.add("s24-p1-pi", "4.00")
val.add("s24-p1-pf", "1.00")
val.add("s24-p1-pr", sig(p1_pf / p1_pi))
val.add("s24-p1-Tirr", f"{p1_Tirr:.0f}")
val.add("s24-p1-Trev", f"{p1_Trev:.0f}")
val.add("s24-p1-revfac", sig((p1_pf / p1_pi) ** (R / (CV_LIN + R)), 4))
val.add("s24-p1-wirr", sig(p1_wirr / 1e3))
val.add("s24-p1-wrev", sig(p1_wrev / 1e3))
val.add("s24-p1-Vi", sig(p1_Vi))
val.add("s24-p1-Vf", sig(p1_Vf))
val.add("s24-p1-pct", f"{100 * p1_wirr / p1_wrev:.0f}")
val.add("s24-p1-irrfac", sig((CV_LIN + R * p1_pf / p1_pi) / (CV_LIN + R), 4))
val.add("s24-p1-dV", sig(p1_Vf - p1_Vi))
val.add("s24-p1-pdV", sig(-p1_pf * (p1_Vf - p1_Vi)))   # bar L, signed
val.add("s24-barL-J", f"{BAR * LITRE:.0f}")            # 1 bar L = 100 J

# P2 bicycle pump: air at 295 K, 1.00 bar compressed reversibly and adiabatically to 4.00 bar,
# then cooled at constant volume back to 295 K
p2_T, p2_pi, p2_pf = 295.0, 1.00, 4.00
p2_fac = (p2_pf / p2_pi) ** (R / CP_AIR)
p2_Tf = p2_T * p2_fac
p2_w = CV_AIR * (p2_Tf - p2_T)                         # J mol-1
p2_pcool = p2_pf * p2_T / p2_Tf
val.add("s24-p2-T", "295")
val.add("s24-p2-pi", "1.00")
val.add("s24-p2-pf", "4.00")
val.add("s24-p2-fac", sig(p2_fac, 4))
val.add("s24-p2-Tf", f"{p2_Tf:.0f}")
val.add("s24-p2-dT", f"{p2_Tf - p2_T:.1f}")           # one guard digit: the printed product reproduces w
val.add("s24-p2-w", sig(p2_w / 1e3))
val.add("s24-p2-pcool", sig(p2_pcool))

# ---------------------------------------------------------------------------------------
# Figure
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
XLIM, YLIM = (0, 22), (0, 14)
Vmin = 0.5 * fg_Vi
V = np.linspace(Vmin, fg_Vf, 300)
p_iso = fg_p * fg_Vi / V
p_ad = fg_p * (fg_Vi / V) ** G_AIR
fig, ax = plt.subplots(figsize=(3.25, 2.45))
ax.plot(V, p_ad, color=GARNET, lw=1.5)
ax.plot(V, p_iso, color=BLUE, lw=1.5, ls=(0, (5, 2)))
for x, y in ((fg_Vi, fg_p), (fg_Vf, fg_p_iso), (fg_Vf, fg_p_ad)):
    ax.plot([x], [y], "o", ms=3.5, color=SLATE, zorder=5)
ax.text(fg_Vi + 0.5, fg_p + 0.35, "i", ha="left", va="bottom", fontsize=8)
ax.text(3.35, 12.4, "adiabat", color=GARNET, ha="left", va="center", fontsize=8)
ax.text(9.5, 3.4, f"isotherm, {fg_T:.0f} K", color=BLUE, ha="left", va="bottom", fontsize=8)
ax.set_xlim(*XLIM)
ax.set_ylim(*YLIM)
ax.set_xlabel("Volume, $V$/L")
ax.set_ylabel("Pressure, $p$/bar")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch02_04_adiabat." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch02_04_adiabat.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Volume/L", f"Isotherm ({fg_T:.0f} K), pressure/bar", "Adiabat, pressure/bar",
                "Adiabat, temperature/K"])
    for x in np.linspace(Vmin, fg_Vf, 16):
        w.writerow([f"{x:.2f}", f"{fg_p * fg_Vi / x:.3f}", f"{fg_p * (fg_Vi / x) ** G_AIR:.3f}",
                    f"{T_rev_V(fg_T, fg_Vi / x, CV_AIR):.1f}"])
p_ad_min = fg_p * 2 ** G_AIR                           # adiabat at half the initial volume
val.add("s24-fg-Vmin", sig(Vmin))
val.add("s24-fg-pmax-iso", sig(2 * fg_p))
val.add("s24-fg-pmax-ad", sig(p_ad_min))
val.add("s24-fig-alt", (
    "Graph of pressure against volume: the adiabat through a common starting point is steeper "
    "than the isotherm and ends lower on expansion."))
val.add("s24-fig-long", (
    f"The horizontal axis shows volume from {XLIM[0]} to {XLIM[1]} L, the vertical axis pressure "
    f"from {YLIM[0]} to {YLIM[1]} bar. Both curves are for {fg_n:.2f} mol of air and pass through "
    f"the marked state i at {sig(fg_Vi)} L and {fg_p:.2f} bar. The dashed isotherm at "
    f"{fg_T:.0f} K runs from {sig(2 * fg_p)} bar at {sig(Vmin)} L down to {sig(fg_p_iso)} bar at "
    f"{sig(fg_Vf)} L. The solid adiabat is steeper than the isotherm where the two cross at "
    f"state i. It starts higher, at "
    f"{sig(p_ad_min)} bar at {sig(Vmin)} L, crosses the isotherm at state i, and falls to "
    f"{sig(fg_p_ad)} bar at {sig(fg_Vf)} L, where the gas has cooled to {fg_Tf:.0f} K. Dots mark "
    "state i and the two end states at the largest volume."))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("gamma table", {k: round(v, 4) for k, v in gam.items()}, "CO2 Cp-Cv %.3f" % co2_diff)
print("figure: Vi %.3f L, p_iso %.3f, p_ad %.4f bar, Tf %.2f K, w_iso %.4f, w_ad %.4f kJ" % (
    fg_Vi, fg_p_iso, fg_p_ad, fg_Tf, fg_w_iso / 1e3, fg_w_ad / 1e3))
print("diesel: fac %.4f Tf %.1f K, pf %.2f bar, w %.3f kJ/mol; variable Cv: Tf %.1f K; "
      "autoignition %.1f-%.1f K; lit %.1f K; your turn %.1f K" % (
          ds_fac, ds_Tf, ds_pf, ds_w / 1e3, ds_Tf_var, ai_lo, ai_hi, T_lit, yt_Tf))
print("cloud: pf %.1f Pa ratio %.4f Tf %.2f K dT %.2f K" % (qe_pf, qe_ratio, qe_Tf, T0 - qe_Tf))
print("irr argon: rev %.1f irr %.1f; P1 rev %.2f irr %.2f w %.4f %.4f; P2 Tf %.2f p %.4f w %.4f" % (
    ir_Trev, ir_Tirr, p1_Trev, p1_Tirr, p1_wirr / 1e3, p1_wrev / 1e3, p2_Tf, p2_pcool, p2_w / 1e3))
print("E3 Tf %.2f w %.4f; E5 Tf %.2f vr %.4f" % (e3_Tf, e3_w / 1e3, e5_Tf, e5_vr))
