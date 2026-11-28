"""Section 6.2 When two phases coexist: every number, both figures and their data.

Writes compute/out/ch06_02.tex (values for the text, boxes, exercises, solutions, alt text and
long descriptions) and figures/ch06_02_mu_t.{pdf,svg,csv}, figures/ch06_02_lowp.{pdf,svg,csv}.

Registry values used (registry/data.json): the gas constant (k_B N_A); standards atm, p_standard,
g_n; water: molar_mass, S_298_l, liquid_states_1bar (entropy and density of the liquid at
273.16 K and 1 atm, and at 298.15 K, 1 bar, the anchor of the WebBook entropy scale),
saturation_states_vs (liquid and vapor at the triple point and at the normal boiling point),
ice_R10_check_values and ice_R10_density_gibbs (entropy, heat capacity and density of ice Ih at
the triple point and at 1 atm), ice_enthalpy_triple_point and saturation_enthalpies (enthalpy of
fusion), cp_liquid_triple_point, janaf_table_gas (ideal-gas heat capacity of the vapor), p_triple,
sublimation_curve_iapws (check of the low-pressure figure); standards.T_triple_water; benzene:
saturation_1atm_vs, liquid_states_1bar, S_298_l, dHfus; carbon dioxide: T_triple, p_triple,
saturation_at_triple_point, T_sublimation_1atm; carbon: graphite and diamond (S_298_s,
S_298_s_diamond, dHf_298_s_diamond).

Absolute molar entropies: the WebBook (IAPWS-95) entropies have the saturated liquid at the triple
point as zero; adding S_298_l - s(298.15 K, 1 bar) puts them on the third-law scale (registry
derive notes). Ice entropies (IAPWS R10-06) use the same reference state.

Model for the figures: each phase has a constant heat capacity, so that
  S_m(T) = S_m(T0) + C_p ln(T/T0)
  mu(T)  = mu(T0) - S_m(T0) (T - T0) - C_p [T ln(T/T0) - (T - T0)],
anchored so that the curves cross at the measured transition temperatures. The liquid's heat
capacity is the constant that reproduces its measured entropies at the melting and boiling
points; ice uses its value at the melting point; the vapor is an ideal gas with the JANAF heat
capacity. Pressure: d mu = V_m dp for solid and liquid (V_m constant), RT ln(p2/p1) for the gas.

Chosen inputs (not registry data; written once here and passed to the text through \\val):
the 10.0 K and 25.0 K temperature steps, 100 bar, a doubled pressure, 100 Pa, 5.00 K, 15.0 K,
250 bar in a laboratory press, -10.0 degC, -20.0 degC and the 5 percent criterion of the exercises.
"""
import csv
import math
import os
import sys
from decimal import Decimal

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                                   # J K-1 mol-1
ATM = DATA["standards"]["atm"]["value"]              # Pa
P_STD = DATA["standards"]["p_standard"]["value"]     # Pa (1 bar)
G_N = DATA["standards"]["g_n"]["value"]              # m s-2
T_TP = DATA["standards"]["T_triple_water"]["value"]  # K
T0C = DATA["standards"]["T_celsius_zero"]["value"]   # K

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"
GOLDB = "#E7DCC4"                                    # gold tint, a figure fill (spec §3)
LS_LIQ, LS_ICE, LS_VAP = "-", (0, (5, 2)), (0, (6, 2, 1.5, 2))


def D(s):
    """A printed value as an exact decimal, for arithmetic on printed numbers."""
    return Decimal(s)


def dec(x, d):
    return f"{x:.{d}f}"


def kelvin(tc):
    """Celsius temperature (printed Decimal) to kelvin with the input's decimal places, half up."""
    from decimal import ROUND_HALF_UP
    k = tc + Decimal(repr(T0C))
    return str(k.quantize(Decimal(1).scaleb(tc.as_tuple().exponent), rounding=ROUND_HALF_UP))


def num(x, d):
    """x with d decimals and a true minus sign (for alt text and long descriptions)."""
    return dec(x, d).replace("-", "−")


def mu_line(T, T0, mu0, S0, cp):
    """Chemical potential (J mol-1) at T for a phase with constant heat capacity cp."""
    T = np.asarray(T, dtype=float)
    return mu0 - S0 * (T - T0) - cp * (T * np.log(T / T0) - (T - T0))


def bisect(f, a, b, tol=1e-9):
    fa = f(a)
    for _ in range(200):
        m = 0.5 * (a + b)
        fm = f(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
        if b - a < tol:
            break
    return 0.5 * (a + b)


# ---------------------------------------------------------------------------------------------
# Water: entropies, heat capacities, volumes
# ---------------------------------------------------------------------------------------------
M_W = species("H2O", "molar_mass") / 1000.0                     # kg mol-1
liq = species("H2O", "liquid_states_1bar")
liq_298 = [r for r in liq if abs(r["T"] - 298.15) < 1e-6][0]
liq_fus = [r for r in liq if abs(r["T"] - 273.16) < 1e-6][0]     # 273.16 K, 1 atm
OFF = species("H2O", "S_298_l") - liq_298["s"]                   # WebBook scale -> third law
sat = species("H2O", "saturation_states_vs")
sat_tp = [r for r in sat if abs(r["T"] - 273.16) < 1e-6][0]
sat_b = [r for r in sat if abs(r["p"] - ATM / 1e5) < 1e-9][0]
ice_s = species("H2O", "ice_R10_check_values")
ice_r = species("H2O", "ice_R10_density_gibbs")
ice_s_atm = [r for r in ice_s if abs(r["p"] - ATM) < 1e-6][0]
ice_s_tp = [r for r in ice_s if abs(r["p"] - 611.657) < 1e-6][0]
ice_r_atm = [r for r in ice_r if abs(r["p"] - ATM) < 1e-6][0]
ice_r_tp = [r for r in ice_r if abs(r["p"] - 611.657) < 1e-6][0]

T_FUS = ice_s_atm["T"]                       # 273.152519 K, normal melting point (IAPWS)
T_B = sat_b["T"]                             # 373.1243 K, normal boiling point
P_TP = species("H2O", "p_triple")            # Pa
assert abs(ice_s_tp["T"] - T_TP) < 1e-9

S_S_FUS = OFF + ice_s_atm["s"] * M_W         # ice at T_FUS, 1 atm
S_L_273 = OFF + liq_fus["s"]                 # liquid at 273.16 K, 1 atm
S_L_B = OFF + sat_b["s_liquid"]              # liquid at T_B
S_G_B = OFF + sat_b["s_vapor"]               # vapor at T_B, 1 atm
S_S_TP = OFF + ice_s_tp["s"] * M_W           # triple point
S_L_TP = OFF + sat_tp["s_liquid"]
S_G_TP = OFF + sat_tp["s_vapor"]             # vapor at p_TP
CP_S = ice_s_atm["cp"] * M_W                 # ice at its melting point
CP_L = (S_L_B - S_L_273) / math.log(T_B / 273.16)   # constant C_p reproducing both entropies
jan = species("H2O", "janaf_table_gas")
j0, j1 = jan[0], jan[2]                      # 298.15 K and 400 K rows
assert abs(j0["T"] - 298.15) < 1e-9 and abs(j1["T"] - 400.0) < 1e-9
CP_G_B = j0["Cp"] + (j1["Cp"] - j0["Cp"]) * (T_B - j0["T"]) / (j1["T"] - j0["T"])
CP_G_LO = j0["Cp"]                           # vapor near 273 K: lowest JANAF row (298.15 K)
assert abs(CP_L - 75.5) < 0.3                # measured 75.3-76.0 between 273 and 373 K
assert abs(S_S_FUS - 41.342) < 0.002 and abs(S_L_B - 86.879) < 0.002 and abs(S_G_B - 195.827) < 0.002

VM_S = M_W / ice_r_atm["rho"]                # m3 mol-1, ice at 1 atm
VM_L = 1e-3 / liq_fus["rho"]                 # liquid at 273.16 K, 1 atm
VM_S_TP = M_W / ice_r_tp["rho"]
VM_L_TP = 1e-3 / sat_tp["rho_liquid"]
VM_LB = 1e-3 / sat_b["rho_liquid"]           # liquid at the normal boiling point
VM_GB = 1e-3 / sat_b["rho_vapor"]            # vapor at the normal boiling point (real gas)

# Enthalpy of fusion at the triple point (Chapter 3 route) and the equal-mu check H = T S
DFUS_H_TP = (species("H2O", "saturation_enthalpies")[0]["h_liquid"] * 1e3
             - species("H2O", "ice_enthalpy_triple_point") * M_W)
DFUS_S_TP = S_L_TP - S_S_TP
assert abs(DFUS_H_TP - T_TP * DFUS_S_TP) < 0.5, (DFUS_H_TP, T_TP * DFUS_S_TP)
DFUS_S = S_L_273 - S_S_FUS                   # 1 atm
DVAP_S = S_G_B - S_L_B

# ---------------------------------------------------------------------------------------------
# Lines for Figure 1 (1 atm); zero = liquid water at T_FUS, 1 atm
# ---------------------------------------------------------------------------------------------
mu_l0 = -float(mu_line(T_FUS, 273.16, 0.0, S_L_273, CP_L))      # makes mu_l(T_FUS) = 0


def mu_l(T):
    return mu_line(T, 273.16, mu_l0, S_L_273, CP_L)


def mu_s(T):
    return mu_line(T, T_FUS, 0.0, S_S_FUS, CP_S)


MU_L_B = float(mu_l(T_B))


def mu_g(T):
    return mu_line(T, T_B, MU_L_B, S_G_B, CP_G_B)


assert abs(float(mu_l(T_FUS))) < 1e-9
# checks against the vapor pressure: mu_g(1 atm) - mu_l = RT ln(1 atm/p*) for an ideal vapor
for row in species("H2O", "saturation_enthalpies")[:2]:
    T, pstar = row["T"], row["p"] * 1e5
    model = float(mu_g(T) - mu_l(T))
    ideal = R * T * math.log(ATM / pstar)
    assert abs(model - ideal) < 0.03 * ideal, (T, model, ideal)

# ---------------------------------------------------------------------------------------------
# Lines for Figure 2 (100 Pa); zero = liquid water at the triple point
# ---------------------------------------------------------------------------------------------
P_LOW = 100.0                                 # Pa, chosen (below the triple-point pressure)


def mu_s_p(T, p):
    return mu_line(T, T_TP, 0.0, S_S_TP, CP_S) + VM_S_TP * (p - P_TP)


def mu_l_p(T, p):
    return mu_line(T, T_TP, 0.0, S_L_TP, CP_L) + VM_L_TP * (p - P_TP)


def mu_g_p(T, p):
    return mu_line(T, T_TP, 0.0, S_G_TP, CP_G_LO) + R * T * np.log(p / P_TP)


S_G_TP_LOW = S_G_TP + R * math.log(P_TP / P_LOW)   # vapor entropy at T_TP and P_LOW
T_SUB_LOW = bisect(lambda T: float(mu_g_p(T, P_LOW) - mu_s_p(T, P_LOW)), 230.0, 273.0)
T_LV_LOW = bisect(lambda T: float(mu_g_p(T, P_LOW) - mu_l_p(T, P_LOW)), 230.0, 273.0)
T_SL_LOW = bisect(lambda T: float(mu_l_p(T, P_LOW) - mu_s_p(T, P_LOW)), 260.0, 280.0)


def p_sub_iapws(T):
    s = species("H2O", "sublimation_curve_iapws")[0]
    th = T / s["T_star"]
    return s["p_star"] * math.exp((s["a1"] * th ** s["b1"] + s["a2"] * th ** s["b2"]
                                   + s["a3"] * th ** s["b3"]) / th)


T_SUB_IAPWS = bisect(lambda T: p_sub_iapws(T) - P_LOW, 200.0, 273.16)
assert abs(T_SUB_LOW - T_SUB_IAPWS) < 0.3, (T_SUB_LOW, T_SUB_IAPWS)
assert T_LV_LOW < T_SUB_LOW < T_SL_LOW
assert float(mu_g_p(T_SL_LOW, P_LOW) - mu_l_p(T_SL_LOW, P_LOW)) < -3000

val = Values("ch06_02")
val.add("s62-atm", f"{ATM / 101325:.0f}")
val.add("s62-Tfus", dec(T_FUS, 2))
val.add("s62-Tb", dec(T_B, 2))
val.add("s62-window", dec(float(D(dec(T_B, 2)) - D(dec(T_FUS, 2))), 2))   # 99.97 K
val.add("s62-Ttp", dec(T_TP, 2))
val.add("s62-ptp", sig(P_TP, 6))                     # 611.657 Pa, as 6.1 prints it (C3)
val.add("s62-ptp-r", sig(P_TP, 3))                   # 612 Pa in running prose (D24)
val.add("s62-R", sig(R, 4))
val.add("s62-Tstd", "298.15")                         # exact standard temperature
val.add("s62-pstd", f"{P_STD / 1e5:.0f}")             # 1 bar

# ---------------------------------------------------------------------------------------------
# Equal chemical potentials but unequal enthalpies (melting point, 1 atm)
# ---------------------------------------------------------------------------------------------
# fusion data printed as Section 4.2 prints them, 6.007 kJ mol-1 and 21.99 J K-1 mol-1
# (enthalpy at the triple point, entropy = enthalpy / normal melting point; chapter editor, C7)
s_fus = sig(DFUS_H_TP / T_FUS, 4)                        # 21.99
assert abs(float(s_fus) - DFUS_S) < 0.02                 # agrees with the entropy route
dfusH = T_FUS * DFUS_S                                   # equal mu: H difference = T S difference
assert abs(dfusH - DFUS_H_TP) < 2.0                      # agrees with the calorimetric route
h_fus = sig(DFUS_H_TP / 1e3, 4)                          # 6.007 kJ mol-1 (enthalpy route)
ts_fus = sig(float(D(dec(T_FUS, 2)) * D(s_fus)) / 1e3, 4)
assert h_fus == ts_fus, (h_fus, ts_fus)
val.add("s62-dfusS", s_fus)
val.add("s62-dfusH", h_fus)
val.add("s62-TdfusS", ts_fus)

# Entropies printed to one decimal: differences of printed values equal the printed differences
for key, x in (("Ss", S_S_FUS), ("Sl", S_L_273), ("Slb", S_L_B), ("Sgb", S_G_B)):
    val.add(f"s62-{key}", dec(x, 1))
assert dec(float(D(dec(S_L_273, 1)) - D(dec(S_S_FUS, 1))), 1) == dec(DFUS_S, 1)
s_vap = dec(DVAP_S, 1)
assert dec(float(D(dec(S_G_B, 1)) - D(dec(S_L_B, 1))), 1) == s_vap
val.add("s62-dvapS", s_vap)
val.add("s62-vapfus", sig(DVAP_S / DFUS_S, 1))           # about 5

# Per-kelvin slopes in words: liquid falls by S_l per K
# Temperature against pressure: 1 K of warming vs compression of the liquid
vl_cm3 = dec(VM_L * 1e6, 2)                              # 18.02
dmu_1bar = float(D(vl_cm3) * D("0.1"))                   # J mol-1 per bar (cm3 x bar = 0.1 J)
val.add("s62-Vl", vl_cm3)
val.add("s62-Vs", dec(VM_S * 1e6, 2))                    # 19.65
val.add("s62-dmu1bar", dec(dmu_1bar, 2))                 # 1.80
val.add("s62-bar-per-K", sig(float(D(dec(S_L_273, 1))) / float(D(dec(dmu_1bar, 2))), 2))

# ---------------------------------------------------------------------------------------------
# Worked example: cooling ice and water 10.0 K below the normal melting point
# ---------------------------------------------------------------------------------------------
ex_dT = D("10.0")
ex_s = D(dec(S_S_FUS, 1)) * ex_dT
ex_l = D(dec(S_L_273, 1)) * ex_dT
ex_gap = ex_l - ex_s
assert sig(float(ex_gap), 3) == sig(float(D(s_fus) * ex_dT), 3)
ex_T = T_FUS - 10.0
ex_RT = R * ex_T
val.add("s62-ex-dT", "10.0")
val.add("s62-ex-dmus", sig(float(ex_s), 3))
val.add("s62-ex-dmul", sig(float(ex_l), 3))
val.add("s62-ex-gap", sig(float(ex_gap), 3))
val.add("s62-ex-RT", sig(ex_RT / 1e3, 3))
val.add("s62-ex-ratio", sig(float(ex_gap) / float(D(sig(ex_RT / 1e3, 3)) * 1000), 2))
ex_ratio_p = sig(float(ex_gap) / float(D(sig(ex_RT / 1e3, 3)) * 1000), 2)   # printed, 0.10
ex_fac = sig(math.exp(float(D(ex_ratio_p))), 3)                             # e^0.10 = 1.11
val.add("s62-ex-fac", ex_fac)
val.add("s62-ex-pct", f"{100 * (float(D(ex_fac)) - 1):.0f}")
# the same gap from the curved lines of the figure
ex_curve = float(mu_l(ex_T) - mu_s(ex_T))
val.add("s62-ex-curve", sig(ex_curve, 3))
assert abs(ex_curve - float(ex_gap)) < 0.05 * float(ex_gap)

# Your turn: benzene 10.0 K above its normal boiling point (1 atm)
bz = species("C6H6", "saturation_1atm_vs")[0]
bz298 = [r for r in species("C6H6", "liquid_states_1bar") if abs(r["T"] - 298.15) < 1e-6][0]
BZ_OFF = species("C6H6", "S_298_l") - bz298["s"]
BZ_SL, BZ_SG = BZ_OFF + bz["s_liquid"], BZ_OFF + bz["s_vapor"]
assert abs(BZ_SL - 197.276) < 0.002 and abs(BZ_SG - 284.340) < 0.002
val.add("s62-bz-Tb", dec(bz["T"], 2))
val.add("s62-bz-Sl", dec(BZ_SL, 1))
val.add("s62-bz-Sg", dec(BZ_SG, 1))
yt_l = D(dec(BZ_SL, 1)) * ex_dT / 1000
yt_g = D(dec(BZ_SG, 1)) * ex_dT / 1000
yt_l_p, yt_g_p = dec(float(yt_l), 2), dec(float(yt_g), 2)
val.add("s62-yt-dmul", yt_l_p)
val.add("s62-yt-dmug", yt_g_p)
val.add("s62-yt-gap", dec(float(D(yt_g_p) - D(yt_l_p)), 2))

# Misconception: 10.0 K above the melting point the liquid lies below ice by the same gap
val.add("s62-mc-gap", sig(float(ex_gap), 3))

# ---------------------------------------------------------------------------------------------
# Pressure: quick example (100 bar on ice and water at the normal melting point)
# ---------------------------------------------------------------------------------------------
qe_dp_bar = D("100")
vs_cm3 = dec(VM_S * 1e6, 2)
qe_s = D(vs_cm3) * qe_dp_bar * D("0.1")                  # cm3 mol-1 x bar = 0.1 J mol-1
qe_l = D(vl_cm3) * qe_dp_bar * D("0.1")
val.add("s62-qe-dp", "100")
val.add("s62-qe-dmus", dec(float(qe_s), 1))
val.add("s62-qe-dmul", dec(float(qe_l), 1))
val.add("s62-qe-gap", dec(float(qe_s - qe_l), 1))
val.add("s62-dfusV", dec(float(D(vl_cm3) - D(vs_cm3)), 2))  # negative: liquid smaller

# Boiling point: liquid and vapor volumes, doubling the pressure
vlb = dec(VM_LB * 1e6, 2)                                # 18.80 cm3 mol-1
vgb = dec(VM_GB * 1e3, 2)                                # 30.14 L mol-1
val.add("s62-Vlb", vlb)
val.add("s62-Vgb", vgb)
val.add("s62-vratio", f"{int(sig(float(D(vgb) * 1000 / D(vlb)), 2))}")   # 1600 (four digits ungrouped, D25)
dbl_g = R * T_B * math.log(2.0)
val.add("s62-dbl-g", sig(dbl_g / 1e3, 3))
val.add("s62-atm-bar", f"{ATM / 1e5:.5f}")
dbl_l = float(D(vlb) * D(f"{ATM / 1e5:.5f}") * D("0.1"))
val.add("s62-dbl-l", sig(dbl_l, 3))

# Low pressure: 100 Pa
val.add("s62-plow", f"{P_LOW:.0f}")
low_dg = R * T_TP * math.log(P_TP / P_LOW)
val.add("s62-low-dg", sig(low_dg / 1e3, 3))
low_ds = VM_S_TP * (P_TP - P_LOW)
val.add("s62-low-ds", sig(low_ds, 1))                    # about 0.01 J mol-1
val.add("s62-Tsub-low", sig(T_SUB_LOW, 3))
val.add("s62-Tlv-low", sig(T_LV_LOW, 3))

# ---------------------------------------------------------------------------------------------
# Close to a transition: straight lines against the curves, 25.0 K below the melting point
# ---------------------------------------------------------------------------------------------
c_dT = 25.0
c_lin = DFUS_S * c_dT
c_cur = float(mu_l(T_FUS - c_dT) - mu_s(T_FUS - c_dT))
val.add("s62-c-dT", "25.0")
val.add("s62-c-lin", sig(c_lin, 3))
val.add("s62-c-cur", sig(c_cur, 3))
val.add("s62-c-pct", sig(100 * (c_lin / c_cur - 1), 1))
# superheating vs supercooling, per kelvin
val.add("s62-per-K-fus", s_fus)
val.add("s62-per-K-vap", s_vap)

# Diamond against graphite at 298.15 K, 1 bar
dG_dia = (species("C", "dHf_298_s_diamond") * 1e3
          - 298.15 * (species("C", "S_298_s_diamond") - species("C", "S_298_s")))
assert abs(dG_dia - 2900) < 10
val.add("s62-dia-dG", sig(dG_dia / 1e3, 2))                # as Section 5.3 prints it (2.9)

# ---------------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------------
# E1: liquid water and water vapor (standard states, 298.15 K) warmed by 5.00 K
S_L298, S_G298 = species("H2O", "S_298_l"), species("H2O", "S_298_g")
e1_dT = D("5.00")
e1_l = D(f"{S_L298:.1f}") * e1_dT                         # one decimal, as Section 4.4 prints them
e1_g = D(f"{S_G298:.1f}") * e1_dT
val.add("s62-e1-dT", "5.00")
val.add("s62-e1-Sl", f"{S_L298:.1f}")
val.add("s62-e1-Sg", f"{S_G298:.1f}")
e1_lp, e1_gp = sig(float(e1_l), 3), sig(float(e1_g), 3)
val.add("s62-e1-dmul", e1_lp)
val.add("s62-e1-dmug", e1_gp)
val.add("s62-e1-close", sig(float(D(e1_gp) - D(e1_lp)), 3))

# E2: supercooled by 15.0 K (freezing) and superheated by 15.0 K (boiling), water at 1 atm
e2_dT = D("15.0")
e2_f = D(s_fus) * e2_dT
e2_v = D(s_vap) * e2_dT
val.add("s62-e2-dT", "15.0")
val.add("s62-e2-fus", sig(float(e2_f), 3))
val.add("s62-e2-vap", sig(float(e2_v) / 1000, 4))    # 1.634, so the ratio checks (flag N3)
val.add("s62-e2-ratio", sig(float(e2_v) / float(e2_f), 2))      # unrounded gaps (PC-031, D24)

# E3: ice and water squeezed in a laboratory press by a chosen 250 bar (the ice column under a
# glacier is Section 6.3's; chapter editor, flag C11)
e3_pbar = "250"
val.add("s62-e3-pbar", e3_pbar)
e3_s = D(vs_cm3) * D(e3_pbar) * D("0.1")
e3_l = D(vl_cm3) * D(e3_pbar) * D("0.1")
e3_sp, e3_lp = sig(float(e3_s), 4), sig(float(e3_l), 4)      # 491.3, 450.5: the gap needs the digits (D24)
val.add("s62-e3-dmus", e3_sp)
val.add("s62-e3-dmul", e3_lp)
val.add("s62-e3-gap", f"{float(e3_s - e3_l):.1f}")                 # unrounded gains, 40.75 -> 40.8 (PC-031, D24)

# E4: water vapor at 100 Pa against ice (vapor pressure of ice, IAPWS) at -10.0 degC;
# liquid-solid gap there
e4_tc = D("-10.0")
e4_T = float(e4_tc) + T0C                                 # 263.15 K -> printed 263.2 K
e4_Tp = kelvin(e4_tc)
e4_psub = sig(p_sub_iapws(e4_T), 3)                       # 260 Pa
e4_ln = math.log(P_LOW / float(D(e4_psub)))
e4_dg = float(D(sig(R, 4))) * float(D(e4_Tp)) * float(D(dec(e4_ln, 3)))
assert abs(e4_dg - R * e4_T * math.log(P_LOW / p_sub_iapws(e4_T))) < 0.01 * abs(e4_dg)
assert e4_dg < 0                                          # vapor below ice: the ice sublimes
assert e4_T > T_SUB_LOW                                   # consistent with Figure 2
val.add("s62-e4-tc", "10.0")
val.add("s62-e4-tcs", str(e4_tc))                       # -10.0 (degC)
val.add("s62-e4-T", e4_Tp)
val.add("s62-e4-psub", e4_psub)
val.add("s62-e4-ln", dec(abs(e4_ln), 3))
val.add("s62-e4-dg", sig(abs(e4_dg) / 1e3, 3))
e4_gap = D(s_fus) * D("10.0")
val.add("s62-e4-gap", sig(float(e4_gap), 3))

# E5: benzene supercooled by 10.0 K: Delta S (T_trs - T) against Delta H - T Delta S
bz_H = species("C6H6", "dHfus")                           # kJ mol-1
bz_Tm = DATA["species"]["C6H6"]["dHfus"]["T"]             # K, temperature listed with it
bz_Hp = dec(bz_H, 3)                                      # 9.866, as Section 4.2 prints it
e5_dHp = f"{float(D(bz_Hp) * 1000):.0f}"                  # 9866 J mol-1
bz_dSp = dec(float(D(e5_dHp)) / bz_Tm, 2)                 # 35.40, as Section 4.2 prints it
e5_T = bz_Tm - 10.0
e5_Tp = dec(e5_T, 2)
e5_lin = D(bz_dSp) * D("10.0")
e5_TdS = D(e5_Tp) * D(bz_dSp)
e5_TdSp = sig(float(e5_TdS), 4)                           # 9512
e5_dir = D(e5_dHp) - D(e5_TdSp)
val.add("s62-e5-Tm", dec(bz_Tm, 2))
val.add("s62-e5-dH", bz_Hp)
val.add("s62-e5-dHJ", e5_dHp)
val.add("s62-e5-dS", bz_dSp)
val.add("s62-e5-T", e5_Tp)
val.add("s62-e5-lin", sig(float(e5_lin), 3))
val.add("s62-e5-TdS", e5_TdSp)
val.add("s62-e5-dir", f"{float(e5_dir):.0f}")
assert abs(float(e5_dir) - float(e5_lin)) < 0.5

# P1: curvature of the gap; constant heat capacities at the melting point
cp_l_tp = species("H2O", "cp_liquid_triple_point")
p1_cps, p1_cpl = dec(CP_S, 1), dec(cp_l_tp, 1)            # 37.8, 76.0
p1_dcp = D(p1_cpl) - D(p1_cps)                            # 38.2
p1_eps = D("0.05")
p1_dT = 2 * p1_eps * D(s_fus) * D(dec(T_FUS, 2)) / p1_dcp
val.add("s62-p1-cps", p1_cps)
val.add("s62-p1-cpl", p1_cpl)
val.add("s62-p1-dcp", dec(float(p1_dcp), 1))
val.add("s62-p1-pct", "5")
val.add("s62-p1-frac", str(p1_eps))                     # 0.05
val.add("s62-p1-dT", sig(float(p1_dT), 3))
# check of the second-order approximation with the full formula at that supercooling
_T = T_FUS - float(p1_dT)
_full = float(p1_dcp) * (_T * math.log(_T / T_FUS) - (_T - T_FUS))
_appr = float(p1_dcp) * float(p1_dT) ** 2 / (2 * T_FUS)
assert abs(_full / _appr - 1) < 0.03
# the 10.0 K supercooling of the worked example
p1_corr10 = p1_dcp * D("10.0") ** 2 / (2 * D(dec(T_FUS, 2)))
val.add("s62-p1-corr10", sig(float(p1_corr10), 2))
val.add("s62-p1-pct10", sig(float(p1_corr10) / float(ex_gap) * 100, 2))
# straight-line gap minus the printed correction, compared in the solution with the curves
val.add("s62-p1-left10", sig(float(D(sig(float(ex_gap), 3)) - D(sig(float(p1_corr10), 2))), 3))

# P2: carbon dioxide at 1 atm and its triple-point temperature
co2_T, co2_p = species("CO2", "T_triple"), species("CO2", "p_triple") * 10.0   # K, bar
co2_rho_l = species("CO2", "saturation_at_triple_point")[0]["rho_liquid"]
co2_vl = 1e-3 / co2_rho_l                                  # m3 mol-1
# triple point printed as Section 6.1 prints it, 216.59 K and 5.18 bar (chapter editor, C3);
# each result follows from the printed inputs
p2_T_txt = val.add("s62-p2-T", dec(co2_T, 2))
p2_p_txt = val.add("s62-p2-p", sig(co2_p, 3))
p2_ln_txt = val.add("s62-p2-ln", dec(abs(math.log(float(D(f"{ATM / 1e5:.5f}")) / float(D(p2_p_txt)))), 4))
p2_dg = float(D(sig(R, 4)) * D(p2_T_txt) * D(p2_ln_txt))
assert abs(p2_dg - R * co2_T * math.log(co2_p / (ATM / 1e5))) < 0.01 * p2_dg
val.add("s62-p2-dg", sig(p2_dg / 1e3, 3))
p2_Vl_txt = val.add("s62-p2-Vl", sig(co2_vl * 1e6, 3))
p2_dp_txt = val.add("s62-p2-dp", sig(float(D(p2_p_txt) - D(f"{ATM / 1e5:.5f}")), 3))
p2_dl = float(D(p2_Vl_txt) * D(p2_dp_txt) * D("0.1"))
assert abs(p2_dl - co2_vl * (co2_p * 1e5 - ATM)) < 0.02 * p2_dl
val.add("s62-p2-dl", sig(p2_dl, 2))
val.add("s62-p2-Tsub", dec(species("CO2", "T_sublimation_1atm"), 1))
# PC-232: where the solid and liquid lines cross at 1 atm. Their crossing lies on the melting line,
# continued below the triple point; its slope at the triple point is p_t a1 / T_t (Span-Wagner
# Eq. 3.10, registry melting_curve_sw), 46.8 bar per kelvin, as Section 6.3 prints it. NIST's WebBook
# gives no enthalpy of fusion for CO2, so the prompt gives the slope instead of Delta_fus S.
CO2M = species("CO2", "melting_curve_sw")[0]
p2_ms_txt = val.add("s62-p2-mslope", sig(co2_p * CO2M["a1"] / co2_T, 3))       # bar per K
p2_dTm = (co2_p - ATM / 1e5) / float(D(p2_ms_txt))                             # K below T_t
val.add("s62-p2-dTm", sig(p2_dTm, 2))                                          # 0.089 K
p2_Sg = species("CO2", "S_298_g")                                              # upper bound for the gas
val.add("s62-p2-Sg", dec(p2_Sg, 0))
val.add("s62-p2-dmu", sig(p2_Sg * p2_dTm, 2))                                  # J mol-1, about 19
assert p2_Sg * p2_dTm < 0.02 * p2_dg                                          # the vapor stays far below

# P3: cloud at -20.0 degC: vapor pressures over supercooled water and over ice
p3_tc = D("-20.0")
p3_T = float(p3_tc) + T0C
p3_Tp = kelvin(p3_tc)
p3_dT = D("20.0")
p3_lin = D(sig(float(D(s_fus) * p3_dT), 3))              # 440 J mol-1, as printed
p3_RT = float(D(sig(R, 4)) * D(p3_Tp))
p3_x = float(p3_lin) / p3_RT
p3_ratio = math.exp(float(D(dec(p3_x, 3))))
val.add("s62-p3-tc", "20.0")
val.add("s62-p3-tcs", str(p3_tc))                       # -20.0 (degC)
val.add("s62-p3-T", p3_Tp)
val.add("s62-p3-dT", "20.0")
val.add("s62-p3-lin", sig(float(p3_lin), 3))
val.add("s62-p3-RT", f"{p3_RT:.0f}")
val.add("s62-p3-x", dec(p3_x, 3))
val.add("s62-p3-ratio", dec(p3_ratio, 2))
val.add("s62-p3-pct", f"{100 * (p3_ratio - 1):.0f}")
# with the curvature of P1
p3_corr = p1_dcp * p3_dT ** 2 / (2 * D(dec(T_FUS, 2)))
p3_cur = float(p3_lin - D(sig(float(p3_corr), 2)))
p3_ratio2 = math.exp(float(D(dec(p3_cur / p3_RT, 3))))
val.add("s62-p3-corr", sig(float(p3_corr), 2))
val.add("s62-p3-cur", sig(p3_cur, 3))
val.add("s62-p3-x2", dec(p3_cur / p3_RT, 3))
val.add("s62-p3-ratio2", dec(p3_ratio2, 2))

# ---------------------------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
MU_LABEL = "Chemical potential,\n$\\mu_\\mathrm{H_2O}$/(kJ mol$^{-1}$)"


def envelope(ax, T, curves):
    """Wide pale-gold band under the lowest curve (the stable phase)."""
    low = np.min(np.vstack(curves), axis=0)
    ax.plot(T, low, color=GOLDB, lw=6.5, solid_capstyle="butt", zorder=1)


# Figure 1: (a) near the normal melting point, (b) near the normal boiling point, 1 atm
HALF = 25.0
Ta = np.linspace(T_FUS - HALF, T_FUS + HALF, 201)
Tb = np.linspace(T_B - HALF, T_B + HALF, 201)
sa, la = mu_s(Ta) / 1e3, mu_l(Ta) / 1e3
lb, gb = mu_l(Tb) / 1e3, mu_g(Tb) / 1e3
fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 4.6))
envelope(axa, Ta, [sa, la])
axa.plot(Ta, la, color=GARNET, lw=1.5, ls=LS_LIQ, zorder=3)
axa.plot(Ta, sa, color=BLUE, lw=1.5, ls=LS_ICE, zorder=3)
axa.plot([T_FUS], [0.0], "o", ms=4, color=SLATE, zorder=4)
axa.annotate(f"{T_FUS:.2f} K", xy=(T_FUS, 0.0), xytext=(T_FUS + 3.0, 0.55), fontsize=8,
             ha="left", va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color=SLATEB))
xl = T_FUS - 21.0
axa.text(xl, float(mu_l(xl)) / 1e3 + 0.18, "liquid", color=GARNET, ha="left", va="bottom",
         fontsize=8)
axa.text(xl, float(mu_s(xl)) / 1e3 - 0.32, "ice", color=BLUE, ha="left", va="top", fontsize=8)
axa.set_xlim(Ta[0], Ta[-1])
ya = (math.floor(min(la.min(), sa.min()) * 2) / 2,
      math.ceil(max(la.max(), sa.max()) * 2) / 2 + 1.0)   # room for the panel label
axa.set_ylim(*ya)
axa.set_xlabel("Temperature, $T$/K")
axa.set_ylabel(MU_LABEL)
axa.text(0.03, 0.95, "(a)", transform=axa.transAxes, ha="left", va="top", fontsize=9,
         fontweight="bold")

envelope(axb, Tb, [lb, gb])
axb.plot(Tb, lb, color=GARNET, lw=1.5, ls=LS_LIQ, zorder=3)
axb.plot(Tb, gb, color=DGOLD, lw=1.5, ls=LS_VAP, zorder=3)
yb0 = MU_L_B / 1e3
axb.plot([T_B], [yb0], "o", ms=4, color=SLATE, zorder=4)
axb.annotate(f"{T_B:.2f} K", xy=(T_B, yb0), xytext=(T_B + 3.0, yb0 + 1.2), fontsize=8,
             ha="left", va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color=SLATEB))
xl = T_B - 21.0
axb.text(xl, float(mu_l(xl)) / 1e3 - 0.9, "liquid", color=GARNET, ha="left", va="top", fontsize=8)
axb.text(xl + 4.0, float(mu_g(xl + 4.0)) / 1e3 + 0.3, "vapor", color=DGOLD, ha="left",
         va="bottom", fontsize=8)
axb.set_xlim(Tb[0], Tb[-1])
yb = (math.floor(min(lb.min(), gb.min())), math.ceil(max(lb.max(), gb.max())) + 1)
axb.set_ylim(*yb)
axb.set_xlabel("Temperature, $T$/K")
axb.set_ylabel(MU_LABEL)
axb.text(0.03, 0.95, "(b)", transform=axb.transAxes, ha="left", va="top", fontsize=9,
         fontweight="bold")
fig.tight_layout(h_pad=1.2)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_02_mu_t." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch06_02_mu_t.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Ice, chemical potential/(kJ mol−1)", "Liquid, chemical potential/(kJ mol−1)",
                "Vapor, chemical potential/(kJ mol−1)"])
    for k in range(0, 201, 20):
        w.writerow([dec(Ta[k], 2), dec(sa[k], 3), dec(la[k], 3), "not plotted"])
    for k in range(0, 201, 20):
        w.writerow([dec(Tb[k], 2), "not plotted", dec(lb[k], 3), dec(gb[k], 3)])

# off-scale third phase: vapor in (a) at least this far above the liquid
gap_vap_a = float(np.min(mu_g(Ta) - mu_l(Ta))) / 1e3
val.add("s62-fig1-vapgap", sig(gap_vap_a, 2))
val.add("s62-fig1-half", f"{HALF:.1f}")
val.add("s62-fig1-alt", (
    "Two graphs of the chemical potential of water against temperature: ice and liquid cross "
    f"at {T_FUS:.2f} K, liquid and vapor at {T_B:.2f} K."))
val.add("s62-fig1-long", (
    "Panel a shows temperatures from "
    f"{Ta[0]:.2f} to {Ta[-1]:.2f} K and chemical potentials from {num(ya[0], 1)} to {num(ya[1], 1)} kJ "
    "per mole, with liquid water at its normal melting point as the zero. Two nearly straight lines "
    f"fall from left to right and cross at {T_FUS:.2f} K. The dashed line for ice falls by "
    f"{dec(S_S_FUS, 1)} J per mole per kelvin, the solid line for the liquid by {dec(S_L_273, 1)}; "
    f"at {Ta[0]:.2f} K ice lies {sig(float(mu_l(Ta[0]) - mu_s(Ta[0])), 3)} J per mole below the "
    f"liquid, and at {Ta[-1]:.2f} K the liquid lies "
    f"{sig(float(mu_s(Ta[-1]) - mu_l(Ta[-1])), 3)} J per mole below ice. Panel b shows "
    f"{Tb[0]:.2f} to {Tb[-1]:.2f} K and {num(yb[0], 0)} to {num(yb[1], 0)} kJ per mole. The solid line for the "
    f"liquid falls by about {dec(S_L_B, 0)} J per mole per kelvin, the dash-dot line for the vapor "
    f"by about {dec(S_G_B, 0)}, and they cross at {T_B:.2f} K. A pale band traces the lowest line "
    "in each panel."))

# Figure 0: the three phases at 1 atm on one scale, from the outer edges of the two panels of
# Figure 1 (chapter editor, flag C20: Section 7.3 reads both colligative shifts off this plot)
T3 = np.linspace(T_FUS - HALF, T_B + HALF, 301)
s3, l3, g3 = mu_s(T3) / 1e3, mu_l(T3) / 1e3, mu_g(T3) / 1e3
fig, ax = plt.subplots(figsize=(3.25, 2.7))
envelope(ax, T3, [s3, l3, g3])
ax.plot(T3, l3, color=GARNET, lw=1.5, ls=LS_LIQ, zorder=3)
ax.plot(T3, s3, color=BLUE, lw=1.5, ls=LS_ICE, zorder=3)
ax.plot(T3, g3, color=DGOLD, lw=1.5, ls=LS_VAP, zorder=3)
ax.plot([T_FUS, T_B], [0.0, MU_L_B / 1e3], "o", ms=4, color=SLATE, zorder=4)
y3 = (math.floor(min(s3.min(), l3.min(), g3.min()) / 2) * 2,
      math.ceil(max(s3.max(), l3.max(), g3.max()) / 2) * 2)
xt = 300.0
ax.text(xt, float(mu_g(xt)) / 1e3 + 0.6, "vapor", color=DGOLD, ha="left", va="bottom", fontsize=8)
xt = 382.0
ax.text(xt, float(mu_s(xt)) / 1e3 + 0.6, "ice", color=BLUE, ha="left", va="bottom", fontsize=8)
xt = 330.0
ax.text(xt, float(mu_l(xt)) / 1e3 - 0.8, "liquid", color=GARNET, ha="left", va="top", fontsize=8)
ax.set_xlim(T3[0], T3[-1])
ax.set_ylim(*y3)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel(MU_LABEL)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_02_three." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch06_02_three.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Ice, chemical potential/(kJ mol−1)",
                "Liquid, chemical potential/(kJ mol−1)", "Vapor, chemical potential/(kJ mol−1)"])
    for k in range(0, 301, 20):
        w.writerow([dec(T3[k], 2), dec(s3[k], 2), dec(l3[k], 2), dec(g3[k], 2)])
# the ends of the range and the gap between ice and vapor at the right edge
val.add("s62-fig0-alt", (
    "Graph of the chemical potentials of ice, liquid water, and water vapor against temperature at "
    "1 atm: ice is lowest at low temperature, then the liquid, then the vapor."))
val.add("s62-fig0-long", (
    f"The horizontal axis shows temperature from {T3[0]:.2f} to {T3[-1]:.2f} K, the vertical axis "
    f"chemical potential from {num(y3[0], 0)} to {num(y3[1], 0)} kJ per mole, with liquid "
    "water at its normal melting point as the zero. All three lines fall from left to right. The dash-dot line "
    f"for the vapor falls most steeply, from {num(float(mu_g(T3[0])) / 1e3, 1)} kJ per mole at the "
    f"left edge to {num(float(mu_g(T3[-1])) / 1e3, 1)} at the right. The solid line for the liquid "
    f"falls from {num(float(mu_l(T3[0])) / 1e3, 1)} to {num(float(mu_l(T3[-1])) / 1e3, 1)}, and the "
    f"dashed line for ice, the least steep, from {num(float(mu_s(T3[0])) / 1e3, 1)} to "
    f"{num(float(mu_s(T3[-1])) / 1e3, 1)}. Ice and liquid cross at {T_FUS:.2f} K, liquid and vapor "
    f"at {T_B:.2f} K, both marked by dots. A pale band traces the lowest line: ice below "
    f"{T_FUS:.2f} K, liquid between the crossings, vapor above {T_B:.2f} K."))
assert float(mu_s(T3[0])) < float(mu_l(T3[0])) < float(mu_g(T3[0]))
assert float(mu_g(T3[-1])) < float(mu_l(T3[-1])) < float(mu_s(T3[-1]))

# Figure 2: 100 Pa, below the triple-point pressure
Tl = np.linspace(243.0, 283.0, 201)
s2, l2, g2 = (mu_s_p(Tl, P_LOW) / 1e3, mu_l_p(Tl, P_LOW) / 1e3, mu_g_p(Tl, P_LOW) / 1e3)
fig, ax = plt.subplots(figsize=(3.25, 2.5))
envelope(ax, Tl, [s2, l2, g2])
ax.plot(Tl, l2, color=GARNET, lw=1.5, ls=LS_LIQ, zorder=3)
ax.plot(Tl, s2, color=BLUE, lw=1.5, ls=LS_ICE, zorder=3)
ax.plot(Tl, g2, color=DGOLD, lw=1.5, ls=LS_VAP, zorder=3)
ysub = float(mu_s_p(T_SUB_LOW, P_LOW)) / 1e3
ax.plot([T_SUB_LOW], [ysub], "o", ms=4, color=SLATE, zorder=4)
ax.annotate(f"{sig(T_SUB_LOW, 3)} K", xy=(T_SUB_LOW, ysub), xytext=(T_SUB_LOW - 1.5, ysub - 2.6),
            fontsize=8, ha="center", va="top",
            arrowprops=dict(arrowstyle="-", lw=0.6, color=SLATEB))
ysl = float(mu_s_p(T_SL_LOW, P_LOW)) / 1e3
ax.plot([T_SL_LOW], [ysl], "o", ms=4, mfc="white", mec=SLATE, mew=0.9, zorder=4)
ax.annotate("ice and liquid\nequal", xy=(T_SL_LOW, ysl), xytext=(T_SL_LOW - 1.0, ysl + 1.6),
            fontsize=7.5, ha="center", va="bottom",
            arrowprops=dict(arrowstyle="-", lw=0.6, color=SLATEB))
ax.text(260.0, float(mu_l_p(260.0, P_LOW)) / 1e3 + 0.25, "liquid", color=GARNET, ha="left",
        va="bottom", fontsize=8)
ax.text(265.0, float(mu_s_p(265.0, P_LOW)) / 1e3 - 0.25, "ice", color=BLUE, ha="left", va="top",
        fontsize=8)
xv = 263.0
ax.text(xv + 0.8, float(mu_g_p(xv, P_LOW)) / 1e3 + 0.1, "vapor", color=DGOLD, ha="left",
        va="bottom", fontsize=8)
ax.set_xlim(Tl[0], Tl[-1])
yl = (math.floor(min(s2.min(), l2.min(), g2.min())), math.ceil(max(s2.max(), l2.max(), g2.max())))
ax.set_ylim(*yl)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel(MU_LABEL)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_02_lowp." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch06_02_lowp.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Ice, chemical potential/(kJ mol−1)", "Liquid, chemical potential/(kJ mol−1)",
                "Vapor, chemical potential/(kJ mol−1)"])
    for k in range(0, 201, 20):
        w.writerow([dec(Tl[k], 1), dec(s2[k], 3), dec(l2[k], 3), dec(g2[k], 3)])

low_gap_at_tsl = -float(mu_g_p(T_SL_LOW, P_LOW) - mu_l_p(T_SL_LOW, P_LOW)) / 1e3
val.add("s62-fig2-gap", sig(low_gap_at_tsl, 2))
val.add("s62-fig2-alt", (
    f"Graph of the chemical potential of water against temperature at {P_LOW:.0f} Pa: the vapor "
    f"line crosses the ice line at {sig(T_SUB_LOW, 3)} K; the liquid is never lowest."))
val.add("s62-fig2-long", (
    f"The horizontal axis shows temperature from {Tl[0]:.0f} to {Tl[-1]:.0f} K, the vertical axis "
    f"chemical potential from {num(yl[0], 0)} to {num(yl[1], 0)} kJ per mole, with liquid water at its "
    "triple point as the zero. The dashed line for ice and the solid line for the liquid fall gently and "
    f"close together and cross at {T_SL_LOW:.2f} K. The dash-dot line for the vapor falls about "
    f"{sig(S_G_TP_LOW / S_S_TP, 1)} times as steeply as the ice line. It crosses the ice line at "
    f"{sig(T_SUB_LOW, 3)} K, and at {T_SL_LOW:.2f} K it lies {sig(low_gap_at_tsl, 2)} kJ per mole "
    f"below the point where ice and liquid meet. The liquid line meets the vapor line at "
    f"{sig(T_LV_LOW, 3)} K, where ice lies lower still, so the liquid is never the lowest. A pale "
    "band traces the lowest line: ice below the crossing, vapor above it."))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print(f"S ice {S_S_FUS:.3f}, liq {S_L_273:.3f}, liq b {S_L_B:.3f}, gas b {S_G_B:.3f}")
print(f"Cp ice {CP_S:.3f}, liq eff {CP_L:.3f}, gas b {CP_G_B:.3f}")
print(f"dfusH tp {DFUS_H_TP:.2f}, T dS {T_TP * DFUS_S_TP:.2f}")
print(f"T_sub(100 Pa) model {T_SUB_LOW:.3f}, IAPWS {T_SUB_IAPWS:.3f}; T_lv {T_LV_LOW:.3f}; "
      f"T_sl {T_SL_LOW:.4f}")
print(f"25 K: lin {c_lin:.1f}, curve {c_cur:.1f}; 10 K curve {ex_curve:.1f}")
for row in species("H2O", "saturation_enthalpies")[:2]:
    T, pstar = row["T"], row["p"] * 1e5
    print(f"check {T}: model {float(mu_g(T) - mu_l(T)):.1f}, ideal {R * T * math.log(ATM / pstar):.1f}")
print("vapor gap in (a)", gap_vap_a, "ya", ya, "yb", yb, "yl", yl)
