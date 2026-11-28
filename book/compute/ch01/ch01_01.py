"""Section 1.1 The ideal gas: every number, the figure and its data.

Writes compute/out/ch01_01.tex (values for the text, boxes, exercises, solutions, alt text and
long description) and figures/ch01_01_charles.{pdf,svg,csv}.

Registry values: k_B and N_A (gas constant), the bar, the standard atmosphere, the torr, the zero
of the Celsius scale, the triple point of water, g_n, molar masses, the composition and molar mass
of dry air, the 2025 CO2 mole fraction, the measured summit pressure of Mt. Everest, the
densities of mercury and water at 298.15 K (hydrostatic pressure, added 2026-11-13), and NIST
reference-equation densities of nitrogen (1 bar at 300 K; 2, 4 and 6 bar at 150-700 K) and argon
(2 bar, 300 K). Input conditions (amounts, temperatures, pressures, volumes) are chosen here, once,
and reach the text through \\val like every computed result.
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

R = gas_constant()                                  # J K-1 mol-1, exact (k_B N_A)
STD = DATA["standards"]
BAR = STD["bar"]["value"]                           # Pa per bar (definition)
ATM = STD["atm"]["value"]                           # Pa per atm (definition)
TORR_PER_ATM = STD["torr_per_atm"]["value"]         # 760 Torr per atm (definition)
TORR = ATM / TORR_PER_ATM                           # Pa per Torr
T0 = STD["T_celsius_zero"]["value"]                 # 273.15 K
T_TP = STD["T_triple_water"]["value"]               # 273.16 K
G_N = STD["g_n"]["value"]                           # m s-2
LITRE = 1e-3                                        # m3 per L (definition of the liter)
R_LBAR = R / (BAR * LITRE)                          # L bar K-1 mol-1
AIR = DATA["materials"]["dry_air"]
Y_AIR = {row["species"]: row["x"] for row in AIR["composition"]["value"]}
Y_CO2_2025 = AIR["co2_mole_fraction_2025"]["value"] * 1e-6
M_AIR = AIR["molar_mass"]["value"]
P_EVEREST_TORR = AIR["pressure_everest_summit"]["value"]

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"


def dec(x, d):
    """x with d decimal places."""
    return f"{x:.{d}f}"


def dec1(x):
    """x to one decimal place, rounding halves up (313.15 -> 313.2, as a student would)."""
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal(repr(round(x, 9))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def group(x):
    """Integer with commas for thousands (prose style; never inside \\SI)."""
    return f"{int(round(x)):,}"


val = Values("ch01_01")

# ---------------------------------------------------------------------------------------
# Lead: one mole of hydrogen and one of carbon dioxide fill the same volume
# ---------------------------------------------------------------------------------------
M_H2, M_CO2 = species("H2", "molar_mass"), species("CO2", "molar_mass")
lead_T, lead_p = 300.0, 1.0
# real molar volumes from the registry's NIST densities at 300 K and 1 bar (editor, 2026-11-11)
lead_V = {s: 1 / next(r for r in species(s, "isotherm_300K") if r["p"] == lead_p)["rho"]
          for s in ("H2", "CO2")}
assert sig(lead_V["H2"], 2) == sig(lead_V["CO2"], 2), lead_V
val.add("s11-lead-ratio", sig(M_CO2 / M_H2, 2))
val.add("s11-lead-T", "300")
val.add("s11-lead-p", "1.00")
val.add("s11-lead-V", sig(lead_V["CO2"], 2))       # both gases: about 25 L

# ---------------------------------------------------------------------------------------
# Pressure units
# ---------------------------------------------------------------------------------------
val.add("s11-bar-pa", group(BAR))                   # 100,000 (plain text, with nbsp Pa)
val.add("s11-atm-pa", group(ATM))                   # 101,325
val.add("s11-atm-bar", f"{ATM / BAR:.5f}")          # 1.01325 (exact)
val.add("s11-atm-bar-r", sig(ATM / BAR, 2))         # 1.0, for "about" the air pressure
val.add("s11-torr-per-atm", str(TORR_PER_ATM))      # 760
val.add("s11-torr-pa", sig(TORR, 3))                # 133 (D24: three figures in prose)
air_column_t = ATM / G_N / 1000                     # metric tons of air above each m2
val.add("s11-air-column", sig(air_column_t, 3))

# Hydrostatic pressure p = rho g h (OS note 6, 2026-11-13): barometer columns at 1 atm and the
# depth of water that adds 1 bar. Densities at 298.15 K: mercury from its molar mass and molar
# volume (as in Section 6.4), water from its NIST amount density; results from the printed inputs.
rho_hg = species("Hg", "molar_mass") / species("Hg", "Vm_298_l") * 1000          # kg m-3
rho_w = (next(r for r in species("H2O", "liquid_states_1bar") if r["T"] == 298.15)["rho"]
         * species("H2O", "molar_mass"))                                          # kg m-3
g_txt, hg_txt, w_txt = sig(G_N, 3), sig(rho_hg, 5), sig(rho_w, 4)
val.add("s11-g", g_txt)                             # 9.81 m s-2
val.add("s11-hyd-T", "298")                         # both densities at 298.15 K
val.add("s11-hg-rho", hg_txt)                       # 13533 kg m-3
val.add("s11-w-rho", w_txt)                         # 997.0 kg m-3
val.add("s11-hg-h", sig(ATM / (float(hg_txt) * float(g_txt)), 2))     # m, "about 0.76 m"
val.add("s11-w-h", sig(ATM / (float(w_txt) * float(g_txt)), 3))       # m, water barometer
val.add("s11-w-hbar", sig(BAR / (float(w_txt) * float(g_txt)), 3))    # m of water per bar
val.add("s11-w-dp", f"{BAR / BAR:.0f}")             # the 1 bar that s11-w-hbar of water adds

# ---------------------------------------------------------------------------------------
# Temperature scales
# ---------------------------------------------------------------------------------------
val.add("s11-T0", dec(T0, 2))                       # 273.15
val.add("s11-Ttp", dec(T_TP, 2))                    # 273.16
val.add("s11-Ttp-C", dec(T_TP - T0, 2))             # 0.01
# Common misconception: 20.0 C -> 40.0 C at constant p and n
mc_th1, mc_th2 = 20.0, 40.0
mc_T1, mc_T2 = mc_th1 + T0, mc_th2 + T0
val.add("s11-mc-th1", "20.0")
val.add("s11-mc-th2", "40.0")
# inputs known to tenths of a degree: converted values to tenths (addition rule; editor, N3)
val.add("s11-mc-T1", dec1(mc_T1))
val.add("s11-mc-T2", dec1(mc_T2))
mc_ratio = mc_T2 / mc_T1
val.add("s11-mc-ratio", sig(mc_ratio, 4))
val.add("s11-mc-pct", sig(100 * (mc_ratio - 1), 2))
val.add("s11-mc-T1x2", dec1(2 * mc_T1))            # temperature that doubles the volume, K
val.add("s11-mc-th1x2", dec1(2 * mc_T1 - T0))      # the same in deg C
val.add("s11-T0-neg", dec(-T0, 2))                  # -273.15 (deg C of absolute zero)

# ---------------------------------------------------------------------------------------
# Figure data: nitrogen at 2, 4 and 6 bar (NIST reference equation of state)
# ---------------------------------------------------------------------------------------
n2_rows = species("N2", "low_pressure_isotherms")
FIG_P = (2.0, 4.0, 6.0)
for k, p in enumerate(FIG_P, start=1):
    val.add(f"s11-fig-p{k}", f"{p:.0f}")
fig_T = sorted({r["T"] for r in n2_rows})
fig_V = {p: np.array([1 / r["rho"] for r in sorted(n2_rows, key=lambda r: r["T"]) if r["p"] == p])
         for p in FIG_P}
fig_th = np.array(fig_T) - T0
fits = {p: np.polyfit(fig_th, fig_V[p], 1) for p in FIG_P}   # slope, intercept (L mol-1)
theta_zero = {p: -fits[p][1] / fits[p][0] for p in FIG_P}    # extrapolated zero, deg C
for p in FIG_P:
    val.add(f"s11-fit-{p:.0f}", "-" + sig(-theta_zero[p], 3))  # signed, deg C
# a second gas for the same claim: argon at 2 bar, same temperatures (editor, P9)
ar_2 = sorted((r for r in species("Ar", "low_pressure_isotherms") if r["p"] == 2.0),
              key=lambda r: r["T"])
ar_fit = np.polyfit(np.array([r["T"] for r in ar_2]) - T0, [1 / r["rho"] for r in ar_2], 1)
val.add("s11-fit-ar-2", "-" + sig(ar_fit[1] / ar_fit[0], 3))    # signed, deg C
val.add("s11-fig-thmin", dec(fig_th[0], 0))      # signed: -123 deg C
val.add("s11-fig-thmax", dec(fig_th[-1], 0))
val.add("s11-fig-Tmin", dec(fig_T[0], 0))
val.add("s11-fig-Tmax", dec(fig_T[-1], 0))

# Limiting law: nitrogen at 300 K and 1 bar, molar volume against RT/p
n2_300 = species("N2", "isotherm_300K")
row_1bar = next(r for r in n2_300 if r["p"] == 1.0)
Vm_real = 1 / row_1bar["rho"]
Vm_id = R * 300.0 / BAR / LITRE
val.add("s11-lim-T", "300")
val.add("s11-lim-p", "1")
val.add("s11-lim-pct", sig(100 * abs(Vm_real - Vm_id) / Vm_id, 1))

# ---------------------------------------------------------------------------------------
# Gas constant and units
# ---------------------------------------------------------------------------------------
val.add("s11-R-full", f"{R:.9f}")                   # 8.314462618 (exact value truncated)
val.add("s11-R", sig(R, 5))                         # 8.3145
val.add("s11-R-lbar", sig(R_LBAR, 5))               # 0.083145
val.add("s11-R-lbar-full", f"{R_LBAR:.11f}")        # 0.08314462618
val.add("s11-R-latm", sig(R / (ATM * LITRE), 5))    # 0.082057 L atm K-1 mol-1 (OS note 4)
val.add("s11-lbar-j", f"{BAR * LITRE:.0f}")         # 100
val.add("s11-litre-exp", f"{math.log10(LITRE):.0f}")  # -3: a liter is 10^-3 m3

# Quick example: molar volume at 273.15 K and at 298.15 K, 1 bar (exact)
qe_T1, qe_T2 = T0, 298.15
val.add("s11-qe-T1", dec(qe_T1, 2))
val.add("s11-qe-T2", dec(qe_T2, 2))
val.add("s11-qe-p", "1")                            # 1 bar, exact
val.add("s11-qe-V1", sig(R_LBAR * qe_T1, 5))       # same figures as RT (division by exact 1 bar)
val.add("s11-qe-V2", sig(R_LBAR * qe_T2, 5))
val.add("s11-qe-RT1", sig(R_LBAR * qe_T1, 5))

# ---------------------------------------------------------------------------------------
# Worked example: which shielding gas? Argon at 300.0 K and 2.000 bar in a 1.000 L bulb
# ---------------------------------------------------------------------------------------
ar_row = next(r for r in species("Ar", "low_pressure_isotherms")
              if r["T"] == 300.0 and r["p"] == 2.0)
M_AR, M_HE = species("Ar", "molar_mass"), species("He", "molar_mass")
ex_T, ex_p, ex_V = 300.0, 2.000, 1.000
ex_m = float(sig(ar_row["rho"] * M_AR * ex_V, 4))   # g, the "measured" mass, 4 s.f.
# version 2 (PC-031, D24; fix editor after numbers flag N1): the example works with the value of R
# that Section 1.1 states, 0.083145 L bar K-1 mol-1 (as ch01_04.py does), and carries RT unrounded
# (24.9435, exact for that R) instead of feeding the five-figure printed RT back in (v1)
R_STATED = float(sig(R_LBAR, 5))                    # 0.083145
ex_RT = R_STATED * ex_T
ex_n = ex_p * ex_V / ex_RT
ex_M = ex_m / ex_n
val.add("s11-ex-T", "300.0")
val.add("s11-ex-p", "2.000")
val.add("s11-ex-V", "1.000")
val.add("s11-ex-m", sig(ex_m, 4))
val.add("s11-ex-RT", sig(ex_RT, 6))                 # L bar mol-1, 24.9435
assert abs(float(sig(ex_RT, 6)) - ex_RT) < 1e-9     # the printed RT is exact for the stated R
val.add("s11-ex-n", sig(ex_n, 5))                   # intermediate, 5 s.f.
val.add("s11-ex-M", sig(ex_M, 4))
val.add("s11-M-Ar", sig(M_AR, 4))
val.add("s11-M-CO2", sig(M_CO2, 4))
val.add("s11-M-He", sig(M_HE, 3))
val.add("s11-M-N2", sig(species("N2", "molar_mass"), 4))
val.add("s11-ex-dev", sig(100 * abs(ex_M - M_AR) / M_AR, 1))
# Your turn: nitrogen in a 10.0 L flask at 5.00 bar and 295 K
yt_V, yt_p, yt_T = 10.0, 5.00, 295.0
M_N2 = species("N2", "molar_mass")
yt_n = yt_p * yt_V / (R_LBAR * yt_T)
val.add("s11-yt-V", "10.0")
val.add("s11-yt-p", "5.00")
val.add("s11-yt-T", "295")
val.add("s11-yt-m", sig(yt_n * M_N2, 3))

# ---------------------------------------------------------------------------------------
# Mixtures
# ---------------------------------------------------------------------------------------
val.add("s11-he-ar-ratio", sig(M_AR / M_HE, 3))     # moles of He per mole of Ar at equal mass
air_rows = [("Nitrogen", Y_AIR["N2"], 4), ("Oxygen", Y_AIR["O2"], 4),
            ("Argon", Y_AIR["Ar"], 3), ("Carbon dioxide", Y_CO2_2025, 3)]
p_sea = ATM / BAR                                   # 1 atm in bar, exact
for name, y, n_sig in air_rows:
    key = {"Nitrogen": "n2", "Oxygen": "o2", "Argon": "ar", "Carbon dioxide": "co2"}[name]
    val.add(f"s11-air-y-{key}", sig(y, n_sig))
    val.add(f"s11-air-p-{key}", sig(float(sig(y, n_sig)) * p_sea, n_sig))  # from printed y
val.add("s11-air-M", sig(M_AIR, 6))
val.add("s11-air-no-pct", sig(100 * (Y_AIR["N2"] + Y_AIR["O2"]), 3))   # N2 + O2, percent
# Quick example: oxygen on the summit of Mt. Everest
ev_p_bar = P_EVEREST_TORR * TORR / BAR
y_o2 = Y_AIR["O2"]
ev_po2 = y_o2 * ev_p_bar
sea_po2 = y_o2 * p_sea
val.add("s11-ev-torr", f"{P_EVEREST_TORR:.1f}")
val.add("s11-ev-p", sig(ev_p_bar, 4))
val.add("s11-ev-yo2", sig(y_o2, 4))
val.add("s11-ev-po2", sig(ev_po2, 4))
val.add("s11-sea-po2", sig(sea_po2, 4))
val.add("s11-ev-pct", sig(100 * ev_po2 / sea_po2, 2))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 pressure units: 745 Torr and 3.40 atm in bar
e1_torr, e1_atm = 745.0, 3.40
val.add("s11-e1-torr", "745")
val.add("s11-e1-atm", "3.40")
val.add("s11-e1-torr-bar", sig(e1_torr * TORR / BAR, 3))
val.add("s11-e1-atm-bar", sig(e1_atm * ATM / BAR, 3))

# E2 math skill: rearranging; n of gas in 2.00 L at 1.50 bar and 350 K
e2_V, e2_p, e2_T = 2.00, 1.50, 350.0
val.add("s11-e2-V", "2.00")
val.add("s11-e2-p", "1.50")
val.add("s11-e2-T", "350")
val.add("s11-e2-RT", sig(R_LBAR * e2_T, 4))
val.add("s11-e2-n", sig(e2_p * e2_V / (R_LBAR * e2_T), 3))

# E3 sealed rigid can: 25.0 C -> 50.0 C, pressure ratio
e3_th1, e3_th2 = 25.0, 50.0
e3_T1, e3_T2 = e3_th1 + T0, e3_th2 + T0
val.add("s11-e3-th1", "25.0")
val.add("s11-e3-th2", "50.0")
val.add("s11-e3-T1", dec1(e3_T1))                  # tenths, like the inputs (N3)
val.add("s11-e3-T2", dec1(e3_T2))
val.add("s11-e3-ratio", sig(e3_T2 / e3_T1, 4))
val.add("s11-e3-pct", sig(100 * (e3_T2 / e3_T1 - 1), 2))

# E4 breath-hold diver, Boyle's law
e4_V, e4_pi, e4_pf = 6.00, 1.01, 3.03
val.add("s11-e4-V", "6.00")
val.add("s11-e4-pi", "1.01")
val.add("s11-e4-pf", "3.03")
val.add("s11-e4-Vf", sig(e4_V * e4_pi / e4_pf, 3))

# E5 mass of air in a room 5.00 m x 4.00 m x 2.50 m at 293 K and 1.01 bar
e5_dims, e5_T, e5_p = (5.00, 4.00, 2.50), 293.0, 1.01
e5_V_m3 = e5_dims[0] * e5_dims[1] * e5_dims[2]
e5_V_L = e5_V_m3 / LITRE
e5_n = e5_p * e5_V_L / (R_LBAR * e5_T)
val.add("s11-e5-a", "5.00")
val.add("s11-e5-b", "4.00")
val.add("s11-e5-c", "2.50")
val.add("s11-e5-T", "293")
val.add("s11-e5-p", "1.01")
val.add("s11-e5-Vm3", sig(e5_V_m3, 3))
val.add("s11-e5-VL", group(e5_V_L))
val.add("s11-e5-n", sig(e5_n / 1000, 3))           # kmol
val.add("s11-e5-n4", sig(e5_n / 1000, 4))          # kmol, intermediate
val.add("s11-e5-nmol", str(int(round(e5_n))))     # the same in mol (2073; four digits ungrouped, D25), before kmol
val.add("s11-e5-RT", sig(R_LBAR * e5_T, 4))        # L bar mol-1
val.add("s11-e5-pV", group(float(sig(e5_p * e5_V_L, 3))))  # L bar (50,500)
val.add("s11-e5-m", sig(e5_n * M_AIR / 1000, 3))
val.add("s11-e5-M", sig(M_AIR, 4))

# E6 heliox for deep diving: 2.70 mol He, 0.300 mol O2, 12.0 bar
e6_nhe, e6_no2, e6_p = 2.70, 0.300, 12.0
e6_y = e6_no2 / (e6_nhe + e6_no2)
val.add("s11-e6-nhe", "2.70")
val.add("s11-e6-no2", "0.300")
val.add("s11-e6-p", "12.0")
val.add("s11-e6-n", sig(e6_nhe + e6_no2, 3))
val.add("s11-e6-yo2", sig(e6_y, 3))
val.add("s11-e6-yhe", sig(1 - e6_y, 3))
val.add("s11-e6-po2", sig(e6_y * e6_p, 3))
val.add("s11-e6-phe", sig((1 - e6_y) * e6_p, 3))

# P1 weather balloon: 4.00 m3 helium at 1.01 bar and 288 K, rises to 0.250 bar and 225 K
p1_V, p1_p, p1_T, p1_pf, p1_Tf = 4.00, 1.01, 288.0, 0.250, 225.0
p1_n = p1_p * BAR * p1_V / (R * p1_T)
val.add("s11-p1-V", "4.00")
val.add("s11-p1-p", "1.01")
val.add("s11-p1-T", "288")
val.add("s11-p1-pf", "0.250")
val.add("s11-p1-Tf", "225")
val.add("s11-p1-pPa", sig(p1_p, 3))                # mantissa of p in Pa (times 10^5)
val.add("s11-p1-pPa-exp", f"{math.log10(BAR):.0f}")
val.add("s11-p1-pV", sig(p1_p * p1_V, 3))           # mantissa of pV in J (times 10^5)
val.add("s11-p1-n", sig(p1_n, 3))
val.add("s11-p1-n4", sig(p1_n, 4))                  # intermediate
val.add("s11-M-He4", sig(M_HE, 4))
val.add("s11-p1-RT", sig(R * p1_T, 4))              # J mol-1
val.add("s11-p1-m", sig(p1_n * M_HE, 3))
val.add("s11-p1-pratio", sig(p1_p / p1_pf, 3))
val.add("s11-p1-Tratio", sig(p1_Tf / p1_T, 3))
val.add("s11-p1-Vf", sig(p1_V * (p1_p / p1_pf) * (p1_Tf / p1_T), 3))

# P2 methane burned in a rigid 10.0 L vessel at 500 K
p2_V, p2_T = 10.0, 500.0
p2_n0 = {"ch4": 0.100, "o2": 0.300}
p2_n1 = {"o2": 0.100, "co2": 0.100, "h2o": 0.200}   # CH4 + 2 O2 -> CO2 + 2 H2O, complete
p2_RT_V = R_LBAR * p2_T / p2_V                     # bar per mol
val.add("s11-p2-V", "10.0")
val.add("s11-p2-T", "500")
val.add("s11-p2-nch4", "0.100")
val.add("s11-p2-no2", "0.300")
val.add("s11-p2-RTV", sig(p2_RT_V, 4))
for k, nn in p2_n0.items():                         # 4 figures, so they add up to the total (N4)
    val.add(f"s11-p2-a-{k}", sig(nn * p2_RT_V, 4))
val.add("s11-p2-a-tot", sig(sum(p2_n0.values()) * p2_RT_V, 3))
val.add("s11-p2-a-ntot", sig(sum(p2_n0.values()), 3))
for k, nn in p2_n1.items():
    val.add(f"s11-p2-b-n{k}", sig(nn, 3))
    val.add(f"s11-p2-b-{k}", sig(nn * p2_RT_V, 3))
val.add("s11-p2-b-ntot", sig(sum(p2_n1.values()), 3))
val.add("s11-p2-b-tot", sig(sum(p2_n1.values()) * p2_RT_V, 3))
val.add("s11-p2-b-yh2o", sig(p2_n1["h2o"] / sum(p2_n1.values()), 3))
assert abs(sum(p2_n0.values()) - sum(p2_n1.values())) < 1e-12

# ---------------------------------------------------------------------------------------
# Figure: molar volume of nitrogen against Celsius temperature at 2, 4 and 6 bar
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
XMIN, XMAX, YMAX = -300.0, 560.0, 32.0
styles = {2.0: (GARNET, "-", "o"), 4.0: (BLUE, (0, (5, 2)), "s"),
          6.0: (DGOLD, (0, (6, 2, 1.5, 2)), "^")}
fig, ax = plt.subplots(figsize=(3.25, 2.55))
ax.axvline(-T0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))     # reference line, dotted (B2)
for p in FIG_P:
    color, ls, marker = styles[p]
    slope, icpt = fits[p]
    th_line = np.array([theta_zero[p], fig_th[-1] + 15])
    ax.plot(th_line, icpt + slope * th_line, color=color, lw=1.3, ls=ls)
    ax.plot(fig_th, fig_V[p], marker, color=color, ms=3.4, mfc="white", mew=1.0, zorder=5)
    ax.text(fig_th[-1] + 32, icpt + slope * (fig_th[-1] + 15), f"{p:.0f} bar", color=color,
            fontsize=8, ha="left", va="center")
ax.text(-T0 + 12, 29.5, f"−{T0:.2f} °C\n(0 K)", fontsize=8, ha="left", va="top", color=SLATE)
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(-0.5, YMAX)
ax.set_xticks([-300, -200, -100, 0, 100, 200, 300, 400, 500])
ax.set_xticklabels(["−300", "−200", "−100", "0", "100", "200", "300", "400", "500"])
ax.set_xlabel(r"Celsius temperature, $\theta$/°C")
ax.set_ylabel(r"Molar volume, $V_\mathrm{m}$/(L mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch01_01_charles." + ext))
if os.environ.get("OPCHEM_PNG"):                   # optional preview for checking the layout
    fig.savefig(os.environ["OPCHEM_PNG"], dpi=300)

with open(os.path.join(FIG, "ch01_01_charles.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Celsius temperature/°C", "Molar volume at 2 bar/(L mol−1)",
                "Molar volume at 4 bar/(L mol−1)", "Molar volume at 6 bar/(L mol−1)"])
    for i, T in enumerate(fig_T):
        w.writerow([f"{T:.0f}", f"{T - T0:.2f}"] + [f"{fig_V[p][i]:.4f}" for p in FIG_P])

P_TXT = [f"{p:.0f}" for p in FIG_P]                # figure pressures, from FIG_P (N9)
val.add("s11-fig-alt", (
    f"Graph of the molar volume of nitrogen against Celsius temperature at {P_TXT[0]}, "
    f"{P_TXT[1]}, and {P_TXT[2]} bar: "
    f"three straight lines that reach zero volume near −{T0:.2f} °C."))
val.add("s11-fig-long", (
    f"The horizontal axis shows Celsius temperature from −{-XMIN:.0f} to {XMAX:.0f} °C, the "
    f"vertical axis molar volume from 0 to {YMAX:.0f} L per mole. A dotted vertical line marks "
    f"−{T0:.2f} °C, which is 0 K. Points give the molar volume of nitrogen at "
    f"{len(fig_T)} temperatures from −{-fig_th[0]:.0f} to {fig_th[-1]:.0f} °C, at {P_TXT[0]} bar "
    f"(circles, solid line), {P_TXT[1]} bar (squares, dashed line), and {P_TXT[2]} bar "
    f"(triangles, dash-dot line). "
    f"At {fig_th[-1]:.0f} °C the molar volumes are {sig(fig_V[FIG_P[0]][-1], 3)}, "
    f"{sig(fig_V[FIG_P[1]][-1], 3)}, and {sig(fig_V[FIG_P[2]][-1], 3)} L per mole. The points at each "
    f"pressure lie on a straight line, and the higher the pressure, the less steep the line. "
    f"Extended to zero volume, the three lines meet the temperature axis at "
    f"−{sig(-theta_zero[FIG_P[0]], 3)}, −{sig(-theta_zero[FIG_P[1]], 3)}, and "
    f"−{sig(-theta_zero[FIG_P[2]], 3)} °C, all close to the dotted line."))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("lead V", lead_V, "ratio", M_CO2 / M_H2)
print("fits", {p: round(theta_zero[p], 2) for p in FIG_P})
print("limit dev %", 100 * (Vm_real - Vm_id) / Vm_id)
print("ex m", ex_m, "n", ex_n, "M", ex_M)
print("everest p bar", ev_p_bar, "pO2", ev_po2, "sea", sea_po2)
print("e5 n", e5_n, "m kg", e5_n * M_AIR / 1000, "p1 n", p1_n, "Vf", p1_V * (p1_p / p1_pf) * (p1_Tf / p1_T))
