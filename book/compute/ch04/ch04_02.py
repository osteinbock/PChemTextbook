"""Section 4.2 Entropy changes in physical processes: every number, both figures and their data.

Writes compute/out/ch04_02.tex (values for the text, boxes, exercises, solutions, alt text and long
descriptions) and figures/ch04_02_trouton.{pdf,svg,csv}, figures/ch04_02_water.{pdf,svg,csv}.

Registry values used: the gas constant (k_B N_A); the atmosphere and 0 degC (standards); water:
molar mass, saturation enthalpies (normal boiling point and triple point), the IAPWS ice check
values (h, s, cp at the triple point and at 1 atm), the liquid isobar at 1 atm (275-370 K), Cp of
the liquid at 298.15 K and at the triple point, the liquid density at 298.15 K, JANAF Cp of the
vapor; enthalpies of vaporization at the normal boiling point (WebBook fluid data for N2, Ar, CH4,
H2, He, NH3, H2O; Majer and Svoboda for the organic liquids, including n-octane, added by this
section); enthalpies of fusion of benzene and n-heptane; Shomate fits of N2 and CO2; copper Cp and
molar mass; lysozyme unfolding enthalpy and midpoint. Input conditions (amounts, temperatures,
volumes, pressures) are chosen here, once, and reach the text through \\val.

Registry numbers check (work/ch04/flags_registry.json), finding N1: the heat released when
supercooled water freezes is -dH = dfusH(Tm) - (Cp,l - Cp,s)(Tm - T), the liquid's larger heat
capacity making it SMALLER than dfusH, not larger. Problem P4.x below computes it that way from the
registry values; nothing is copied from the notes. Finding N10 (unit misplaced in a note) does not
affect any value used here.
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

R = gas_constant()                                   # J K-1 mol-1
ATM = DATA["standards"]["atm"]["value"]              # Pa
ZERO_C = DATA["standards"]["T_celsius_zero"]["value"]   # 273.15 K
CAL = DATA["standards"]["cal_th"]["value"]           # J per thermochemical calorie

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLDB = "#2C2A29", "#565554", "#E7DCC4"


def fx(x, d):
    """x with d decimal places."""
    return f"{x:.{d}f}"


def c2k(theta, d):
    """Celsius to kelvin, keeping the d decimal places of the input, rounded half up
    (formatting.md section 7: 20.0 degC -> 293.2 K)."""
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(1).scaleb(-d)
    return float((Decimal(str(theta)) + Decimal(str(ZERO_C))).quantize(q, rounding=ROUND_HALF_UP))


val = Values("ch04_02")

# ---------------------------------------------------------------------------------------
# Water: the data the section uses again and again
# ---------------------------------------------------------------------------------------
M_W = species("H2O", "molar_mass") / 1000.0          # kg mol-1
sat = {round(r["T"], 2): r for r in species("H2O", "saturation_enthalpies")}
tb_row = [r for r in species("H2O", "saturation_enthalpies") if abs(r["p"] - ATM / 1e5) < 1e-6][0]
TB_W = tb_row["T"]                                   # 373.1243 K, normal boiling point
DVAPH_W = (tb_row["h_vapor"] - tb_row["h_liquid"]) * 1000.0     # J mol-1
DVAPS_W = DVAPH_W / TB_W
# enthalpy of fusion at the triple point, Chapter 3's method: h_liquid(273.16 K) - h_ice(273.16 K)
tp = sat[273.16]
DFUSH_W = tp["h_liquid"] * 1000.0 - species("H2O", "ice_enthalpy_triple_point") * M_W   # J mol-1
ice = species("H2O", "ice_R10_check_values")
ice_tp = [r for r in ice if abs(r["T"] - 273.16) < 1e-9][0]
ice_1atm = [r for r in ice if abs(r["p"] - ATM) < 1e-6][0]
TM_W = ice_1atm["T"]                                 # 273.152519 K, melting point at 1 atm
assert abs(TM_W - ZERO_C) < 0.005
DFUSS_W = DFUSH_W / TM_W                             # J K-1 mol-1 (1 atm melting point)
# check: the same entropy from the IAPWS entropies at the triple point (liquid s = 0 there)
assert abs(-ice_tp["s"] * M_W - DFUSH_W / 273.16) < 0.01
CP_ICE_1ATM = ice_1atm["cp"] * M_W                   # J K-1 mol-1, ice at its 1 atm melting point
CP_ICE_TP = ice_tp["cp"] * M_W                       # J K-1 mol-1, ice at the triple point
CP_L298 = species("H2O", "cp_liquid_298K_1bar")      # J K-1 mol-1
CP_LTP = species("H2O", "cp_liquid_triple_point")    # J K-1 mol-1
ISO = species("H2O", "liquid_isobar_1atm")
val.add("s42-w-dfusH", sig(DFUSH_W / 1000.0, 4))     # kJ mol-1
val.add("s42-w-Tm", fx(TM_W, 2))                     # 273.15 K
val.add("s42-w-dfusS", sig(DFUSS_W, 4))
val.add("s42-w-dvapH", sig(DVAPH_W / 1000.0, 4))
val.add("s42-w-Tb", fx(TB_W, 2))                     # 373.12 K
val.add("s42-w-dvapS", sig(DVAPS_W, 4))
val.add("s42-w-cpl", sig(CP_L298, 4))
val.add("s42-w-cps", sig(CP_ICE_1ATM, 4))
val.add("s42-w-vapfus", sig(DVAPS_W / DFUSS_W, 2))
val.add("s42-w-M", sig(M_W * 1000.0, 6))
val.add("s42-w-dfusH-J", fx(DFUSH_W, 1))            # 6007.1, so the P4.1 sum adds up (numbers N3)
val.add("s42-gasR", sig(R, 4))
val.add("s42-tref", "1000")                           # tau = T/(1000 K) of the Section 2.3 polynomial

# ---------------------------------------------------------------------------------------
# Lead: warming liquid water from melting to boiling against boiling it
# ---------------------------------------------------------------------------------------
ld_heat = CP_L298 * math.log(TB_W / TM_W)
val.add("s42-ld-heat", sig(ld_heat))
val.add("s42-ld-ratio", sig(DVAPS_W / ld_heat, 2))

# ---------------------------------------------------------------------------------------
# Definition: the same heat at two temperatures
# ---------------------------------------------------------------------------------------
df_q, df_T1, df_T2 = 1.00, 300.0, 600.0              # kJ, K, K
val.add("s42-df-q", "1.00")
val.add("s42-df-T1", "300")
val.add("s42-df-T2", "600")
val.add("s42-df-S1", sig(df_q * 1000.0 / df_T1))
val.add("s42-df-S2", sig(df_q * 1000.0 / df_T2))

# ---------------------------------------------------------------------------------------
# Isothermal expansion and the free expansion
# ---------------------------------------------------------------------------------------
RLN2 = R * math.log(2.0)
val.add("s42-iso-Rln2", sig(RLN2, 4))
# compression of 1.00 mol nitrogen from 1.00 bar to 10.0 bar at constant temperature
val.add("s42-iso-pi", "1.00")
val.add("s42-iso-pf", "10.0")
val.add("s42-iso-dS", sig(R * math.log(1.00 / 10.0), 3))
# doubling the volume of 1.00 mol at 298 K: reversibly, in one step against p_f, into a vacuum
ex_T = 298.0
q_rev = R * ex_T * math.log(2.0)                     # J
q_one = R * ex_T * (1.0 - 0.5)                       # J: p_f (V_f - V_i) = nRT (1 - V_i/V_f)
dS_sur_one = -q_one / ex_T
val.add("s42-ex-T", "298")
val.add("s42-ex-qrev", sig(q_rev / 1000.0, 3))
val.add("s42-ex-qone", sig(q_one / 1000.0, 3))
val.add("s42-ex-Ssur-one", sig(dS_sur_one, 4))
val.add("s42-ex-Stot-one", sig(RLN2 + dS_sur_one, 4))

# ---------------------------------------------------------------------------------------
# Heating: liquid water at 1 atm, 275 K to 370 K; nitrogen at 1 bar, 298.15 K to 1000 K
# ---------------------------------------------------------------------------------------
w_lo, w_hi = ISO[0], ISO[-1]
ht_const = CP_L298 * math.log(w_hi["T"] / w_lo["T"])
ht_table = w_hi["s"] - w_lo["s"]
val.add("s42-ht-Ti", fx(w_lo["T"], 0))
val.add("s42-ht-Tf", fx(w_hi["T"], 0))
val.add("s42-ht-const", sig(ht_const, 4))
val.add("s42-ht-table", sig(ht_table, 4))
val.add("s42-ht-pct", sig(100 * abs(ht_table - ht_const) / ht_table, 1))
val.add("s42-ht-cpmax", sig(max(r["cp"] for r in ISO), 4))
val.add("s42-ht-cpmin", sig(min(r["cp"] for r in ISO), 4))
# pressures named in the text: 1 atm (normal transition points) and the standard pressure 1 bar
P_STD = DATA["standards"]["p_standard"]["value"] if "p_standard" in DATA["standards"] else 1e5
assert abs(P_STD - 1e5) < 1e-9
val.add("s42-atm", f"{ATM / 101325:.0f}")
val.add("s42-p-std", f"{P_STD / 1e5:.0f}")
val.add("s42-atm-bar", f"{ATM / P_STD:.5f}")          # 1.01325, exact by definition
val.add("s42-atm-dS", sig(R * math.log(ATM / P_STD), 2))


def shomate(gas, T):
    for s in species(gas, "cp_shomate"):
        if s["T_min"] - 1e-9 <= T <= s["T_max"] + 1e-9:
            t = T / 1000.0
            return s["A"] + s["B"] * t + s["C"] * t**2 + s["D"] * t**3 + s["E"] / t**2
    raise ValueError((gas, T))


def int_cp_over_T(gas, Ti, Tf, steps=20000):
    T = np.linspace(Ti, Tf, steps + 1)
    f = np.array([shomate(gas, x) / x for x in T])
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(T)))


n2_Ti, n2_Tf = 298.15, 1000.0
n2_var = int_cp_over_T("N2", n2_Ti, n2_Tf)
n2_const = shomate("N2", n2_Ti) * math.log(n2_Tf / n2_Ti)
assert abs(n2_var - 36.560) < 0.01                   # registry notes and JANAF
val.add("s42-n2-Ti", "298")
val.add("s42-n2-Tf", "1000")
val.add("s42-n2-var", sig(n2_var, 4))
val.add("s42-n2-const", sig(n2_const, 4))
val.add("s42-n2-pct", sig(100 * (n2_var - n2_const) / n2_var, 2))
n2_sets = species("N2", "cp_shomate")
assert len(n2_sets) == 2 and abs(n2_sets[0]["T_max"] - n2_sets[1]["T_min"]) < 1e-9
val.add("s42-n2-Tjoin", fx(n2_sets[0]["T_max"], 0))   # the two coefficient sets meet here

# ---------------------------------------------------------------------------------------
# Temperature and volume together: two paths for 1.00 mol argon, 300 K, 10.0 L -> 600 K, 20.0 L
# ---------------------------------------------------------------------------------------
CV_MONO = 1.5 * R
tp_T1, tp_T2, tp_V1, tp_V2 = 300.0, 600.0, 10.0, 20.0
q_heat = CV_MONO * (tp_T2 - tp_T1)
q_expA = R * tp_T2 * math.log(tp_V2 / tp_V1)
q_expB = R * tp_T1 * math.log(tp_V2 / tp_V1)
dS_heat = CV_MONO * math.log(tp_T2 / tp_T1)
dS_exp = R * math.log(tp_V2 / tp_V1)
assert abs(q_expA / tp_T2 - q_expB / tp_T1) < 1e-12
val.add("s42-tp-T1", "300")
val.add("s42-tp-T2", "600")
val.add("s42-tp-V1", "10.0")
val.add("s42-tp-V2", "20.0")
val.add("s42-tp-qheat", sig(q_heat / 1000.0, 3))
val.add("s42-tp-qexpA", sig(q_expA / 1000.0, 3))
val.add("s42-tp-qexpB", sig(q_expB / 1000.0, 3))
val.add("s42-tp-qA", sig((q_heat + q_expA) / 1000.0, 3))
val.add("s42-tp-qB", sig((q_heat + q_expB) / 1000.0, 3))
val.add("s42-tp-Sheat", sig(dS_heat, 3))
val.add("s42-tp-Sexp", sig(dS_exp, 3))
val.add("s42-tp-S", sig(dS_heat + dS_exp, 3))
val.add("s42-cvm-mono", sig(CV_MONO, 4))

# ---------------------------------------------------------------------------------------
# Phase transitions: fusion of benzene and n-heptane; the volume of water vapor
# ---------------------------------------------------------------------------------------
bz = DATA["species"]["C6H6"]["dHfus"]
hp_H, hp_T = species("C7H16", "dHfus"), species("C7H16", "T_triple")
dfusS_bz = bz["value"] * 1000.0 / bz["T"]
dfusS_hp = hp_H * 1000.0 / hp_T
val.add("s42-bz-dfusS", sig(dfusS_bz, 4))
val.add("s42-hp-dfusS", sig(dfusS_hp, 4))
Vm_vap = R * TB_W / ATM * 1000.0                     # L mol-1, vapor treated as ideal
rho298 = [r for r in species("H2O", "liquid_density_isobar_1bar") if abs(r["T"] - 298.15) < 1e-9][0]
Vm_liq = 1000.0 / rho298["rho"]                      # mL mol-1
sub = DATA["species"]["CO2"]["dHsub"]                # dry ice, near its 1 atm sublimation point
val.add("s42-sub-T", f"{sub['T']:.0f}")
val.add("s42-sub-H", sig(sub["value"], 3))
val.add("s42-sub-S", sig(sub["value"] * 1000.0 / sub["T"], 3))
val.add("s42-w-Vvap", sig(Vm_vap, 3))
val.add("s42-w-Vliq", sig(Vm_liq, 3))

# ---------------------------------------------------------------------------------------
# Worked example: 1.00 mol ice from a freezer (-18 degC) to 25 degC at 1 atm
# ---------------------------------------------------------------------------------------
we_Ti = round(-18 + ZERO_C)                           # 255 K (input to the degree)
we_Tf = round(25 + ZERO_C)                            # 298 K
we_S1 = CP_ICE_1ATM * math.log(TM_W / we_Ti)
we_S2 = DFUSS_W
we_S3 = CP_L298 * math.log(we_Tf / TM_W)
we_S = we_S1 + we_S2 + we_S3
val.add("s42-we-n", "1.00")
val.add("s42-we-Tic", "-18")
val.add("s42-we-Ti", str(we_Ti))
val.add("s42-we-Tfc", "25")
val.add("s42-we-Tf", str(we_Tf))
val.add("s42-we-ln1", sig(math.log(TM_W / we_Ti), 4))
val.add("s42-we-ln3", sig(math.log(we_Tf / TM_W), 4))
val.add("s42-we-S1", fx(we_S1, 2))
val.add("s42-we-S2", fx(we_S2, 2))
val.add("s42-we-S3", fx(we_S3, 2))
# two decimals kept (numbers N7 rejected): the printed steps 2.60 + 21.99 + 6.56 must add to the
# printed total, and the true 31.148 rounded to one decimal (31.1) would not
val.add("s42-we-S", fx(we_S, 2))
val.add("s42-we-pct", f"{100 * we_S2 / we_S:.0f}")
yt_Tf = round(37 + ZERO_C)                            # body temperature, 310 K
yt_S3 = CP_L298 * math.log(yt_Tf / TM_W)
val.add("s42-yt-Tfc", "37")
val.add("s42-yt-Tf", str(yt_Tf))
val.add("s42-yt-S", fx(we_S1 + we_S2 + yt_S3, 2))

# ---------------------------------------------------------------------------------------
# Trouton's rule: entropies of vaporization at the normal boiling point (1 atm)
# ---------------------------------------------------------------------------------------
def fluid(sp):
    r = [x for x in species(sp, "saturation_enthalpies") if abs(x["p"] - ATM / 1e5) < 1e-6][0]
    return r["T"], (r["h_vapor"] - r["h_liquid"]) * 1000.0


def organic(sp):
    e = DATA["species"][sp]["dHvap"]
    return e["T"], e["value"] * 1000.0


# Chapter editor 2026-11-12 (chapter flag C6): benzene and methanol, which Section 3.1 also prints,
# are read from the same key Section 3.1 reads (saturation_enthalpies at 1 atm), and boiling points
# from the saturation tables are printed with the two decimals Section 3.1 prints, so both chapters
# show the same values. The other organic liquids keep the Majer-Svoboda compilation (0.1 K).
LIQ = [  # key, name in the figure, group, (Tb, dvapH)
    ("bz", "benzene", "nonpolar", fluid("C6H6")),
    ("chx", "cyclohexane", "nonpolar", organic("C6H12")),
    ("hex", "hexane", "nonpolar", organic("C6H14")),
    ("tol", "toluene", "nonpolar", organic("C7H8")),
    ("ccl4", "tetrachloromethane", "nonpolar", organic("CCl4")),
    ("eth", "diethyl ether", "nonpolar", organic("C4H10O")),
    ("w", "water", "hbond", (TB_W, DVAPH_W)),
    ("etoh", "ethanol", "hbond", organic("C2H5OH")),
    ("meoh", "methanol", "hbond", fluid("CH3OH")),
    ("nh3", "ammonia", "hbond", fluid("NH3")),
    ("ace", "acetic acid", "acid", organic("C2H4O2")),
    ("form", "formic acid", "acid", organic("CH2O2")),
    ("n2", "nitrogen", "cold", fluid("N2")),
    ("ar", "argon", "cold", fluid("Ar")),
    ("ch4", "methane", "cold", fluid("CH4")),
    ("h2", "hydrogen", "quantum", fluid("H2")),
    ("he", "helium", "quantum", fluid("He")),
]
TB_DEC = {k: 2 for k in ("bz", "meoh", "w", "nh3", "n2", "ar", "ch4", "h2", "he")}  # saturation tables
TR = {}
for key, name, grp, (Tb, dH) in LIQ:
    TR[key] = (name, grp, Tb, dH, dH / Tb)
    val.add(f"s42-tr-{key}-Tb", fx(Tb, TB_DEC.get(key, 1)))
    val.add(f"s42-tr-{key}-dH", sig(dH / 1000.0, 4) if dH > 1000 else sig(dH / 1000.0, 3))
    val.add(f"s42-tr-{key}-dS", sig(dH / Tb, 4) if dH / Tb >= 10 else sig(dH / Tb, 3))
# the four fluids that store entropies too: the entropy difference reproduces dvapH/Tb
for sp, key in (("Ar", "ar"), ("CH4", "ch4"), ("H2", "h2"), ("He", "he")):
    r = species(sp, "saturation_enthalpies")[0]
    assert abs((r["s_vapor"] - r["s_liquid"]) - TR[key][4]) < 0.01
nonpolar = [TR[k][4] for k in TR if TR[k][1] == "nonpolar"]
TROUTON = sum(nonpolar) / len(nonpolar)
val.add("s42-tr-mean", sig(TROUTON, 3))
val.add("s42-tr-min", sig(min(nonpolar), 3))
val.add("s42-tr-max", sig(max(nonpolar), 3))
val.add("s42-tr-n", {6: "six"}[len(nonpolar)])
val.add("s42-tr-n-all", str(len(TR)))
cold_max = max(TR[k][2] for k in TR if TR[k][1] in ("cold", "quantum"))
val.add("s42-tr-coldmax", f"{50 * math.ceil(cold_max / 50):.0f}")   # round bound for the caption
tbs = [TR[k][2] for k in TR if TR[k][1] == "nonpolar"]
val.add("s42-tr-Tblo", fx(min(tbs), 0))
val.add("s42-tr-Tbhi", fx(max(tbs), 0))
# denser vapor of the low-boiling liquids: R ln(Tb,benzene/Tb) brings them to the same vapor volume
for k in ("n2", "ar", "ch4"):
    corr = R * math.log(TR["bz"][2] / TR[k][2])
    val.add(f"s42-tr-{k}-corr", fx(corr, 2))           # two decimals: printed sum adds up (N4)
    val.add(f"s42-tr-{k}-adj", sig(TR[k][4] + corr, 3))
val.add("s42-tr-vratio", sig(TR["n2"][2] / TR["bz"][2], 2))
# Quick example: n-octane, not in the figure and not in the mean
oc = DATA["species"]["C8H18"]["dHvap"]
oc_est = TROUTON * oc["T"] / 1000.0
val.add("s42-qe-Tb", fx(oc["T"], 1))
val.add("s42-qe-est", sig(oc_est, 3))
val.add("s42-qe-meas", sig(oc["value"], 4))
val.add("s42-qe-pct", sig(100 * abs(oc_est - oc["value"]) / oc["value"], 1))

# ---------------------------------------------------------------------------------------
# Total entropy: coffee cooling (misconception); hot and cold water mixed (text)
# ---------------------------------------------------------------------------------------
CPW_MASS = CP_L298 / (M_W * 1000.0)                  # J K-1 g-1
cf_m, cf_Thc, cf_Tcc = 250.0, 80.0, 20.0             # g, degC, degC
cf_Th, cf_Tc = c2k(cf_Thc, 1), c2k(cf_Tcc, 1)   # 353.2 K, 293.2 K
cf_C = cf_m * CPW_MASS                               # J K-1
cf_dS = cf_C * math.log(cf_Tc / cf_Th)
cf_q = cf_C * (cf_Th - cf_Tc)                        # J, to the room
cf_Ssur = cf_q / cf_Tc
val.add("s42-cf-m", "250")
val.add("s42-cf-Thc", "80.0")
val.add("s42-cf-Th", fx(cf_Th, 1))
val.add("s42-cf-Tcc", "20.0")
val.add("s42-cf-Tc", fx(cf_Tc, 1))
# 250 g carries three figures (numbers N1): the results are printed to three figures and their
# difference to the units place; the intermediate heat capacity keeps one guard digit, in kJ K-1,
# so that 1.045 x 60.0 K = 62.7 kJ and 1.045 x ln(293.2/353.2) = -0.195 kJ K-1 check on the page
val.add("s42-cf-C", sig(cf_C / 1000.0, 4))           # kJ K-1
val.add("s42-cf-dS", sig(cf_dS, 3))
val.add("s42-cf-q", sig(cf_q / 1000.0, 3))
val.add("s42-cf-Ssur", sig(cf_Ssur, 3))
val.add("s42-cf-Stot", sig(cf_Ssur + cf_dS, 2))
assert round(float(sig(cf_Ssur, 3)) + float(sig(cf_dS, 3))) == round(cf_Ssur + cf_dS)
val.add("s42-cpw-g", sig(CPW_MASS, 4))
mx_m = 100.0                                          # g of each
mx_Tf = round((cf_Th + cf_Tc) / 2, 1)                 # 323.2 K
mx_C = mx_m * CPW_MASS
mx_hot = mx_C * math.log(mx_Tf / cf_Th)
mx_cold = mx_C * math.log(mx_Tf / cf_Tc)
val.add("s42-mx-m", "100")
val.add("s42-mx-Tf", fx(mx_Tf, 1))
val.add("s42-mx-Tfc", fx((cf_Thc + cf_Tcc) / 2, 1))
val.add("s42-mx-q", sig(mx_C * (cf_Th - mx_Tf) / 1000.0, 3))
val.add("s42-mx-hot", sig(mx_hot, 3))
val.add("s42-mx-cold", sig(mx_cold, 3))
val.add("s42-mx-tot", sig(mx_hot + mx_cold, 2))
# one mole of liquid water heated from 275 K to 370 K by a single bath at 370 K
hb_q = CP_L298 * (w_hi["T"] - w_lo["T"])            # J, constant Cp as in the text
hb_Ssur = -hb_q / w_hi["T"]
val.add("s42-hb-q", sig(hb_q / 1000.0, 3))
val.add("s42-hb-Ssur", sig(hb_Ssur, 4))
val.add("s42-hb-tot", sig(ht_const + hb_Ssur, 3))

# ---------------------------------------------------------------------------------------
# Exercises
# ---------------------------------------------------------------------------------------
# E1 air for a scuba tank, compressed isothermally at 298 K from 1.00 bar to 200 bar (per mole)
e1_T, e1_pi, e1_pf = 298.0, 1.00, 200.0
val.add("s42-e1-T", "298")
val.add("s42-e1-pi", "1.00")
val.add("s42-e1-pf", "200")
val.add("s42-e1-ln", sig(math.log(e1_pf / e1_pi), 4))
val.add("s42-e1-dS", sig(-R * math.log(e1_pf / e1_pi), 3))
val.add("s42-e1-Ssur", sig(R * math.log(e1_pf / e1_pi), 3))
val.add("s42-e1-q", sig(-R * e1_T * math.log(e1_pf / e1_pi) / 1000.0, 3))
# E2 (chapter editor 2026-11-12, chapter flag C4; replaces a free expansion that duplicated
# Section 4.1's argon exercise): 1.00 mol argon, insulated, expands irreversibly from 4.00 bar
# and 300 K against a constant 1.00 bar. First law: n C_V (Tf - Ti) = -p_f (V_f - V_i), so
# Tf = Ti (C_V,m + R p_f/p_i)/(C_V,m + R); C_V,m = 3/2 R, so R cancels.
e2_n, e2_Ti, e2_pi, e2_pf = 1.00, 300.0, 4.00, 1.00
e2_Tf = e2_Ti * (1.5 + e2_pf / e2_pi) / 2.5                 # 210 K
e2_Vr = (e2_Tf / e2_Ti) * (e2_pi / e2_pf)                  # V_f/V_i = 2.80
e2_S1 = e2_n * 1.5 * R * math.log(e2_Tf / e2_Ti)
e2_S2 = e2_n * R * math.log(e2_Vr)
e2_Trev = e2_Ti * (e2_pf / e2_pi) ** (1 / 2.5)             # reversible adiabat, Eq. ch02-adi-tp
val.add("s42-e2-n", "1.00")
val.add("s42-e2-Ti", "300")
val.add("s42-e2-pi", "4.00")
val.add("s42-e2-pf", "1.00")
val.add("s42-e2-pr", fx(e2_pf / e2_pi, 3))                 # 0.250
val.add("s42-e2-Tf", sig(e2_Tf, 3))                        # 210
val.add("s42-e2-Tr", fx(e2_Tf / e2_Ti, 3))                 # 0.700
val.add("s42-e2-Vr", fx(e2_Vr, 2))                         # 2.80
val.add("s42-e2-ln1", sig(math.log(e2_Tf / e2_Ti), 4))
val.add("s42-e2-ln2", sig(math.log(e2_Vr), 4))
val.add("s42-e2-S1", sig(e2_S1, 3))
val.add("s42-e2-S2", sig(e2_S2, 3))
val.add("s42-e2-dS", fx(float(sig(e2_S1, 3)) + float(sig(e2_S2, 3)), 2))
assert fx(float(sig(e2_S1, 3)) + float(sig(e2_S2, 3)), 2) == sig(e2_S1 + e2_S2, 3)
# printed factors reproduce the printed terms (C_V,m 12.47 and R 8.314 as printed)
assert sig(12.47 * float(sig(math.log(e2_Tf / e2_Ti), 4)), 3) == sig(e2_S1, 3)
assert sig(8.314 * float(sig(math.log(e2_Vr), 4)), 3) == sig(e2_S2, 3)
val.add("s42-e2-Trev", sig(e2_Trev, 3))                    # 172 K
# E3 kettle: 1.50 kg water heated at 1 atm from 15 degC to 95 degC
e3_m, e3_Ti, e3_Tf = 1.50, round(15 + ZERO_C), round(95 + ZERO_C)
e3_C = e3_m * 1000.0 * CPW_MASS
e3_dS = e3_C * math.log(e3_Tf / e3_Ti)
val.add("s42-e3-m", "1.50")
val.add("s42-e3-Tic", "15")
val.add("s42-e3-Ti", str(e3_Ti))
val.add("s42-e3-Tfc", "95")
val.add("s42-e3-Tf", str(e3_Tf))
val.add("s42-e3-n", sig(e3_m * 1000.0 / (M_W * 1000.0), 3))
val.add("s42-e3-C", sig(e3_C / 1000.0, 3))
val.add("s42-e3-ln", sig(math.log(e3_Tf / e3_Ti), 4))
val.add("s42-e3-dS", sig(e3_dS / 1000.0, 3))
# E4 nitrogen (ideal, C_V,m = 5/2 R) heated from 300 K to 450 K at constant V and at constant p
e4_Ti, e4_Tf = 300.0, 450.0
e4_V = 2.5 * R * math.log(e4_Tf / e4_Ti)
e4_p = 3.5 * R * math.log(e4_Tf / e4_Ti)
val.add("s42-e4-Ti", "300")
val.add("s42-e4-Tf", "450")
val.add("s42-e4-ln", sig(math.log(e4_Tf / e4_Ti), 4))
val.add("s42-e4-cv", sig(2.5 * R, 4))
val.add("s42-e4-cp", sig(3.5 * R, 4))
val.add("s42-e4-SV", sig(e4_V, 3))
val.add("s42-e4-Sp", sig(e4_p, 3))
val.add("s42-e4-ratio", sig(e4_p / e4_V, 3))
val.add("s42-e4-diff", sig(e4_p - e4_V, 3))
# E5 benzene: fusion and vaporization (registry values printed above)
val.add("s42-bz-dfusH", sig(bz["value"], 4))
val.add("s42-bz-Tm", fx(bz["T"], 2))
val.add("s42-e5-ratio", sig(TR["bz"][4] / dfusS_bz, 2))
# E6 Trouton's rule applied to nitrogen
e6_est = TROUTON * TR["n2"][2] / 1000.0
val.add("s42-e6-est", sig(e6_est, 3))
val.add("s42-e6-pct", f"{100 * (e6_est - TR['n2'][3] / 1000.0) / (TR['n2'][3] / 1000.0):.0f}")
# E7 lysozyme unfolding at its midpoint temperature
lz = DATA["species"]["lysozyme"]
lz_H = lz["dH_unfold"]["value"] * CAL                 # kJ mol-1 (value in kcal mol-1)
lz_T = round(lz["Tm"]["value"] + ZERO_C)              # 62 degC -> 335 K
lz_S = lz_H * 1000.0 / lz_T
val.add("s42-e7-Hkcal", f"{lz['dH_unfold']['value']:.0f}")
val.add("s42-e7-cal", f"{CAL:.3f}")
val.add("s42-e7-H", sig(lz_H, 3))
val.add("s42-e7-Tc", f"{lz['Tm']['value']:.0f}")
val.add("s42-e7-T", str(lz_T))
val.add("s42-e7-S", sig(lz_S / 1000.0, 3))           # kJ K-1 mol-1
val.add("s42-e7-ratio", f"{lz_S / DFUSS_W:.0f}")

# ---------------------------------------------------------------------------------------
# Problems
# ---------------------------------------------------------------------------------------
# P1 supercooled water freezing at -10.0 degC, 1 atm (registry check N1: correct sign)
p1_T = c2k(-10.0, 1)                       # 263.2 K
p1_Tm = round(TM_W, 2)                                # 273.15 K
p1_dT = p1_Tm - p1_T
p1_S1 = CP_LTP * math.log(p1_Tm / p1_T)
p1_S2 = -DFUSH_W / p1_Tm
p1_S3 = CP_ICE_TP * math.log(p1_T / p1_Tm)
p1_Ssys = p1_S1 + p1_S2 + p1_S3
p1_H = -DFUSH_W + (CP_LTP - CP_ICE_TP) * p1_dT       # J mol-1, enthalpy change of the water
p1_Ssur = -p1_H / p1_T
assert p1_H > -DFUSH_W                               # heat released is LESS than dfusH (N1)
val.add("s42-p1-Tc", "-10.0")
val.add("s42-p1-T", fx(p1_T, 1))
val.add("s42-p1-Tm", fx(p1_Tm, 2))
val.add("s42-p1-dT", fx(p1_dT, 2))
val.add("s42-p1-cpl", sig(CP_LTP, 4))
val.add("s42-p1-cps", sig(CP_ICE_TP, 4))
val.add("s42-p1-dcp", sig(CP_LTP - CP_ICE_TP, 4))
val.add("s42-p1-S1", fx(p1_S1, 3))
val.add("s42-p1-S2", fx(p1_S2, 3))
val.add("s42-p1-S3", fx(p1_S3, 3))
val.add("s42-p1-Ssys", fx(p1_Ssys, 3))                # three decimals: printed sum adds up (N2)
val.add("s42-p1-corr", sig((CP_LTP - CP_ICE_TP) * p1_dT, 4))   # 380.6 (N3)
# five figures, matching the printed addends (-6007.1 + 380.6 = -5626.5 J mol-1, numbers N3), so
# that 5.6265 kJ mol-1 / 263.2 K reproduces the printed 21.377 J K-1 mol-1
val.add("s42-p1-H", sig(p1_H / 1000.0, 5))           # kJ mol-1, negative
val.add("s42-p1-Hmag", sig(-p1_H / 1000.0, 5))
val.add("s42-p1-Ssur", fx(p1_Ssur, 3))
val.add("s42-p1-Stot", fx(p1_Ssur + p1_Ssys, 2))
# P2 copper block quenched in water, insulated container
p2_mCu, p2_mW = 500.0, 1000.0                        # g
p2_ThC, p2_TcC = 100.0, 20.0
p2_Th, p2_Tc = c2k(p2_ThC, 1), c2k(p2_TcC, 1)
CU_CP, CU_M = species("Cu", "cp_298_s"), species("Cu", "molar_mass")
p2_CCu = p2_mCu / CU_M * CU_CP
p2_CW = p2_mW * CPW_MASS
p2_Tf = (p2_CCu * p2_Th + p2_CW * p2_Tc) / (p2_CCu + p2_CW)
p2_SCu = p2_CCu * math.log(p2_Tf / p2_Th)
p2_SW = p2_CW * math.log(p2_Tf / p2_Tc)
val.add("s42-p2-mCu", "500")
val.add("s42-p2-mW", fx(p2_mW / 1000.0, 2))          # kg
val.add("s42-p2-ThC", "100.0")
val.add("s42-p2-Th", fx(p2_Th, 1))
val.add("s42-p2-TcC", "20.0")
val.add("s42-p2-Tc", fx(p2_Tc, 1))
val.add("s42-p2-cpCu", sig(CU_CP, 5))
val.add("s42-p2-MCu", sig(CU_M, 5))
val.add("s42-p2-CCu", sig(p2_CCu, 4))
val.add("s42-p2-CW", sig(p2_CW, 4))
val.add("s42-p2-Tf", fx(p2_Tf, 2))   # guard digit: Tf - Tc is only 3.5 K (D24, PC-031)
val.add("s42-p2-SCu", sig(p2_SCu, 3))
val.add("s42-p2-SW", sig(p2_SW, 3))
val.add("s42-p2-Stot", sig(p2_SCu + p2_SW, 2))
# P3 carbon dioxide heated at 1 bar from 300 K to 1000 K, polynomial heat capacity (Section 2.3)
sh = species("CO2", "cp_shomate")[0]
p3_Ti, p3_Tf = 300.0, 1000.0
ti, tf = p3_Ti / 1000.0, p3_Tf / 1000.0
terms = [
    sh["A"] * math.log(tf / ti),
    sh["B"] * (tf - ti),
    sh["C"] / 2 * (tf**2 - ti**2),
    sh["D"] / 3 * (tf**3 - ti**3),
    -sh["E"] / 2 * (1 / tf**2 - 1 / ti**2),
]
p3_S = sum(terms)
assert abs(p3_S - int_cp_over_T("CO2", p3_Ti, p3_Tf)) < 1e-4
p3_const = shomate("CO2", p3_Ti) * math.log(p3_Tf / p3_Ti)
val.add("s42-p3-Ti", "300")
val.add("s42-p3-Tf", "1000")
val.add("s42-p3-taui", fx(ti, 3))
val.add("s42-p3-tauf", fx(tf, 3))
for i, t in enumerate(terms):
    val.add(f"s42-p3-t{i}", fx(t, 3))
val.add("s42-p3-S", sig(p3_S, 4))
val.add("s42-p3-cp300", sig(shomate("CO2", p3_Ti), 4))
val.add("s42-p3-const", sig(p3_const, 4))
val.add("s42-p3-pct", f"{100 * (p3_S - p3_const) / p3_S:.0f}")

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

# --- Figure 1: Trouton's rule -----------------------------------------------------------
STYLE = {"nonpolar": (GARNET, "o"), "hbond": (BLUE, "s"), "acid": (DGOLD, "^"),
         "cold": (NAVY, "D"), "quantum": (NAVY, "D")}
LABEL = {  # key: (text, dx, dy, ha) in data units, for direct labels
    "w": ("water", 2, 6.5, "center"), "etoh": ("ethanol", -6, 4, "right"),
    "meoh": ("methanol", -6, -5.5, "right"), "nh3": ("ammonia", 0, -6.5, "center"),
    "n2": ("N$_2$", -9, -1.5, "right"), "ar": ("Ar", 0, 6.5, "center"),
    "ch4": ("CH$_4$", 10, -3.5, "left"), "h2": ("H$_2$", 9, 0, "left"),
    "he": ("He", 9, 0, "left"),
}
XLIM, YLIM = (0, 420), (0, 120)
fig, ax = plt.subplots(figsize=(3.25, 2.55))
ax.axhline(TROUTON, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)), zorder=1)
for key, (name, grp, Tb, dH, dS) in TR.items():
    c, m = STYLE[grp]
    ax.plot([Tb], [dS], m, ms=3.2 if m == "D" else 4.2, color=c, mec=c, mew=0, zorder=3)
    if key in LABEL:
        t, dx, dy, ha = LABEL[key]
        ax.text(Tb + dx, dS + dy, t, color=c, ha=ha, va="center", fontsize=7.5)
ax.text(395, TROUTON - 9, "no hydrogen\nbonds", color=GARNET, ha="right", va="top", fontsize=7.5,
        linespacing=1.0)
ax.text(392, 54, "carboxylic\nacids", color=DGOLD, ha="right", va="top", fontsize=7.5,
        linespacing=1.0)
ax.text(10, TROUTON + 2.5, "mean of the circles", color=SLATEB, ha="left", va="bottom",
        fontsize=7)
ax.set_xlim(*XLIM)
ax.set_ylim(*YLIM)
ax.set_xlabel("Normal boiling point, $T_\\mathrm{trs}$/K")
ax.set_ylabel("Entropy of vaporization,\n$\\Delta_\\mathrm{vap}S$/(J K$^{-1}$ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch04_02_trouton." + ext))
plt.close(fig)
GROUPNAME = {"nonpolar": "no hydrogen bonds", "hbond": "hydrogen-bonded", "acid": "carboxylic acid",
             "cold": "low-boiling", "quantum": "low-boiling, light"}
with open(os.path.join(FIG, "ch04_02_trouton.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Liquid", "Group", "Normal boiling point/K", "Enthalpy of vaporization/(kJ mol-1)",
                "Entropy of vaporization/(J K-1 mol-1)"])
    for key, (name, grp, Tb, dH, dS) in sorted(TR.items(), key=lambda kv: kv[1][2]):
        w.writerow([name, GROUPNAME[grp], fx(Tb, TB_DEC.get(key, 1)), sig(dH / 1000.0, 4),
                    sig(dS, 4)])
val.add("s42-fig-tr-alt", (
    "Graph of entropy of vaporization against boiling point: most liquids cluster at one value, "
    "hydrogen-bonded ones lie above, acids and light ones below."))
val.add("s42-fig-tr-long", (
    f"The horizontal axis shows the normal boiling point from {XLIM[0]} to {XLIM[1]} K, the vertical "
    f"axis the entropy of vaporization from {YLIM[0]} to {YLIM[1]} J per kelvin per mole. "
    f"Six liquids without hydrogen bonds (benzene, cyclohexane, hexane, toluene, "
    f"tetrachloromethane, diethyl ether), plotted as circles, boil between {fx(min(tbs), 0)} and {fx(max(tbs), 0)} K and lie "
    f"between {sig(min(nonpolar), 3)} and {sig(max(nonpolar), 3)} J per kelvin per mole; a dotted "
    f"horizontal line marks their mean, {sig(TROUTON, 3)}. The hydrogen-bonded liquids, plotted as "
    f"squares, lie above it: water {sig(TR['w'][4], 4)}, ethanol {sig(TR['etoh'][4], 4)}, methanol "
    f"{sig(TR['meoh'][4], 4)} and ammonia {sig(TR['nh3'][4], 4)}. Acetic and formic acid, "
    f"triangles, lie far below, near {sig(TR['ace'][4], 3)}. The liquids that boil at low "
    f"temperature, diamonds, also lie below: nitrogen {sig(TR['n2'][4], 4)}, argon "
    f"{sig(TR['ar'][4], 4)}, methane {sig(TR['ch4'][4], 4)}, hydrogen {sig(TR['h2'][4], 4)} and "
    f"helium {sig(TR['he'][4], 3)}."))

# --- Figure 2: entropy of water against temperature at 1 atm -----------------------------
T_LO, T_HI = 250.0, 400.0
# ice, constant Cp at its 1 atm melting point
T_ice = np.linspace(T_LO, TM_W, 60)
S_ice = CP_ICE_1ATM * np.log(T_ice / T_LO)
S_m_ice = CP_ICE_1ATM * math.log(TM_W / T_LO)
S_m_liq = S_m_ice + DFUSS_W
# liquid: tabulated entropies (IAPWS-95, 1 atm), joined to the melting and boiling points with the
# end rows' heat capacities
s_m = ISO[0]["s"] - ISO[0]["cp"] * math.log(ISO[0]["T"] / TM_W)    # liquid s at TM_W (table scale)
T_liq = [TM_W] + [r["T"] for r in ISO] + [TB_W]
s_liq = [s_m] + [r["s"] for r in ISO] + [ISO[-1]["s"] + ISO[-1]["cp"] * math.log(TB_W / ISO[-1]["T"])]
S_liq = [S_m_liq + (s - s_m) for s in s_liq]
S_b_liq = S_liq[-1]
S_b_vap = S_b_liq + DVAPS_W
# vapor: ideal gas, JANAF Cp interpolated linearly between its 298.15 K and 400 K rows
jg = {r["T"]: r["Cp"] for r in species("H2O", "janaf_table_gas")}


def cp_vap(T):
    return jg[298.15] + (jg[400.0] - jg[298.15]) * (T - 298.15) / (400.0 - 298.15)


T_vap = np.linspace(TB_W, T_HI, 40)
S_vap = [S_b_vap]
for a, b in zip(T_vap[:-1], T_vap[1:]):
    S_vap.append(S_vap[-1] + 0.5 * (cp_vap(a) / a + cp_vap(b) / b) * (b - a))
S_end = S_vap[-1]
YMAX = 180
fig, ax = plt.subplots(figsize=(3.25, 2.45))
ax.plot(T_ice, S_ice, color=GARNET, lw=1.5)
ax.plot([TM_W, TM_W], [S_m_ice, S_m_liq], color=GARNET, lw=1.5)
ax.plot(T_liq, S_liq, color=GARNET, lw=1.5)
ax.plot([TB_W, TB_W], [S_b_liq, S_b_vap], color=GARNET, lw=1.5)
ax.plot(T_vap, S_vap, color=GARNET, lw=1.5)
ax.text(258, 9, "ice", ha="left", va="bottom", fontsize=7.5)
ax.text(322, 43, "liquid", ha="center", va="bottom", fontsize=7.5)
ax.text(387, S_b_vap + 4, "vapor", ha="center", va="bottom", fontsize=7.5)
ax.text(TM_W + 3, 0.5 * (S_m_ice + S_m_liq), "melting", ha="left", va="center", fontsize=7.5)
ax.text(TB_W - 3, 0.5 * (S_b_liq + S_b_vap), "boiling", ha="right", va="center", fontsize=7.5)
ax.set_xlim(T_LO, T_HI)
ax.set_ylim(0, YMAX)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel(f"Entropy gained from ice at {T_LO:.0f} K,\n"
              "$\\Delta S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch04_02_water." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch04_02_water.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Phase", "Molar entropy relative to ice at 250 K/(J K-1 mol-1)"])
    for T, S in zip(T_ice[::12], S_ice[::12]):
        w.writerow([fx(T, 2), "ice", fx(S, 2)])
    w.writerow([fx(TM_W, 2), "ice", fx(S_m_ice, 2)])
    for T, S in zip(T_liq, S_liq):
        w.writerow([fx(T, 2), "liquid", fx(S, 2)])
    for T, S in list(zip(T_vap, S_vap))[::6] + [(T_vap[-1], S_vap[-1])]:
        w.writerow([fx(T, 2), "vapor", fx(S, 2)])
val.add("s42-fw-Tlo", fx(T_LO, 0))
val.add("s42-fw-Thi", fx(T_HI, 0))
val.add("s42-fw-Smice", fx(S_m_ice, 1))
val.add("s42-fw-Smliq", fx(S_m_liq, 1))
val.add("s42-fw-Sbliq", fx(S_b_liq, 1))
val.add("s42-fw-Sbvap", fx(S_b_vap, 1))
val.add("s42-fw-Send", fx(S_end, 1))
val.add("s42-fw-pct-vap", f"{100 * DVAPS_W / S_end:.0f}")
val.add("s42-fw-pct-fus", f"{100 * DFUSS_W / S_end:.0f}")
val.add("s42-fw-warm", fx(S_end - DVAPS_W - DFUSS_W, 1))
val.add("s42-fw-span", fx(T_HI - T_LO, 0))
val.add("s42-fig-w-alt", (
    "Graph of the entropy of water against temperature: gentle rises within each phase, a small "
    "step at melting and a large one at boiling."))
val.add("s42-fig-w-long", (
    f"The horizontal axis shows temperature from {T_LO:.0f} to {T_HI:.0f} K, the vertical axis the "
    f"molar entropy of water relative to ice at {T_LO:.0f} K, from 0 to {YMAX} J per kelvin per "
    f"mole. The curve for ice rises gently to {fx(S_m_ice, 1)} at the melting point, "
    f"{fx(TM_W, 2)} K, where a vertical step of {sig(DFUSS_W, 4)} takes it to {fx(S_m_liq, 1)}. "
    f"The liquid curve rises, slightly curved, to {fx(S_b_liq, 1)} at the normal boiling point, "
    f"{fx(TB_W, 2)} K. There a vertical step of {sig(DVAPS_W, 4)} takes it to {fx(S_b_vap, 1)}, and "
    f"the vapor curve rises gently to {fx(S_end, 1)} at {T_HI:.0f} K."))
val.add("s42-fw-ref", fx(T_LO, 0))

# values are pasted into TeX: no comment or special characters, except $ in nothing
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
for key, text in val.items:
    if key.endswith("-alt"):
        assert len(text) <= 150, (key, len(text))      # figures_and_accessibility.md section 5
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), "duplicate key"
val.write()

print("water: dfusH %.2f J/mol, Tm %.6f, dfusS %.4f; dvapH %.2f, Tb %.4f, dvapS %.3f" % (
    DFUSH_W, TM_W, DFUSS_W, DVAPH_W, TB_W, DVAPS_W))
print("cp ice 1atm %.4f, tp %.4f; cp l 298 %.4f, tp %.4f" % (CP_ICE_1ATM, CP_ICE_TP, CP_L298, CP_LTP))
print("lead heat %.3f ratio %.2f" % (ld_heat, DVAPS_W / ld_heat))
print("heating water const %.4f table %.4f; N2 var %.4f const %.4f" % (ht_const, ht_table, n2_var, n2_const))
print("two paths: qA %.1f qB %.1f dS %.4f" % (q_heat + q_expA, q_heat + q_expB, dS_heat + dS_exp))
print("worked example S1 %.4f S2 %.4f S3 %.4f total %.4f; your turn %.4f" % (
    we_S1, we_S2, we_S3, we_S, we_S1 + we_S2 + yt_S3))
for k, v in TR.items():
    print("  %-5s Tb %8.3f dvapS %7.3f" % (k, v[2], v[4]))
print("Trouton mean %.3f; octane est %.3f meas %.3f" % (TROUTON, oc_est, oc["value"]))
print("coffee dS %.3f q %.1f Ssur %.3f tot %.3f; mixing %.3f %.3f %.3f" % (
    cf_dS, cf_q, cf_Ssur, cf_Ssur + cf_dS, mx_hot, mx_cold, mx_hot + mx_cold))
print("P1 Ssys %.4f H %.2f Ssur %.4f tot %.4f" % (p1_Ssys, p1_H, p1_Ssur, p1_Ssur + p1_Ssys))
print("P2 Tf %.3f SCu %.3f SW %.3f tot %.3f" % (p2_Tf, p2_SCu, p2_SW, p2_SCu + p2_SW))
print("P3 terms", [round(t, 4) for t in terms], "S %.4f const %.4f" % (p3_S, p3_const))
print("E7 S %.1f J/K/mol" % lz_S)
print("fig water: Smice %.2f Smliq %.2f Sbliq %.2f Sbvap %.2f end %.2f" % (
    S_m_ice, S_m_liq, S_b_liq, S_b_vap, S_end))
