"""Section 6.3 Phase boundaries: every number, the figure and its data.

Writes compute/out/ch06_03.tex (values for the text, table, boxes, exercises, solutions, alt text
and long description) and figures/ch06_03_vapor.{pdf,svg,csv}.

Registry values used (registry/data.json): the gas constant (k_B N_A); the atmosphere, the
standard pressure, 0 degC, the triple point of water, standard gravity, the psi and the Fahrenheit
conversion (standards); water: molar mass, saturation enthalpies (triple point, 298.15 K, normal
boiling point), the enthalpy of ice at the triple point, the coexisting densities at the triple
point and the normal boiling point (saturation_states_vs), the density of ice Ih (IAPWS R10),
the vapor-pressure curve 275-645 K (WebBook, IAPWS-95), the IAPWS melting (Eq. 1) and
sublimation (Eq. 6) equations; carbon dioxide: triple point and the Span-Wagner melting and
sublimation equations; ethanol and benzene: WebBook Antoine fits (used only inside their stated
ranges, registry flag N5) and enthalpies of vaporization; the six liquids of Section 4.2's
Trouton mean; the US Standard Atmosphere 1976 rows at 1600 m and 3650 m (registry flag N3 concerns
only a page offset); the USDA pressure-canner statements; the Bedmap3 thickness of the Antarctic
ice sheet (version 2, PC-869; Bedmap2 in version 1); the lambda point of helium-4 (ITS-90, OS [041]).

Chosen conditions (not registry data, stated as such in the text): the skater's mass and the blade's
contact area (round example values), the freeze-dryer temperatures, and the temperatures and
pressures at which exercises are posed.

Every worked step that prints its inputs computes its result from the printed (rounded) inputs.
Version 2 (D24, PC-031): the intermediates of Challenge 6.7, Challenge 6.8, the skater and the ice
sheet are carried unrounded from the printed inputs and rounded once, for printing.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                                     # J K-1 mol-1
STD = DATA["standards"]
ATM = STD["atm"]["value"]                              # Pa
PSTD = STD["p_standard"]["value"]                      # Pa
ZERO_C = STD["T_celsius_zero"]["value"]                # K
T_TP = STD["T_triple_water"]["value"]                  # K
G_N = STD["g_n"]["value"]                              # m s-2
PSI = STD["psi"]["value"]                              # Pa
F_OFF, F_DIV = STD["fahrenheit"]["value"], STD["fahrenheit"]["divisor"]
MAT = DATA["materials"]

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def fx(x, d):
    """x with d decimal places, rounded half up."""
    q = Decimal(1).scaleb(-d)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def c2k(theta, d):
    """Celsius to kelvin, keeping the d decimal places of the input (formatting.md section 7)."""
    q = Decimal(1).scaleb(-d)
    return float((Decimal(str(theta)) + Decimal(str(ZERO_C))).quantize(q, rounding=ROUND_HALF_UP))


def k2c(T, d):
    """Kelvin to Celsius with d decimal places (the input's)."""
    return fx(float(Decimal(repr(float(T))) - Decimal(str(ZERO_C))), d)


def mant_exp(x, n):
    """x as (mantissa string with n significant figures, exponent) for a x 10^e."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return sig(m, n), e


def mag(s):
    return s.lstrip("-")


val = Values("ch06_03")
F = float                                              # read back a printed value

# ---------------------------------------------------------------------------------------
# Water: the data used again and again
# ---------------------------------------------------------------------------------------
M_W = species("H2O", "molar_mass") / 1000.0            # kg mol-1
SAT = species("H2O", "saturation_enthalpies")
row_tp = [r for r in SAT if abs(r["T"] - T_TP) < 1e-9][0]
row_298 = [r for r in SAT if abs(r["T"] - 298.15) < 1e-9][0]
row_bp = [r for r in SAT if abs(r["p"] - ATM / 1e5) < 1e-9][0]
VS = species("H2O", "saturation_states_vs")
vs_tp = [r for r in VS if abs(r["T"] - T_TP) < 1e-9][0]
vs_bp = [r for r in VS if abs(r["p"] - ATM / 1e5) < 1e-9][0]
ICE = species("H2O", "ice_R10_density_gibbs")
ice_tp = [r for r in ICE if abs(r["T"] - T_TP) < 1e-9][0]
ice_atm = [r for r in ICE if abs(r["p"] - ATM) < 1e-6][0]
T_MELT_ATM = ice_atm["T"]                              # 273.152519 K, IAPWS normal melting point
VPC = species("H2O", "vapor_pressure_curve")
P_TP = species("H2O", "p_triple")                      # Pa

DVAPH_TP = (row_tp["h_vapor"] - row_tp["h_liquid"]) * 1e3                 # J mol-1
DFUSH_TP = row_tp["h_liquid"] * 1e3 - species("H2O", "ice_enthalpy_triple_point") * M_W
DSUBH_TP = DFUSH_TP + DVAPH_TP
DVAPH_298 = (row_298["h_vapor"] - row_298["h_liquid"]) * 1e3
DVAPH_BP = (row_bp["h_vapor"] - row_bp["h_liquid"]) * 1e3
T_BP = row_bp["T"]
VM_ICE_TP = M_W / ice_tp["rho"]                       # m3 mol-1
VM_LIQ_TP = 1e-3 / vs_tp["rho_liquid"]
VM_VAP_TP = 1e-3 / vs_tp["rho_vapor"]
VM_LIQ_BP = 1e-3 / vs_bp["rho_liquid"]
VM_VAP_BP = 1e-3 / vs_bp["rho_vapor"]


# IAPWS R14-08 Eq. 1 (ice Ih melting) and Eq. 6 (sublimation)
MC = species("H2O", "melting_curve_iapws")[0]
SC = species("H2O", "sublimation_curve_iapws")[0]


def p_melt(T):
    th = T / MC["T_star"]
    pi = 1 + sum(MC[f"a{i}"] * (1 - th ** MC[f"b{i}"]) for i in (1, 2, 3))
    return pi * MC["p_star"]                           # Pa


def T_melt(p):
    lo, hi = MC["T_low"], MC["T_high"]
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if p_melt(mid) > p:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def p_sub(T):
    th = T / SC["T_star"]
    lnpi = (SC["a1"] * th ** SC["b1"] + SC["a2"] * th ** SC["b2"] + SC["a3"] * th ** SC["b3"]) / th
    return SC["p_star"] * math.exp(lnpi)               # Pa


# checks against the release's own numbers
chk = {r["equation"]: r for r in species("H2O", "melting_sublimation_check_values")}
assert abs(p_melt(chk[1]["T"]) / 1e6 - chk[1]["p"]) < 1e-3
assert abs(T_melt(ATM) - T_MELT_ATM) < 1e-5
assert abs(p_sub(T_TP) - P_TP) < 1e-3

# vapor-pressure curve: measured rows (triple point first), ln p linear in 1/T between rows
CURVE = [(T_TP, row_tp["p"])] + [(r["T"], r["p"]) for r in VPC]


def T_at_p(p_bar, rows=CURVE):
    for (T1, p1), (T2, p2) in zip(rows[:-1], rows[1:]):
        if p1 <= p_bar <= p2:
            x = (math.log(p_bar) - math.log(p1)) / (math.log(p2) - math.log(p1))
            return 1 / (1 / T1 + x * (1 / T2 - 1 / T1))
    raise ValueError(p_bar)


def p_at_T(T, rows=CURVE):
    for (T1, p1), (T2, p2) in zip(rows[:-1], rows[1:]):
        if T1 <= T <= T2:
            x = (1 / T - 1 / T1) / (1 / T2 - 1 / T1)
            return math.exp(math.log(p1) + x * (math.log(p2) - math.log(p1)))
    raise ValueError(T)


assert abs(T_at_p(ATM / 1e5) - T_BP) < 0.01

# printed basics
s_R = val.add("s63-R", sig(R, 4))                      # 8.314
s_atm = val.add("s63-atm-bar", "1.01325")              # 1 atm in bar (exact)
assert abs(ATM / 1e5 - 1.01325) < 1e-12
val.add("s63-Tt", fx(T_TP, 2))                         # 273.16
s_Tbp = val.add("s63-bp-T", fx(T_BP, 2))               # 373.12
s_Hbp = val.add("s63-bp-H", sig(DVAPH_BP / 1e3, 4))    # 40.65
val.add("s63-Tmelt-atm", fx(ZERO_C, 2))                # 273.15, normal melting point as Section 4.2 prints it

# ---------------------------------------------------------------------------------------
# Lead: the slopes of the boiling and melting lines in everyday units
# ---------------------------------------------------------------------------------------
slope_bp = DVAPH_BP / (T_BP * (VM_VAP_BP - VM_LIQ_BP))         # Pa K-1
slope_fus_tp = DFUSH_TP / (T_TP * (VM_LIQ_TP - VM_ICE_TP))      # Pa K-1
val.add("s63-ld-bslope", sig(slope_bp / 1e5, 3))               # bar per K, 0.0362
val.add("s63-ld-bpct", sig(100 * slope_bp / ATM, 2))           # percent of 1 atm, 3.6
val.add("s63-ld-mslope", sig(-slope_fus_tp / 1e5, 3))          # bar per K, 135
val.add("s63-ld-ratio", sig(slope_fus_tp / -slope_bp, 2))      # 3700

# ---------------------------------------------------------------------------------------
# Table: the three lines of water at the triple point
# ---------------------------------------------------------------------------------------
s_Hfus = val.add("s63-tab-fus-H", sig(DFUSH_TP / 1e3, 4))       # 6.007
s_Hvap = val.add("s63-tab-vap-H", sig(DVAPH_TP / 1e3, 4))       # 45.05
s_Hsub = val.add("s63-tab-sub-H", sig(F(s_Hfus) + F(s_Hvap), 4))  # 51.06, the printed sum
s_Vfus = val.add("s63-tab-fus-V", sig((VM_LIQ_TP - VM_ICE_TP) * 1e6, 4))   # cm3 mol-1, -1.633
mv, ev = mant_exp((VM_VAP_TP - VM_LIQ_TP) * 1e6, 4)
ms, es = mant_exp((VM_VAP_TP - VM_ICE_TP) * 1e6, 4)
assert ev == es == 6
val.add("s63-tab-vap-V", mv)                                   # x 10^6 cm3 mol-1, 3.711
val.add("s63-tab-sub-V", ms)
val.add("s63-tab-V-exp", str(ev))
s_Ttp = fx(T_TP, 2)
sl_fus = F(s_Hfus) * 1e3 / (F(s_Ttp) * F(s_Vfus) * 1e-6)        # Pa K-1 from printed inputs
sl_vap = F(s_Hvap) * 1e3 / (F(s_Ttp) * F(mv) * 10 ** ev * 1e-6)
sl_sub = F(s_Hsub) * 1e3 / (F(s_Ttp) * F(ms) * 10 ** es * 1e-6)
mf, ef = mant_exp(sl_fus, 4)
val.add("s63-tab-fus-slope", mag(mf))                          # 1.347 (negative, x 10^7)
val.add("s63-tab-fus-exp", str(ef))
s_slv = val.add("s63-tab-vap-slope", sig(sl_vap, 4))           # 44.44
s_sls = val.add("s63-tab-sub-slope", sig(sl_sub, 4))           # 50.37
val.add("s63-tab-ratio", sig(F(s_sls) / F(s_slv), 3))          # 1.13
val.add("s63-tab-Hratio", sig(F(s_Hsub) / F(s_Hvap), 3))       # 1.13
# melting slope in MPa per kelvin and bar per kelvin, from the printed table value
s_mslope_MPa = val.add("s63-mslope-MPa", sig(-sl_fus / 1e6, 4))   # 13.47
s_mslope_bar = val.add("s63-mslope-bar", sig(-sl_fus / 1e5, 4))   # 134.7
s_dTdp = val.add("s63-dTdp-mK", sig(1e3 / F(s_mslope_bar), 3))     # mK per bar, 7.42
# IAPWS checks: melting-curve slope from Eq. 1 and sublimation slope from Eq. 6, at 273.16 K
dpdT_melt_iapws = -(MC["p_star"] / MC["T_star"]) * sum(MC[f"a{i}"] * MC[f"b{i}"] for i in (1, 2, 3))
val.add("s63-iapws-mslope-MPa", sig(-dpdT_melt_iapws / 1e6, 4))   # 13.47
h = 1e-3
dpdT_sub_iapws = (p_sub(T_TP) - p_sub(T_TP - 2 * h)) / (2 * h)
val.add("s63-iapws-sslope", sig(dpdT_sub_iapws, 4))
dpdT_vap_curve = (p_at_T(275.0) - row_tp["p"]) / (275.0 - T_TP) * 1e5   # chord, for the check only
# normal melting point from the slope: 1 atm lies (1.01325 bar - p_tp) above the triple point;
# the triple-point pressure is printed once for the chapter, 611.657 Pa (chapter editor, C3)
s_pt_Pa = val.add("s63-pt-Pa", sig(P_TP, 6))                    # 611.657 Pa
s_dp_tm = val.add("s63-tm-dp", fx(F(s_atm) - F(s_pt_Pa) / 1e5, 3))   # 1.007 bar
s_dT_tm = val.add("s63-tm-dT", sig(F(s_dp_tm) * F(s_dTdp) / 1e3, 3))   # K, 0.00747
val.add("s63-tm-T", fx(F(s_Ttp) - F(s_dT_tm), 4))              # 273.1525
val.add("s63-tm-T-iapws", fx(T_MELT_ATM, 4))                   # 273.1525
# carbon dioxide: melting slope at its triple point (Span-Wagner Eq. 3.10)
CO2M = species("CO2", "melting_curve_sw")[0]
T_TP_CO2 = species("CO2", "T_triple")
P_TP_CO2 = species("CO2", "p_triple") * 1e6           # Pa
slope_co2 = P_TP_CO2 * CO2M["a1"] / T_TP_CO2           # Pa K-1
s_co2sl = val.add("s63-co2-mslope", sig(slope_co2 / 1e5, 3))   # bar per K, 46.8 (flag N7)
s_co2T = val.add("s63-co2-Tt", fx(T_TP_CO2, 2))                # 216.59
s_co2p = val.add("s63-co2-pt", sig(P_TP_CO2 / 1e5, 3))         # 5.18 bar, as 6.1 prints it (C3)

# ---------------------------------------------------------------------------------------
# Clausius-Clapeyron: the three approximations at the normal boiling point
# ---------------------------------------------------------------------------------------
Vid_bp = R * T_BP / ATM
val.add("s63-bp-Vl", sig(VM_LIQ_BP * 1e6, 4))                  # cm3 mol-1, 18.80
val.add("s63-bp-Vg", sig(VM_VAP_BP * 1e3, 4))                  # L mol-1, 30.14
val.add("s63-bp-Vid", sig(Vid_bp * 1e3, 4))                    # L mol-1, 30.62
val.add("s63-bp-vlpct", sig(100 * VM_LIQ_BP / VM_VAP_BP, 2))   # 0.062
val.add("s63-bp-idpct", sig(100 * (Vid_bp / VM_VAP_BP - 1), 2))  # 1.6
cc_ratio = (VM_VAP_BP - VM_LIQ_BP) / Vid_bp
val.add("s63-bp-slopepct", sig(100 * (1 - cc_ratio), 2))       # CC slope too small by 1.6%
val.add("s63-bp-cslope", sig(slope_bp / 1e5, 4))               # bar per K, 0.03617
# enthalpy of vaporization along the curve
Hcurve = {r["T"]: (r["h_vapor"] - r["h_liquid"]) * 1e3 for r in VPC}
val.add("s63-h645-T", fx(645.0, 0))
val.add("s63-h645-H", sig(Hcurve[645.0] / 1e3, 3))             # 6.30
val.add("s63-Tc", fx(species("H2O", "Tc"), 2))                 # 647.10, as 1.4 and 6.1 print it (C4)

# ---------------------------------------------------------------------------------------
# Figure: ln(p*/p0) against 1/T, measured, and the line through the normal boiling point
# ---------------------------------------------------------------------------------------
Tm = np.array([T for T, p in CURVE])
pm = np.array([p for T, p in CURVE])
x = 1000.0 / Tm
y = np.log(pm * 1e5 / PSTD)
p_line = (ATM / 1e5) * np.exp(-(DVAPH_BP / R) * (1 / Tm - 1 / T_BP))
y_line = np.log(p_line * 1e5 / PSTD)
dep = 100 * (pm / p_line - 1)


def line_p(T):
    return (ATM / 1e5) * math.exp(-(DVAPH_BP / R) * (1 / T - 1 / T_BP))


dep_298 = 100 * (row_298["p"] / line_p(298.15) - 1)
dep_645 = 100 * (p_at_T(645.0) / line_p(645.0) - 1)
# the 20 K on either side of the normal boiling point
near = [abs(100 * (p / line_p(T) - 1)) for T, p in CURVE if abs(T - T_BP) <= 20.0]
val.add("s63-fig-near", sig(max(near), 1))                     # percent, within 20 K
val.add("s63-fig-near-dT", "20")
val.add("s63-fig-dep298", sig(-dep_298, 2))                    # percent below the line
val.add("s63-fig-dep645", sig(-dep_645, 2))
val.add("s63-fig-xs", "1000")                                    # the axis is 1000 K/T (PC-117)
# straight line fitted to the everyday range 275-370 K: its slope is an average dvapH
sel = [(T, p) for T, p in CURVE if 275.0 <= T <= 370.0]
xs = np.array([1 / T for T, p in sel])
ys = np.array([math.log(p) for T, p in sel])
slope_fit = np.polyfit(xs, ys, 1)[0]
H_fit = -slope_fit * R
val.add("s63-fit-Tlo", "275")
val.add("s63-fit-Thi", "370")
val.add("s63-fit-H", sig(H_fit / 1e3, 4))                      # 43.29
val.add("s63-fit-Hlo", sig(Hcurve[275.0] / 1e3, 4))            # 44.98
val.add("s63-fit-Hhi", sig(Hcurve[370.0] / 1e3, 4))
# Bias of this fit from the vapor's nonideality (editor, flags S2 and N2): the same rows, with ln p
# built from the measured dvapH(T) for an ideal vapor and no liquid volume (trapezoid rule in 1/T),
# fitted the same way; the bias is the ratio of the two fitted slopes.
ln_id = [math.log(sel[0][1])]
for (Ta, pa), (Tb, pb) in zip(sel[:-1], sel[1:]):
    ln_id.append(ln_id[-1] - 0.5 * (Hcurve[Ta] + Hcurve[Tb]) / R * (1 / Tb - 1 / Ta))
slope_id = np.polyfit(xs, np.array(ln_id), 1)[0]
fit_bias = 100 * (slope_fit / slope_id - 1)
val.add("s63-fit-bias", sig(fit_bias, 1))                     # percent, about 0.4

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XLIM = (1.4, 3.8)
YLIM_A = (-6, 8)
YLIM_B = (-30, 10)                 # room for the panel label above the zero line (flag B5)
fig, (ax, bx) = plt.subplots(2, 1, figsize=(3.25, 3.7), sharex=True,
                             gridspec_kw={"height_ratios": [2.0, 1.15], "hspace": 0.08})
xl = np.linspace(XLIM[0], XLIM[1], 50)
yl = np.log((ATM / PSTD) * np.exp(-(DVAPH_BP / R) * (xl / 1000.0 - 1 / T_BP)))
ax.plot(xl, yl, color=BLUE, lw=1.2, ls=(0, (5, 2)), zorder=2)
ax.plot(x, y, "o", ms=2.6, color=GARNET, mew=0, zorder=3)
xb, yb = 1000.0 / T_BP, math.log(ATM / PSTD)
ax.plot([xb], [yb], "o", ms=6, mfc="none", mec=SLATE, mew=0.8, zorder=4)
ax.annotate("normal boiling point", xy=(xb, yb), xytext=(xb + 0.15, yb + 2.4), fontsize=7.5,
            ha="left", va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6))
x298, y298 = 1000.0 / 298.15, math.log(row_298["p"] * 1e5 / PSTD)
ax.plot([x298], [y298], "o", ms=6, mfc="none", mec=SLATE, mew=0.8, zorder=4)
ax.annotate("298.15 K", xy=(x298, y298), xytext=(x298 - 0.12, y298 - 1.9), fontsize=7.5,
            ha="right", va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6))
ax.text(1.6, 1.5, "measured", color=GARNET, fontsize=7.5, ha="left", va="center")
ax.text(1.72, 6.6, "computed line", color=BLUE, fontsize=7.5, ha="left", va="center")
ax.set_ylim(*YLIM_A)
ax.set_ylabel("Vapor pressure, ln($p$*/$p$°)")    # Arial's * already sits at superscript height
ax.text(0.03, 0.95, "(a)", transform=ax.transAxes, fontsize=8, fontweight="bold", va="top")
bx.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)), zorder=1)
bx.plot(x, dep, "-o", ms=2.2, lw=1.2, color=GARNET, mew=0, zorder=3)
bx.set_ylim(*YLIM_B)
bx.set_xlim(*XLIM)
bx.set_xlabel("Inverse temperature, 1000 K/$T$")
bx.set_ylabel("Departure from\nthe line/%")
bx.text(0.03, 0.94, "(b)", transform=bx.transAxes, fontsize=8, fontweight="bold", va="top")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_03_vapor." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch06_03_vapor.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "1000 K/T", "Measured vapor pressure/bar", "ln(p*/p0), measured",
                "ln(p*/p0), computed line", "Departure of the measured pressure from the line/%"])
    for T, p, xx, yy, ylin, d in zip(Tm, pm, x, y, y_line, dep):
        w.writerow([fx(T, 2), fx(xx, 4), sig(p, 5), fx(yy, 3), fx(ylin, 3), fx(d, 1)])
val.add("s63-fig-alt", (
    "Graph of ln of vapor pressure against 1/T for water: measured points lie on a nearly straight "
    "line and fall below it at both ends."))
assert len(val.items[-1][1]) <= 150
y_end = y[-1]
MINUS = "−"


def um(s):
    """Unicode minus sign for literal text (figures_and_accessibility.md section 5)."""
    return s.replace("-", MINUS)


val.add("s63-fig-long", (
    f"Two panels share the horizontal axis, 1000 K/T from {XLIM[0]} (about {1000 / XLIM[0]:.0f} K, "
    f"left) to {XLIM[1]} (about {1000 / XLIM[1]:.0f} K, right). Panel a: the vertical "
    f"axis is the natural logarithm of the vapor pressure divided by 1 bar, from {um(str(YLIM_A[0]))} "
    f"to {YLIM_A[1]}. The measured points run from {um(fx(y[0], 2))} at the triple point, 273.16 K, "
    f"to {fx(y_end, 2)} at 645 K, near the critical point. A dashed straight "
    f"line, computed with the enthalpy of vaporization at the normal boiling point, passes through the "
    f"point for {fx(T_BP, 2)} K, where the logarithm is {fx(yb, 3)}. Panel b: the vertical axis is "
    f"the departure of the measured pressure from the line in percent, negative below it, from "
    f"{um(str(YLIM_B[0]))} to {YLIM_B[1]}. The curve stays within "
    f"{sig(max(near), 1)} percent of zero within 20 K of the boiling point and falls to "
    f"{um(sig(dep_645, 2))} percent at 645 K, "
    f"{um(sig(dep_298, 2))} percent at 298 K and {um(sig(dep[0], 2))} percent at the triple point."))
val.add("s63-fig-deptp", sig(-dep[0], 2))

# ---------------------------------------------------------------------------------------
# Worked example and exercises: the integrated equation solved for T
# ---------------------------------------------------------------------------------------
def cc_T(prefix, p2_str, T1_str=s_Tbp, p1_str=s_atm, H_str=s_Hbp):
    """Solve 1/T2 = 1/T1 - (R/dH) ln(p2/p1) from the printed inputs, printing each step."""
    lnr = math.log(F(p2_str) / F(p1_str))
    s_lnr = val.add(prefix + "-lnr", sig(lnr, 4))
    rh = F(s_R) / (F(H_str) * 1e3)
    m_rh, e_rh = mant_exp(rh, 4)
    val.add(prefix + "-RH", m_rh)
    val.add(prefix + "-RH-exp", str(e_rh))
    prod = F(m_rh) * 10 ** e_rh * F(s_lnr)
    m_pr, e_pr = mant_exp(prod, 4)
    val.add(prefix + "-prod", mag(m_pr))
    val.add(prefix + "-prod-exp", str(e_pr))
    inv1 = 1 / F(T1_str)
    s_inv1 = val.add(prefix + "-inv1", fx(inv1 * 1e3, 4))          # x 10^-3 K-1
    inv2 = F(s_inv1) * 1e-3 - F(m_pr) * 10 ** e_pr
    s_inv2 = val.add(prefix + "-inv2", fx(inv2 * 1e3, 4))
    T2 = 1 / (F(s_inv2) * 1e-3)
    s_T2 = val.add(prefix + "-T", fx(T2, 1))
    val.add(prefix + "-C", k2c(F(s_T2), 1))
    return F(s_T2)


ALT = {r["Z"]: r for r in MAT["us_standard_atmosphere"]["pressure_at_altitude"]["value"]}
# Worked example: about 3650 m (La Paz)
lp = ALT[3650]
val.add("s63-we-z", str(lp["Z"]))
s_we_p = val.add("s63-we-p", sig(lp["P_mb"] / 1e3, 4))          # bar, 0.6452
we_T = cc_T("s63-we", s_we_p)
we_meas = T_at_p(lp["P_mb"] / 1e3)
val.add("s63-we-Tmeas", fx(we_meas, 1))
val.add("s63-we-diff", fx(abs(F(fx(we_meas, 1)) - we_T), 1))
val.add("s63-we-drop", fx(F(s_Tbp) - we_T, 1))                  # below the normal boiling point
assert abs(we_meas - 360.95) < 0.05
# Your turn: a pressure canner at sea level, 10.5 psi gauge (USDA)
CAN = {r["p_gauge_psi"]: r for r in MAT["pressure_canner"]["value"]}


def canner(prefix, psi):
    r = CAN[psi]
    val.add(prefix + "-psi", ("%g" % psi))
    s_pg = val.add(prefix + "-pg", sig(psi * PSI / 1e5, 3))          # bar (flag N6: 3 figures)
    dec_pg = len(s_pg.split(".")[1]) if "." in s_pg else 0
    s_pa = val.add(prefix + "-pa", fx(F(s_atm) + F(s_pg), dec_pg))   # bar absolute
    T = cc_T(prefix, s_pa)
    TF = (r["T_F"] + F_OFF) / F_DIV
    val.add(prefix + "-F", str(r["T_F"]))
    val.add(prefix + "-FK", fx(TF, 0))                               # whole degF -> whole K (flag N5)
    val.add(prefix + "-Tmeas", fx(T_at_p(F(s_pa)), 1))
    return T


yt_T = canner("s63-yt", 10.5)
e6_T = canner("s63-e6", 15)
# E6 states the guide's range as printed, 10 to 15 psi and 240 to 250 degF (flag N4)
val.add("s63-e6-psilo", "%g" % CAN[15]["p_gauge_psi_range"][0])
val.add("s63-e6-Flo", str(CAN[15]["T_F_range"][0]))
assert CAN[15]["p_gauge_psi_range"][1] == 15 and CAN[15]["T_F_range"][1] == CAN[15]["T_F"]

# ---------------------------------------------------------------------------------------
# In practice: freeze-drying (chosen product and condenser temperatures)
# ---------------------------------------------------------------------------------------
s_HoverR = val.add("s63-sub-HR", sig(F(s_Hsub) * 1e3 / F(s_R), 4))   # 6141 K


def sub_est(prefix, theta_C):
    T = c2k(theta_C, 0)
    val.add(prefix + "-C", str(theta_C).replace("-", ""))         # the text writes the minus sign
    s_T = val.add(prefix + "-T", fx(T, 0))
    dinv = 1 / F(s_T) - 1 / F(s_Ttp)
    m_d, e_d = mant_exp(dinv, 4)
    val.add(prefix + "-dinv", m_d)
    val.add(prefix + "-dinv-exp", str(e_d))
    s_x = val.add(prefix + "-x", sig(F(s_HoverR) * F(m_d) * 10 ** e_d, 4))
    p = F(s_pt_Pa) * math.exp(-F(s_x))
    s_p = val.add(prefix + "-p", sig(p, 3))
    val.add(prefix + "-p-iapws", sig(p_sub(T), 3))
    val.add(prefix + "-pct", sig(abs(F(s_p) / F(sig(p_sub(T), 3)) - 1) * 100, 1))
    return p


fd_p = sub_est("s63-fd", -25)
cd_p = sub_est("s63-cd", -60)
val.add("s63-fd-ratio", sig(F(sig(fd_p, 3)) / F(sig(cd_p, 3)), 2))

# ---------------------------------------------------------------------------------------
# Misconception: a skater (chosen round values) and a frozen pond at -10 degC
# ---------------------------------------------------------------------------------------
# chosen example values (not registry data), each defined once (flag N11)
S_SK_M = "70"        # kg, mass of a skater
S_SK_A = "1.0"       # cm2, contact area of a blade
S_SK_A2 = "0.50"     # cm2, contact area on an edge (Problem 2)
SK_A = F(S_SK_A) * 1e-4                                         # m2
val.add("s63-sk-m", S_SK_M)
val.add("s63-sk-A", S_SK_A)                                     # cm2
val.add("s63-cm2-exp", "-4")                                    # 1 cm2 = 10^-4 m2
s_g = val.add("s63-g", sig(G_N, 4))                             # 9.807
sk_p = F(S_SK_M) * F(s_g) / SK_A                                # Pa
s_skp = val.add("s63-sk-p-MPa", sig(sk_p / 1e6, 2))             # 6.9 MPa
val.add("s63-sk-p-bar", sig(sk_p / 1e5, 2))                     # 69 bar
s_skdT = val.add("s63-sk-dT", sig(sk_p / 1e6 / F(s_mslope_MPa), 2))  # 0.51 K, unrounded pressure (D24)
val.add("s63-sk-Tm", fx(F(fx(ZERO_C, 2)) - F(s_skdT), 2))      # 272.64 K
val.add("s63-sk-Cm", s_skdT)                                    # -0.51 degC (text writes the minus)
pond_T = c2k(-10, 0)                                            # 263 K as printed
val.add("s63-pond-C", "10")
val.add("s63-pond-T", fx(pond_T, 0))
pond_p = p_melt(pond_T)                                         # Pa, IAPWS Eq. 1 at the printed 263 K (flag S10)
s_pondp = val.add("s63-pond-p", sig(pond_p / 1e6, 2))           # MPa, 110
val.add("s63-pond-m", sig(F(s_pondp) * 1e6 * SK_A / F(s_g), 2))   # kg on 1.0 cm2
# the same from the straight-line Clapeyron slope, for the note only
pond_p_lin = 10.0 * F(s_mslope_MPa)

# ---------------------------------------------------------------------------------------
# Glacier: the base of the Antarctic ice sheet (mean grounded thickness, Bedmap3; PC-869)
# ---------------------------------------------------------------------------------------
AIS = MAT["antarctic_ice_sheet"]
s_rho = val.add("s63-rho-ice", sig(ice_atm["rho"], 4))          # 916.7 kg m-3


def glacier(prefix, h_m):
    s_h = val.add(prefix + "-h", str(h_m))
    p = F(s_rho) * F(s_g) * h_m                                  # Pa
    s_p = val.add(prefix + "-p-MPa", sig(p / 1e6, 4))
    val.add(prefix + "-p-bar", sig(p / 1e5, 4))
    dT = p / 1e6 / F(s_mslope_MPa)                               # unrounded pressure (D24)
    val.add(prefix + "-dT", sig(dT, 3))
    val.add(prefix + "-Tm", fx(F(fx(ZERO_C, 2)) - dT, 2))
    Ti = T_melt(ATM + p)
    val.add(prefix + "-Tm-iapws", fx(Ti, 2))
    return p


gl_p = glacier("s63-gl", AIS["mean_thickness_grounded"]["value"])
e5_p = glacier("s63-e5", AIS["max_thickness"]["value"])

# ---------------------------------------------------------------------------------------
# Exercises
# ---------------------------------------------------------------------------------------
# E1 carbon dioxide: melting temperature at 100 bar from the slope, and from Span-Wagner Eq. 3.10
E1_P = 100.0                                                     # bar, chosen
val.add("s63-e1-p", "100")
s_e1dT = val.add("s63-e1-dT", sig((E1_P - F(s_co2p)) / F(s_co2sl), 3))
val.add("s63-e1-dp", sig(E1_P - F(s_co2p), 4))
val.add("s63-e1-T", fx(F(s_co2T) + F(s_e1dT), 1))
ratio = E1_P * 1e5 / P_TP_CO2
a1, a2 = CO2M["a1"], CO2M["a2"]
xx = (-a1 + math.sqrt(a1 * a1 + 4 * a2 * (ratio - 1))) / (2 * a2)
val.add("s63-e1-T-sw", fx(T_TP_CO2 * (1 + xx), 1))

# E2 ethanol: enthalpy of vaporization from two vapor pressures (Antoine, inside 292.77-366.63 K)
AE = species("C2H5OH", "antoine_webbook")[0]


def antoine(A, T):
    assert A["T_low"] <= T <= A["T_high"], T
    return 10 ** (A["A"] - A["B"] / (T + A["C"]))


E2_T1, E2_T2 = 300.0, 340.0
val.add("s63-e2-T1", "300.0")
val.add("s63-e2-T2", "340.0")
s_e2p1 = val.add("s63-e2-p1", sig(antoine(AE, E2_T1), 4))
s_e2p2 = val.add("s63-e2-p2", sig(antoine(AE, E2_T2), 4))
s_e2ln = val.add("s63-e2-lnr", sig(math.log(F(s_e2p2) / F(s_e2p1)), 4))
e2_dinv = 1 / F("300.0") - 1 / F("340.0")
m_e2, x_e2 = mant_exp(e2_dinv, 4)
val.add("s63-e2-dinv", m_e2)
val.add("s63-e2-dinv-exp", str(x_e2))
e2_H = F(s_R) * F(s_e2ln) / (F(m_e2) * 10 ** x_e2)
val.add("s63-e2-H", sig(e2_H / 1e3, 3))
val.add("s63-e2-H298", sig(species("C2H5OH", "dHvap_298"), 4))
val.add("s63-e2-Hbp", sig(species("C2H5OH", "dHvap"), 4))
val.add("s63-e2-Tbp", fx(DATA["species"]["C2H5OH"]["dHvap"]["T"], 1))

# Benzene at its normal boiling point: the values Sections 3.1 and 4.2 print, read from the same
# registry key (species.C6H6.saturation_enthalpies, 1 atm row; Tb to two decimals; flag N1)
BZ_SAT = species("C6H6", "saturation_enthalpies")
bz_bp = [r for r in BZ_SAT if abs(r["p"] - ATM / 1e5) < 1e-9][0]
bz_298 = [r for r in BZ_SAT if abs(r["T"] - 298.15) < 1e-9][0]
BZ_TB = bz_bp["T"]
BZ_H = (bz_bp["h_vapor"] - bz_bp["h_liquid"]) * 1e3            # J mol-1
s_e4Tb = val.add("s63-e4-Tb", fx(BZ_TB, 2))                    # 353.22
s_bzH = val.add("s63-e4-Hbp", sig(BZ_H / 1e3, 4))               # 30.75

# E3 (editor, flag P12): the Clapeyron slope of benzene's vapor-pressure line at its normal boiling
# point from the molar volumes of the coexisting phases (WebBook, saturation_1atm_vs), and the fall
# of the boiling point when the air pressure drops by a chosen 1.0 kPa
bz_vs = species("C6H6", "saturation_1atm_vs")[0]
assert abs(bz_vs["T"] - BZ_TB) < 1e-6
s_e3Vl = val.add("s63-e3-Vl", sig(1e3 / bz_vs["rho_liquid"], 4))       # cm3 mol-1, 95.97
s_e3VlL = val.add("s63-e3-VlL", sig(F(s_e3Vl) / 1e3, 4))              # L mol-1, 0.09597
s_e3Vg = val.add("s63-e3-Vg", sig(1 / bz_vs["rho_vapor"], 4))         # L mol-1, 28.00
s_e3dV = val.add("s63-e3-dV", fx(F(s_e3Vg) - F(s_e3VlL), 2))          # L mol-1, 27.90
val.add("s63-e3-HJ", "{:,}".format(int(round(F(s_bzH) * 1e3))).replace(",", "{,}"))   # 30,750
s_e3sl = val.add("s63-e3-slope", sig(F(s_bzH) * 1e3 / (F(s_e4Tb) * F(s_e3dV)), 4))  # J L-1 K-1 = kPa K-1
s_e3dp = val.add("s63-e3-dp", "1.0")                                  # kPa, chosen
val.add("s63-e3-dT", sig(F(s_e3dp) / F(s_e3sl), 2))                   # K

# E4 Trouton's rule (Section 4.2's mean, recomputed here as ch04_02.py does it, with benzene from
# saturation_enthalpies) and the vapor pressure of benzene at 298.15 K
def organic(sp):
    e = DATA["species"][sp]["dHvap"]
    return e["value"] * 1e3 / e["T"]


TROUTON = (BZ_H / BZ_TB + sum(organic(s) for s in ("C6H12", "C6H14", "C7H8", "CCl4", "C4H10O"))) / 6
s_tr = val.add("s63-e4-tr", sig(TROUTON, 3))                    # as Section 4.2 prints it
s_e4H = val.add("s63-e4-H", sig(F(s_tr) * F(s_e4Tb) / 1e3, 3))  # kJ mol-1
val.add("s63-e4-T", "298.15")
e4_dinv = 1 / 298.15 - 1 / F(s_e4Tb)
m_e4, x_e4 = mant_exp(e4_dinv, 4)
val.add("s63-e4-dinv", m_e4)
val.add("s63-e4-dinv-exp", str(x_e4))
s_e4x = val.add("s63-e4-x", sig(F(s_e4H) * 1e3 / F(s_R) * F(m_e4) * 10 ** x_e4, 4))
s_e4p = val.add("s63-e4-p", sig(F(s_atm) * math.exp(-F(s_e4x)), 3))
AB = species("C6H6", "antoine_webbook")[0]
s_e4meas = val.add("s63-e4-pmeas", sig(antoine(AB, 298.15), 3))
val.add("s63-e4-pct", sig(100 * (F(s_e4p) / F(s_e4meas) - 1), 2))
val.add("s63-e4-H298", sig(bz_298["h_vapor"] - bz_298["h_liquid"], 4))   # same key as Hbp, 33.86

# ---------------------------------------------------------------------------------------
# Problems
# ---------------------------------------------------------------------------------------
# P1: the line through the normal boiling point at 298.15 K and at 500 K
val.add("s63-p1-T1", "298.15")
val.add("s63-p1-T2", "500.0")
# 1/T - 1/T1 for both temperatures, printed in units of 10^-4 K-1
val.add("s63-p1-dexp", "-4")
p1_da = (1 / 298.15 - 1 / F(s_Tbp)) * 1e4
p1_db = (1 / 500.0 - 1 / F(s_Tbp)) * 1e4
val.add("s63-p1-da", sig(p1_da, 4))
val.add("s63-p1-db", sig(p1_db, 4))


def cc_p(key, H_str, d_str):
    """p* = p1 exp(-x), x = (dH/R)(1/T - 1/T1), from the printed inputs; x printed to 4 figures."""
    x = F(H_str) * 1e3 / R * d_str * 1e-4                  # unrounded (D24, PC-031)
    val.add(key + "-x", sig(x, 4))
    return F(s_atm) * math.exp(-x)


p1a = cc_p("s63-p1-a", s_Hbp, p1_da)
p1a_meas = row_298["p"]
s_p1a = val.add("s63-p1-pa", sig(p1a, 3))
s_p1am = val.add("s63-p1-pa-meas", sig(p1a_meas, 4))
val.add("s63-p1-pa-pct", sig(100 * (p1a / F(s_p1am) - 1), 2))
p1b = cc_p("s63-p1-b", s_Hbp, p1_db)
p1b_meas = p_at_T(500.0)
s_p1b = val.add("s63-p1-pb", sig(p1b, 4))          # 28.17, so the percentage checks (flag N2)
s_p1bm = val.add("s63-p1-pb-meas", sig(p1b_meas, 4))
val.add("s63-p1-pb-pct", sig(100 * (p1b / F(s_p1bm) - 1), 2))
# with the mean of the enthalpies of vaporization at the two ends of each interval
H298 = F(sig(DVAPH_298 / 1e3, 4))
H500 = F(sig(Hcurve[500.0] / 1e3, 4))
val.add("s63-p1-H298", sig(H298, 4))
val.add("s63-p1-H500", sig(H500, 4))
p1_Ha, p1_Hb = (H298 + F(s_Hbp)) / 2, (H500 + F(s_Hbp)) / 2   # means of the printed inputs
val.add("s63-p1-Ha", sig(p1_Ha, 4))
val.add("s63-p1-Hb", sig(p1_Hb, 4))
p1a2 = cc_p("s63-p1-a2", repr(p1_Ha), p1_da)
p1b2 = cc_p("s63-p1-b2", repr(p1_Hb), p1_db)
s_p1a2 = val.add("s63-p1-pa2", sig(p1a2, 3))
s_p1b2 = val.add("s63-p1-pb2", sig(p1b2, 3))
val.add("s63-p1-pa2-pct", sig(100 * (p1a2 / F(s_p1am) - 1), 2))     # 3.5 (PC-031)
assert p1b2 < F(s_p1bm)                                      # printed as "too low" (flag N3)
val.add("s63-p1-pb2-pct", sig(100 * (1 - p1b2 / F(s_p1bm)), 2))
# ideal vapor at 500 K: the measured vapor-pressure ratio of real to ideal molar volume is not
# in the registry, so the solution names the approximation without a number
# P2: the skater on an edge (half the contact area)
val.add("s63-p2-A", S_SK_A2)
p2_p = F(S_SK_M) * F(s_g) / (F(S_SK_A2) * 1e-4) / 1e6                  # MPa, unrounded (D24)
s_p2p = val.add("s63-p2-p", sig(p2_p, 2))
p2_dT = p2_p / F(s_mslope_MPa)
s_p2dT = val.add("s63-p2-dT", sig(p2_dT, 2))
val.add("s63-p2-Tm", fx(F(fx(ZERO_C, 2)) - p2_dT, 1))
val.add("s63-p2-Cm", s_p2dT)

# ---------------------------------------------------------------------------------------
# Small values the text quotes once
# ---------------------------------------------------------------------------------------
val.add("s63-T298", "298.15")
val.add("s63-Troom", "298")                                      # room temperature in prose (D24)
val.add("s63-pt-r", sig(P_TP, 3))                                # 612 Pa in running prose (D24)
# OS [041]: the lambda transition of helium-4 on its vapor-pressure curve (ITS-90), three figures
val.add("s63-lambda-T", sig(species("He", "lambda_point_svp"), 3))   # 2.18 K
val.add("s63-pstd", sig(PSTD / 1e5, 1))                          # p0 = 1 bar
val.add("s63-zeroC", "0")
val.add("s63-inv-exp", "-3")                                     # 1/T printed in units of 10^-3 K-1
val.add("s63-tab-steep", "{:,}".format(int(sig(-sl_fus / F(s_sls), 1))))   # melting/sublimation slope
val.add("s63-tp-vratio", "{:,}".format(int(sig(VM_VAP_TP / VM_LIQ_TP, 1))))  # vapor/liquid volume
val.add("s63-bp-HJ", "{:,}".format(int(round(F(s_Hbp) * 1e3))).replace(",", "{,}"))   # 40,650 J mol-1
val.add("s63-yt-hot", fx(F(dict(val.items)["s63-yt-T"]) - F(s_Tbp), 1))   # canner above 1 atm boiling
V = dict(val.items)
# fractional rise of the vapor pressure per kelvin, dvapH/(R T^2), from printed values
rel_bp = 100 * F(s_Hbp) * 1e3 / (F(s_R) * F(s_Tbp) ** 2)
rel_298 = 100 * F(V["s63-p1-H298"]) * 1e3 / (F(s_R) * 298.15 ** 2)
s_rbp = val.add("s63-rel-bp", sig(rel_bp, 3))                    # percent per kelvin, 3.51
s_r298 = val.add("s63-rel-298", sig(rel_298, 3))                 # 5.95
val.add("s63-dbl-298", sig(math.log(2) / (F(s_r298) / 100), 3))  # kelvin to double, 11.6
# Clausius-Clapeyron slope at the triple point against the Clapeyron slope of the table
val.add("s63-tp-ccslope", sig(F(s_pt_Pa) * F(s_Hvap) * 1e3 / (F(s_R) * F(s_Ttp) ** 2), 4))
# the vaporization line steepens from the triple point to the normal boiling point
val.add("s63-vap-steepen", sig(F(V["s63-bp-cslope"]) * 1e5 / F(s_slv), 2))
# boiling point drop per kilometer between sea level and about 3650 m
val.add("s63-we-perkm", sig(F(V["s63-we-drop"]) / (lp["Z"] / 1000.0), 2))
# dry ice: where the sublimation line of CO2 crosses 1 atm, from its triple point and dsubH
s_diH = val.add("s63-di-H", sig(species("CO2", "dHsub"), 3))     # 25.2 kJ mol-1 (Chapter 3 entry)
di_T = cc_T("s63-di", s_atm, T1_str=s_co2T, p1_str=s_co2p, H_str=s_diH)
val.add("s63-di-Tmeas", fx(species("CO2", "T_sublimation_1atm"), 1))   # 194.7, as 6.1 (C6)
# water sealed in a rigid container at -5 degC: ice forms until the pressure reaches the melting
# pressure at that temperature (IAPWS Eq. 1)
val.add("s63-pipe-C", "5")
val.add("s63-pipe-T", fx(c2k(-5, 0), 0))
pipe_T = c2k(-5, 0)                                             # 268 K as printed (flag S10)
val.add("s63-pipe-p", sig(p_melt(pipe_T) / 1e6, 2))             # MPa, 62
# thickness of ice that lowers the melting point by one kelvin
val.add("s63-gl-hperK", sig(F(s_mslope_MPa) * 1e6 / (F(s_rho) * F(s_g)), 2))

# values are pasted into TeX: no special characters (thousands separators written as {,})
for key, text in val.items:
    t = text.replace("{,}", "")
    assert not any(c in t for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), "duplicate key"
val.write()

print("dfusH %.2f dvapH %.2f dsubH %.2f J/mol at Tt" % (DFUSH_TP, DVAPH_TP, DSUBH_TP))
print("Vm ice %.4f liq %.4f vap %.1f cm3/mol" % (VM_ICE_TP * 1e6, VM_LIQ_TP * 1e6, VM_VAP_TP * 1e6))
print("slopes fus %.5g vap %.5g sub %.5g Pa/K; IAPWS melt %.5g sub %.5g; curve chord %.4g" % (
    sl_fus, sl_vap, sl_sub, dpdT_melt_iapws, dpdT_sub_iapws, dpdT_vap_curve))
print("bp slope %.5g Pa/K, CC ratio %.5f; fit H %.1f" % (slope_bp, cc_ratio, H_fit))
print("dep 298 %.2f%% 645 %.2f%% near %.2f%%" % (dep_298, dep_645, max(near)))
print("WE T %.2f meas %.3f; YT %.2f; E6 %.2f; fit bias %.3f%%" % (we_T, we_meas, yt_T, e6_T, fit_bias))
print("freeze-dry %.3f Pa (IAPWS %.3f); condenser %.4f (IAPWS %.4f)" % (
    fd_p, p_sub(248.0), cd_p, p_sub(213.0)))
print("skate p %.4g Pa; pond p %.4g Pa (linear %.4g MPa)" % (sk_p, pond_p, pond_p_lin))
print("glacier p %.5g Pa Tm IAPWS %.3f; e5 p %.5g Tm %.3f" % (gl_p, T_melt(ATM + gl_p), e5_p, T_melt(ATM + e5_p)))
print("E2 H %.0f; Trouton %.3f; P1 a %.5f (meas %.5f) b %.4f (meas %.4f) a2 %.5f b2 %.4f" % (
    e2_H, TROUTON, p1a, p1a_meas, p1b, p1b_meas, p1a2, p1b2))
for k, v in val.items:
    print("  ", k, "=", v[:70])
