"""Section 9.2 Standard potentials and the Nernst equation: every number, the figure and its data.

Writes compute/out/ch09_02.tex (values for the text, boxes, exercises, solutions, alt text and long
description) and figures/ch09_02_harned.{pdf,svg,csv}.

Registry values used (registry/data.json):
  materials.standard_electrode_potentials.bratsch_table (Bratsch 1989; E0 in V, dE0/dT in mV K-1,
    298.15 K, gases at 1 atm);
  species K, K+, H2, Ag, AgCl, Cl-, H+ (CODATA Key Values: dHf and S at 298.15 K);
  materials.hydrogen_silver_chloride_cell.* (Bates and Bower 1954: measured E0 of the cell
    Pt | H2 | HCl | AgCl | Ag from 0 to 95 degC, their fit, and the emf at 25 degC; added by this
    writer);
  materials.ph_standard_buffers.* (NIST SRM 185i and 186g certified pH(S); added by this writer);
  materials.reference_electrodes.* and materials.glass_ph_electrode.slope_acceptance_metrohm;
  species.H2O.debye_huckel_A_phi_fernandez (A_DH = 3 A_phi/ln 10, printed 0.510 as in Section 7.5);
  constants e, N_A, k_B; standards.T_celsius_zero, atm, p_standard.

Conventions, stated once:
  F = e N_A (exact). R = k_B N_A.
  Delta_r G at 298.15 K from CODATA dHf and S, printed to 0.1 kJ mol-1; E from a printed Delta_r G
  printed to 0.001 V; measured potentials printed as the source gives them (Bratsch prints
  E(Fe2+/Fe) = -0.44 V, so results built on it carry two decimals, registry check N7); K computed
  from the printed E and printed to two significant figures.
  Bratsch's potentials refer to gases at 1 atm (registry note; check N3 for the general rule): on the
  1 bar basis they are lower by -(Delta nu_gas/z)(RT/F) ln(1.01325), 0.17 to 0.34 mV for the rows
  printed here, below half a unit of the third decimal. The text says so in the table note. The
  Bates-Bower E0 also refers to hydrogen at 1 atm (0.17 mV, said in the figure caption); the
  temperature coefficient is unaffected to 0.001 mV K-1.
  The table holds Bratsch rows only (registry check N2); AgCl/Ag appears in the text as the measured
  standard potential of the hydrogen-silver chloride cell (Bates and Bower), not as a table row.
  37 degC is printed as 310 K (formatting.md 7), and the slope printed beside it is computed at the
  printed 310 K (editor, numbers N2).
Where a worked step prints its inputs, the printed result is computed from the printed inputs.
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
F = const("e") * const("N_A")
T = 298.15
T0 = DATA["standards"]["T_celsius_zero"]["value"]
ATM = DATA["standards"]["atm"]["value"] / DATA["standards"]["p_standard"]["value"]
LN10 = math.log(10.0)
MAT = DATA["materials"]
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch09_02")


def f(x, d):
    """x with d decimals; -0.000 printed as 0.000."""
    s = f"{x:.{d}f}"
    return s[1:] if s.startswith("-") and float(s) == 0 else s


def pr(s):
    """The float of a printed string (thousands commas allowed)."""
    return float(s.replace("{,}", ""))


def thou(x, d=0):
    """x with d decimals and a TeX thousands comma."""
    s = f"{x:,.{d}f}"
    return s.replace(",", "{,}")


def sci(x, n=2):
    """(mantissa, exponent) strings of x to n significant figures."""
    e = math.floor(math.log10(abs(x)))
    m = x / 10 ** e
    ms = sig(m, n)
    if pr(ms) >= 10:
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


# ---------------------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------------------
BR = {r["couple"]: r for r in MAT["standard_electrode_potentials"]["bratsch_table"]["value"]}


def E0(label):
    return BR[label]["E0"]


def dE0(label):
    return BR[label]["dE0dT"]


C = {
    "F2": "F2 (g) / F-", "Cl2": "Cl2 (g) / Cl-", "O2": "O2 (g), H+ / H2O (liq)", "Ag": "Ag+ / Ag (c)",
    "Fe32": "Fe3+ / Fe2+", "Cu1": "Cu+ / Cu (c)", "Cu2": "Cu2+ / Cu (c)", "Cu21": "Cu2+ / Cu+",
    "H": "H+ / H2 (g)", "Pb": "Pb2+ / Pb (c)", "Fe2": "Fe2+ / Fe (c)", "Zn": "Zn2+ / Zn (c)",
    "Al": "Al3+ / Al (c)", "Mg": "Mg2+ / Mg (c)", "K": "K+ / K (c)", "Li": "Li+ / Li (c)",
    "I2": "I2 (c) / I-",
}
# decimals as Bratsch prints them (JSON drops trailing zeros); Fe2+/Fe is printed -0.44 (check N7)
DEC = {k: 3 for k in C}
DEC["Fe2"] = 2
EP = {k: f(E0(v), DEC[k]) for k, v in C.items()}          # printed potentials, V
for k in C:
    val.add(f"s92-E-{k}", EP[k])
assert EP["Fe2"] == "-0.44" and EP["Mg"] == "-2.360" and EP["F2"] == "2.890"

F_PR = f(F, 0)          # "96485"; used only inside \SI, whose group-separator prints 96,485
FP = pr(F_PR)
val.add("s92-F", F_PR)
val.add("s92-T", "298.15")
RTF = R * T / F                                           # V
RTF_PR = f(RTF, 6)                                        # "0.025693"
RTFP = pr(RTF_PR)
val.add("s92-RTF", RTF_PR)
# the text prints RT/F at 298.15 K as 25.693 mV, the one form of the chapter (chapter editor, C4);
# the calculations write the same value in volts, 0.025693 V
val.add("s92-RTF-mV", f(1000 * RTFP, 3))
assert f(1000 * RTFP, 3) == "25.693"
SLOPE = 1000 * RTF * LN10                                 # Nernst slope at 298.15 K, mV
SL_PR = f(SLOPE, 2)
SLP = pr(SL_PR)
val.add("s92-slope", SL_PR)                               # 59.16
val.add("s92-slope-V", f(SLOPE / 1000, 5))                # 0.05916
val.add("s92-ln10", f(LN10, 3))
val.add("s92-slope-V3", sig(SLP / 1000, 3))               # general chemistry's 0.0592 V
val.add("s92-slope-half", f(SLP / 2, 2))                  # Ca2+ electrode, 29.58

# 1 atm -> 1 bar shifts for the rows of the table (check N3): -(dnu_gas/z)(RT/F) ln(1.01325)
shift_M = 1000 * RTF / 2 * math.log(ATM)                  # M^z+/M and Fe3+/Fe2+ (H2 consumed)
shift_X2 = 1000 * RTF * math.log(ATM)                     # Cl2/Cl-, F2/F-
shift_O2 = 1000 * RTF * 3 / 4 * math.log(ATM)             # O2/H2O
val.add("s92-atm-lo", f(shift_M, 2))
val.add("s92-atm-hi", f(shift_X2, 2))
assert shift_M < shift_O2 < shift_X2 < 0.5

# ---------------------------------------------------------------------------------------
# K+/K from formation values: K+(aq) + 1/2 H2(g) -> K(s) + H+(aq)
# ---------------------------------------------------------------------------------------
dH_k = 0 + species("H+", "dHf_298_aq") - species("K+", "dHf_298_aq")                   # kJ
dS_k = (species("K", "S_298_s") + species("H+", "S_298_aq") - species("K+", "S_298_aq")
        - 0.5 * species("H2", "S_298_g"))                                                # J/K
val.add("s92-k-SK", f(species("K", "S_298_s"), 2))
# entropies with the decimals CODATA prints (101.20 +- 0.20, 130.680 +- 0.003; JSON drops the
# trailing zeros; chapter editor, flag C8)
val.add("s92-k-SKp", f(species("K+", "S_298_aq"), 2))
val.add("s92-k-SH2", f(species("H2", "S_298_g"), 3))
val.add("s92-k-HKp", f(species("K+", "dHf_298_aq"), 2))
dH_k_pr = f(dH_k, 1)
dS_k_pr = f(dS_k, 1)
val.add("s92-k-dH", dH_k_pr)
val.add("s92-k-dS", dS_k_pr)
TdS_k = T * pr(dS_k_pr) / 1000
val.add("s92-k-TdS", f(-TdS_k, 1))                        # -T dS, kJ (positive)
assert -TdS_k > 0                                         # the text prints it with a plus sign
dG_k_pr = f(pr(dH_k_pr) - TdS_k, 1)
val.add("s92-k-dG", dG_k_pr)
Ek = -pr(dG_k_pr) * 1000 / FP
Ek_pr = f(Ek, 3)
val.add("s92-k-E", Ek_pr)
val.add("s92-k-diff", f(abs(1000 * (pr(Ek_pr) - pr(EP["K"]))), 0))
print("K+/K:", dH_k, dS_k, dG_k_pr, Ek_pr, EP["K"])

# ---------------------------------------------------------------------------------------
# Reading the series: zinc and copper in acid
# ---------------------------------------------------------------------------------------
val.add("s92-zn-acid", f(pr(EP["H"]) - pr(EP["Zn"]), 3))
val.add("s92-cu-acid", f(pr(EP["H"]) - pr(EP["Cu2"]), 3))

# reference electrodes (manufacturer values, 25 degC)
REF = MAT["reference_electrodes"]
val.add("s92-ref-agcl", f(REF["ag_agcl_saturated_kcl"]["value"], 3))
val.add("s92-ref-sce", f(REF["sce_saturated_kcl"]["value"], 3))

# ---------------------------------------------------------------------------------------
# Misconception: Fe3+/Fe from Fe3+/Fe2+ and Fe2+/Fe (E(Fe2+/Fe) has two decimals)
# ---------------------------------------------------------------------------------------
g1 = -1 * FP * pr(EP["Fe32"]) / 1000                       # kJ, z = 1
g1_pr = f(g1, 1)
g2 = -2 * FP * pr(EP["Fe2"]) / 1000                        # kJ, z = 2, from a two-decimal input
g2_pr = sig(g2, 2)
gsum = pr(g1_pr) + pr(g2_pr)
gsum_pr = f(gsum, 0)
E3 = -pr(gsum_pr) * 1000 / (3 * FP)
val.add("s92-mc-g1", g1_pr)
val.add("s92-mc-g2", g2_pr)
val.add("s92-mc-gsum", gsum_pr)
val.add("s92-mc-E", f(E3, 2))
val.add("s92-mc-sum", f(pr(EP["Fe32"]) + pr(EP["Fe2"]), 2))
# weighted average check
assert abs((pr(EP["Fe32"]) + 2 * pr(EP["Fe2"])) / 3 - E3) < 0.006
print("Fe3+/Fe:", g1_pr, g2_pr, gsum_pr, E3)

# ---------------------------------------------------------------------------------------
# Nernst: one electrode, Cu2+/Cu at a = 0.0100
# ---------------------------------------------------------------------------------------
a_cu = 0.0100
val.add("s92-cu-a", f(a_cu, 4))
val.add("s92-cu-shift", f(SLP / 2 * 2, 2))                 # (59.16/2) x 2 decades
val.add("s92-cu-E", f(pr(EP["Cu2"]) - SLP / 1000, 3))

# K from E: 0.1 V and 1 mV at z = 1
val.add("s92-k-dE", "0.1")
val.add("s92-k-dE5", "0.5")
k5m, k5e = sci(math.exp(0.5 / RTF), 2)
val.add("s92-k-05m", k5m)
val.add("s92-k-05e", k5e)
val.add("s92-agfe-mV", f(1000 * abs(pr(EP["Fe32"]) - pr(EP["Ag"])), 0))
# resolution of a pH reading from a 0.1 mV voltmeter (illustration)
val.add("s92-res-mV", "0.1")
val.add("s92-res-pH", sig(0.1 / SLP, 1))
# reference electrode Ag | AgCl | KCl(sat) from the Nernst equation, gamma_pm standing for
# gamma(Cl-) (registry derive note); E0 from Bates and Bower (printed below as s92-hc-E)
KCL = species("KCl", "activity_osmotic_hamer_wu")
sat = KCL[-1]
assert abs(sat["m"] - 4.803) < 1e-9, sat
val.add("s92-ref-b", f(sat["m"], 3))
val.add("s92-ref-g", f(sat["gamma_pm"], 3))
a_cl = pr(f(sat["m"], 3)) * pr(f(sat["gamma_pm"], 3))
val.add("s92-ref-a", f(a_cl, 3))
lna_cl = f(math.log(pr(f(a_cl, 3))), 3)
val.add("s92-ref-lna", lna_cl)
E_ref = MAT["hydrogen_silver_chloride_cell"]["E0_bates_bower_table"]["value"][5]
assert E_ref["t"] == 25
val.add("s92-ref-E", f(E_ref["E0"] - RTFP * pr(lna_cl), 3))
val.add("s92-ref-diff", f(1000 * abs(MAT["reference_electrodes"]["ag_agcl_saturated_kcl"]["value"]
                                     - (E_ref["E0"] - RTFP * pr(lna_cl))), 0))
# temperature coefficients of the table's rows (Bratsch), and the largest shift over 10 K
tc = [dE0(v) for k, v in C.items() if k not in ("I2", "H")]
val.add("s92-tc-min", f(min(tc), 3))
val.add("s92-tc-max", f(max(tc), 3))
val.add("s92-tc-dT", "10")
val.add("s92-tc-10", f(10 * max(abs(x) for x in tc), 0))
val.add("s92-k-01", sig(math.exp(0.1 / RTFP), 2))         # exp(0.1 V / printed RT/F)
val.add("s92-k-1mV", sig(100 * (math.exp(0.001 / RTF) - 1), 1))

# activity: Harned cell at b = 0.0100 with the limiting law
APHI = {r["T"]: r["A_phi"] for r in species("H2O", "debye_huckel_A_phi_fernandez")}
A_PR = sig(3 * APHI[298.144] / LN10, 3)
assert A_PR == "0.510"
val.add("s92-A", A_PR)
b_act = 0.0100
val.add("s92-act-b", f(b_act, 4))
lg_act = -pr(A_PR) * math.sqrt(b_act)
val.add("s92-act-lg", f(-lg_act, 4))
g_act = 10 ** lg_act
g_act_pr = f(g_act, 3)
val.add("s92-act-g", g_act_pr)
# ln gamma = (ln 10) log10 gamma with the printed 2.303 and the printed log; then -(2RT/F) ln gamma
lng_act_pr = f(pr(f(LN10, 3)) * -pr(f(-lg_act, 4)), 4)
val.add("s92-act-lng", lng_act_pr.lstrip("-"))
shift_act = -2 * RTFP * pr(lng_act_pr) * 1000              # mV
val.add("s92-act-shift", f(shift_act, 1))
assert abs(shift_act - (-2 * RTF * math.log(g_act) * 1000)) < 0.05

# ---------------------------------------------------------------------------------------
# Worked example: 2 Cu+ -> Cu2+ + Cu
# ---------------------------------------------------------------------------------------
Edisp = pr(EP["Cu1"]) - pr(EP["Cu21"])
Edisp_pr = f(Edisp, 3)
val.add("s92-ex-E", Edisp_pr)
lnK_ex = pr(Edisp_pr) / RTFP
lnK_ex_pr = f(lnK_ex, 2)
val.add("s92-ex-lnK", lnK_ex_pr)
K_ex = math.exp(pr(lnK_ex_pr))
Km, Ke = sci(K_ex, 2)
val.add("s92-ex-Km", Km)
val.add("s92-ex-Ke", Ke)
b_cu2 = 0.10
val.add("s92-ex-bcu2", f(b_cu2, 2))
a_cu1 = math.sqrt(b_cu2 / (pr(Km) * 10 ** int(Ke)))
a1m, a1e = sci(a_cu1, 2)
val.add("s92-ex-a1m", a1m)
val.add("s92-ex-a1e", a1e)
a1sqm, a1sqe = sci(b_cu2 / (pr(Km) * 10 ** int(Ke)), 2)   # a(Cu+)^2, mantissa and exponent
val.add("s92-ex-a1sqm", a1sqm)
val.add("s92-ex-a1sqe", a1sqe)
val.add("s92-ex-pct", sig(100 * pr(a1m) * 10 ** int(a1e) / b_cu2, 1))
print("Cu disp:", Edisp_pr, lnK_ex_pr, K_ex, Km, Ke, a_cu1)

# Your turn: 3 Fe2+ -> 2 Fe3+ + Fe, z = 2
Eyt = pr(EP["Fe2"]) - pr(EP["Fe32"])
Eyt_pr = f(Eyt, 2)
val.add("s92-yt-E", Eyt_pr)
# D24 / PC-031 (v2, 2026-11-21): ln K from the unrounded E = -1.211 V and the full RT/F, rounded
# once (v1 used the printed -1.21 V and printed -94.2; the full value is -94.27)
lnK_yt = 2 * Eyt / RTF
# E(Fe2+/Fe) has two decimals: half a unit (5 mV) at z = 2 moves K by a factor of about 1.5, so
# K to one significant figure (science S5, numbers N1). ln K is printed to 0.1
lnK_yt_pr = f(lnK_yt, 1)
val.add("s92-yt-lnK", lnK_yt_pr)
assert 1.4 < math.exp(2 * 0.005 / RTF) < 1.6
Kym, Kye = sci(math.exp(lnK_yt), 1)
assert (Kym, Kye) == ("1", "-41"), (Kym, Kye)
val.add("s92-yt-Km", Kym)
val.add("s92-yt-Ke", Kye)
print("Fe disp:", Eyt_pr, lnK_yt_pr, Kym, Kye)

# ---------------------------------------------------------------------------------------
# pH, buffers, ion-selective electrodes, In practice
# ---------------------------------------------------------------------------------------
BUF = MAT["ph_standard_buffers"]


def buf(key, t):
    return [r["pH"] for r in BUF[key]["value"] if r["t"] == t][0]


ph_phth25, ph_phos25 = buf("phthalate_srm185i", 25), buf("phosphate_equimolal_srm186g", 25)
ph_phos37, ph_phys37 = buf("phosphate_equimolal_srm186g", 37), buf("phosphate_physiological_srm186g", 37)
ph_phys25 = buf("phosphate_physiological_srm186g", 25)
val.add("s92-buf-phth25", f(ph_phth25, 3))
val.add("s92-buf-phos25", f(ph_phos25, 3))
val.add("s92-buf-phos37", f(ph_phos37, 3))
val.add("s92-buf-phys37", f(ph_phys37, 3))
val.add("s92-buf-phys25", f(ph_phys25, 3))
val.add("s92-buf-phth37", f(buf("phthalate_srm185i", 37), 3))
# buffer molalities from the certificates' formulations (science S3)
val.add("s92-buf-bphos", str(BUF["phosphate_equimolal_srm186g"]["molality"]["KH2PO4"]))
assert (BUF["phosphate_equimolal_srm186g"]["molality"]["KH2PO4"]
        == BUF["phosphate_equimolal_srm186g"]["molality"]["Na2HPO4"])
val.add("s92-buf-bphth", f(BUF["phthalate_srm185i"]["molality"]["KHC8H4O4"], 2))
T37 = T0 + MAT["human_body"]["temperature_normal"]["value"]          # 310.15 K, printed 310 K
val.add("s92-T37C", str(MAT["human_body"]["temperature_normal"]["value"]))
T37_PR = f(T37, 0)
val.add("s92-T37K", T37_PR)
T25C = 25                                                 # everyday "25 degC", printed with 298 K
val.add("s92-T25C", str(T25C))
val.add("s92-T25K", f(T0 + T25C, 0))
# the slope at the printed 310 K (numbers N2): 61.51 mV, not the 61.54 mV of 310.15 K
SL37 = 1000 * R * pr(T37_PR) * LN10 / F
SL37_PR = f(SL37, 2)
val.add("s92-slope37", SL37_PR)
acc = MAT["glass_ph_electrode"]["slope_acceptance_metrohm"]["value"]
val.add("s92-acc-lo", str(acc["low"]))
val.add("s92-acc-hi", str(acc["high"]))

# In practice: a glass electrode with 98.0% of the Nernst slope, reading 3.0 mV at pH 7.000
# (a design choice of this script, inside the accepted range); the meter sees only the readings.
s_dev = 0.980 * SLOPE
off = 3.0


def reading(ph, s=s_dev, o=off):
    return o + s * (7.000 - ph)


r_phos = f(reading(pr(f(ph_phos25, 3))), 1)
r_phth = f(reading(pr(f(ph_phth25, 3))), 1)
val.add("s92-ip-rphos", r_phos)
val.add("s92-ip-rphth", r_phth)
dE_ip = pr(r_phth) - pr(r_phos)
dpH_ip = pr(f(ph_phos25, 3)) - pr(f(ph_phth25, 3))
val.add("s92-ip-dE", f(dE_ip, 1))
val.add("s92-ip-dpH", f(dpH_ip, 3))
s_ip = dE_ip / dpH_ip
s_ip_pr = f(s_ip, 2)
val.add("s92-ip-slope", s_ip_pr)
val.add("s92-ip-pct", f(100 * pr(s_ip_pr) / SLP, 1))
r_sample = 95.0
val.add("s92-ip-rs", f(r_sample, 1))
ph_s = pr(f(ph_phos25, 3)) - (r_sample - pr(r_phos)) / pr(s_ip_pr)
val.add("s92-ip-ds", f(r_sample - pr(r_phos), 1))
val.add("s92-ip-pH", f(ph_s, 2))
assert acc["low"] < 100 * pr(s_ip_pr) / SLP < acc["high"]
print("IP:", r_phos, r_phth, s_ip_pr, ph_s)

# ---------------------------------------------------------------------------------------
# Temperature coefficient: Harned cell (Bates and Bower), and the table route (CODATA)
# ---------------------------------------------------------------------------------------
HC = MAT["hydrogen_silver_chloride_cell"]
TAB = [(r["t"], r["E0"]) for r in HC["E0_bates_bower_table"]["value"]]
FIT = HC["E0_fit_bates_bower"]["value"]
FIT_T0, FIT_T1 = HC["E0_fit_bates_bower"]["t_range"]      # the fit holds from 0 to 90 degC


def e_fit(t):
    return FIT["a0"] + FIT["a1"] * t + FIT["a2"] * t ** 2 + FIT["a3"] * t ** 3


def de_fit(t):
    return FIT["a1"] + 2 * FIT["a2"] * t + 3 * FIT["a3"] * t ** 2


# the fit reproduces the measured values (paper: mean departure 0.04 mV)
assert max(abs(e_fit(t) - e) for t, e in TAB if FIT_T0 <= t <= FIT_T1) < 0.00013
E25 = dict(TAB)[25]
E25_pr = f(E25, 5)
val.add("s92-hc-E", E25_pr)
val.add("s92-hc-E4", f(E25, 4))
dEdT = de_fit(25.0) * 1000                                 # mV K-1
dEdT_pr = f(dEdT, 3)
val.add("s92-hc-dEdT", dEdT_pr)
val.add("s92-hc-dEdT-abs", f(-dEdT, 3))
dS_e = FP * pr(dEdT_pr) / 1000
dS_e_pr = f(dS_e, 1)
val.add("s92-hc-dS", dS_e_pr)
# T dE/dT and the bracket to 0.1 mV, as the three-figure slope allows (numbers N7)
TdEdT_pr = f(T * pr(dEdT_pr) / 1000, 4)                   # V
val.add("s92-hc-TdEdT", TdEdT_pr)
bracket = pr(E25_pr) - pr(TdEdT_pr)
val.add("s92-hc-bracket", f(bracket, 4))
dH_e = -FP * pr(f(bracket, 4)) / 1000
dH_e_pr = f(dH_e, 1)
val.add("s92-hc-dH", dH_e_pr)
dG_e = -FP * pr(E25_pr) / 1000
val.add("s92-hc-dG", f(dG_e, 1))
val.add("s92-hc-TdS", f(T * pr(dS_e_pr) / 1000, 1))       # kJ, reversible heat
# table route: 1/2 H2 + AgCl -> Ag + H+ + Cl-
dS_t = (species("Ag", "S_298_s") + species("H+", "S_298_aq") + species("Cl-", "S_298_aq")
        - 0.5 * species("H2", "S_298_g") - species("AgCl", "S_298_s"))
dH_t = species("H+", "dHf_298_aq") + species("Cl-", "dHf_298_aq") - species("AgCl", "dHf_298_s")
val.add("s92-tb-dS", f(dS_t, 1))
val.add("s92-tb-dH", f(dH_t, 1))
val.add("s92-tb-dSdiff", f(abs(pr(dS_e_pr) - pr(f(dS_t, 1))), 1))
val.add("s92-tb-dHdiff", f(abs(pr(dH_e_pr) - pr(f(dH_t, 1))), 1))
val.add("s92-hc-shift", f(shift_M, 2))
val.add("s92-hc-tmin", str(TAB[0][0]))
val.add("s92-hc-tmax", str(TAB[-1][0]))
val.add("s92-hc-n", str(len(TAB)))
val.add("s92-hc-Tmin", f(TAB[0][0] + T0, 0))
val.add("s92-hc-Tmax", f(TAB[-1][0] + T0, 0))
val.add("s92-hc-Tfit", f(FIT_T1 + T0, 0))
# the slope of the fit at its two ends (science S1): it doubles over the range
sl_lo, sl_hi = sig(1000 * de_fit(FIT_T0), 2), sig(1000 * de_fit(FIT_T1), 2)
val.add("s92-hc-sl-lo", sl_lo)
val.add("s92-hc-sl-hi", sl_hi)
val.add("s92-hc-Tfit0", f(FIT_T0 + T0, 0))
assert 1.8 < pr(sl_hi) / pr(sl_lo) < 2.1
val.add("s92-pstd", sig(DATA["standards"]["p_standard"]["value"] / 1e5, 1))   # bar
print("Harned:", E25_pr, dEdT, dS_e_pr, dS_t, dH_e_pr, dH_t)

# Figure: E0 of the Harned cell against T, measured points, fit and tangent at 298.15 K
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XL, YL = (265, 375), (0.155, 0.245)
fig, ax = plt.subplots(figsize=(3.25, 2.5))
tt = np.linspace(FIT_T0, FIT_T1, 91)
ax.plot(tt + T0, [e_fit(t) for t in tt], color=GARNET, lw=1.3, ls="-", zorder=2)
Tt = np.linspace(272, 345, 2)
ax.plot(Tt, E25 + dEdT / 1000 * (Tt - T), color=BLUE, lw=1.0, ls=(0, (5, 2)), zorder=2)
ax.plot([t + T0 for t, _ in TAB], [e for _, e in TAB], ls="none", marker="o", ms=3.4,
        mfc="white", mec=NAVY, mew=1.0, zorder=3)
ax.plot([T], [E25], ls="none", marker="o", ms=4.2, color=NAVY, zorder=4)
ax.text(318, 0.2225, f"tangent at 298.15 K,\nslope {dEdT_pr.replace('-', '−')} mV K$^{{-1}}$", color=BLUE,
        ha="left", va="bottom", fontsize=7.5)
ax.annotate("", xy=(337.5, E25 + dEdT / 1000 * (337.5 - T) + 0.0007), xytext=(334, 0.2215),
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6))
ax.text(292, 0.2015, "measured", color=NAVY, ha="right", va="center", fontsize=7.5)
ax.annotate("", xy=(301.6, 0.2178), xytext=(293, 0.2035),
            arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.6))
ax.text(345, 0.1755, "fit", color=GARNET, ha="right", va="center", fontsize=7.5)
ax.set_xlim(*XL)
ax.set_ylim(*YL)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Standard potential, $E$°/V")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch09_02_harned." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch09_02_harned.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    # PC-834 (v2, 2026-11-21): the dashed tangent is plotted data too; its values at the tabulated
    # temperatures inside its plotted range (Tt, 272 to 345 K)
    w.writerow(["Temperature/°C", "Temperature/K", "Standard potential, measured/V",
                "Standard potential, fit/V", "Tangent at 298.15 K/V"])
    for t, e in TAB:
        Tk = t + T0
        tan = f(E25 + dEdT / 1000 * (Tk - T), 5) if Tt[0] <= Tk <= Tt[-1] else ""
        w.writerow([t, f(Tk, 2), f(e, 5), f(e_fit(t), 5) if FIT_T0 <= t <= FIT_T1 else "", tan])
val.add("s92-fig-alt", (
    "Graph of the standard potential of the hydrogen–silver chloride cell against temperature: "
    "it falls steadily as the cell is warmed."))
val.add("s92-fig-long", (
    f"The horizontal axis shows the temperature from {XL[0]} to {XL[1]} kelvin, the vertical axis "
    f"the standard potential from {YL[0]} to {YL[1]} V. {len(TAB)} measured points (open circles) "
    f"run from {f(TAB[0][1], 4)} V at {f(TAB[0][0] + T0, 0)} kelvin down to {f(TAB[-1][1], 4)} V at "
    f"{f(TAB[-1][0] + T0, 0)} kelvin. A solid fit curve, drawn from {f(FIT_T0 + T0, 0)} to "
    f"{f(FIT_T1 + T0, 0)} kelvin, passes through all the points it spans and bends downward, its "
    f"slope steepening from {sl_lo.replace('-', '−')} to {sl_hi.replace('-', '−')} mV per kelvin; "
    f"the last point, at {f(TAB[-1][0] + T0, 0)} kelvin, lies beyond its end. The point at 298.15 "
    "kelvin, "
    f"{f(E25, 5)} V, is filled, and a dashed straight line touches the curve there with a slope of "
    f"{dEdT_pr.replace('-', '−')} mV per kelvin. The tangent and the curve stay within about a "
    "millivolt of each other between 285 and 315 kelvin and separate at the ends of the range."))
assert TAB[-1][0] > FIT_T1          # the last measured point lies beyond the fit (long description)
dev_lo = 1000 * abs(e_fit(285 - T0) - (E25 + dEdT / 1000 * (285 - T)))
dev_hi = 1000 * abs(e_fit(315 - T0) - (E25 + dEdT / 1000 * (315 - T)))
assert dev_lo < 1.0 and dev_hi < 1.0, (dev_lo, dev_hi)

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1: Zn | Zn2+ || Fe3+, Fe2+ | Pt
e1 = pr(EP["Fe32"]) - pr(EP["Zn"])
e1_pr = f(e1, 3)
val.add("s92-e1-E", e1_pr)
val.add("s92-e1-G", f(-2 * FP * pr(e1_pr) / 1000, 1))

# E2: metals in acid; E of M + z H+ -> M^z+ + z/2 H2 is -E(M^z+/M)
for k in ("Mg", "Al", "Zn", "Fe2", "Pb", "Cu2", "Ag"):
    val.add(f"s92-e2-{k}", f(pr(EP["H"]) - pr(EP[k]), DEC[k]))

# Combining half-reactions (editor, pedagogy P8): Cu2+ + e- -> Cu+ and Cu+ + e- -> Cu give
# Cu2+ + 2e- -> Cu; Delta_r G add, potentials do not. Printed to 0.1 kJ mol-1 and 0.001 V.
# D24 / PC-031 (v2, 2026-11-21): the sum and E from the unrounded Gibbs energies with the exact F,
# rounded once; E is the exact weighted average 0.3395 V and is printed with four decimals
# (v1: 0.339 V from the printed -65.5 kJ/mol)
cg1 = -1 * F * pr(EP["Cu21"]) / 1000
cg2 = -1 * F * pr(EP["Cu1"]) / 1000
# the two Gibbs energies and their sum to 0.01 kJ/mol, so that the shown division gives the
# four-decimal potential (numbers flag N1; the solution says so)
cg1_pr = f(cg1, 2)
cg2_pr = f(cg2, 2)
cgs_pr = f(cg1 + cg2, 2)
cE = -(cg1 + cg2) * 1000 / (2 * F)
cE_pr = f(round(cE, 10), 4)
val.add("s92-cc-g1", cg1_pr)
val.add("s92-cc-g2", cg2_pr)
val.add("s92-cc-gsum", cgs_pr)
val.add("s92-cc-E", cE_pr)
val.add("s92-cc-avg", f((pr(EP["Cu21"]) + pr(EP["Cu1"])) / 2, 4))   # (0.161 + 0.518)/2, exact
val.add("s92-cc-sum", f(pr(EP["Cu21"]) + pr(EP["Cu1"]), 3))
val.add("s92-cc-gsum-abs", cgs_pr.lstrip("-"))
assert pr(cgs_pr) < 0 and abs(pr(cE_pr) - pr(EP["Cu2"])) < 0.0006   # agrees with the table's row
assert cE_pr == f((pr(EP["Cu21"]) + pr(EP["Cu1"])) / 2, 4)           # the weighted average
print("Cu combine:", cg1_pr, cg2_pr, cgs_pr, cE_pr, EP["Cu2"])

# E3 (Math skill): Ag+/Ag against the SHE at a = 0.0100, 0.00100, 0.000100
for i, a in enumerate((0.0100, 0.00100, 0.000100)):
    val.add(f"s92-e3-a{i}", f(a, 4 + i))
    val.add(f"s92-e3-lg{i}", str(round(math.log10(a))))
    val.add(f"s92-e3-E{i}", f(pr(EP["Ag"]) + SLP / 1000 * round(math.log10(a)), 3))
# drops between the printed potentials, in mV (59 and 60: rounding of the 1 mV potentials)
val.add("s92-e3-p01", f(1000 * (pr(dict(val.items)["s92-e3-E0"]) - pr(dict(val.items)["s92-e3-E1"])), 0))
val.add("s92-e3-p12", f(1000 * (pr(dict(val.items)["s92-e3-E1"]) - pr(dict(val.items)["s92-e3-E2"])), 0))
val.add("s92-e3-d1", SL_PR)
val.add("s92-e3-d2", f(2 * SLP, 2))

# E4: 2 Fe3+ + 2 I- -> 2 Fe2+ + I2(s), z = 2; Fe3+ left with a(I-) = 0.100
e4 = pr(EP["Fe32"]) - pr(EP["I2"])
e4_pr = f(e4, 3)
val.add("s92-e4-E", e4_pr)
lnK4 = 2 * pr(e4_pr) / RTFP
lnK4_pr = f(lnK4, 2)
val.add("s92-e4-lnK", lnK4_pr)
K4m, K4e = sci(math.exp(pr(lnK4_pr)), 2)
val.add("s92-e4-Km", K4m)
val.add("s92-e4-Ke", K4e)
K4 = pr(K4m) * 10 ** int(K4e)
a_i = 0.100
val.add("s92-e4-aI", f(a_i, 3))
sq4m, sq4e = sci(1 / (K4 * a_i * a_i), 2)                   # (a_Fe3+/a_Fe2+)^2
val.add("s92-e4-sqm", sq4m)
val.add("s92-e4-sqe", sq4e)
ratio4 = math.sqrt(pr(sq4m) * 10 ** int(sq4e))
r4m, r4e = sci(ratio4, 2)
val.add("s92-e4-rm", r4m)
val.add("s92-e4-re", r4e)
val.add("s92-e4-pct", sig(100 * pr(r4m) * 10 ** int(r4e), 1))
print("E4:", e4_pr, lnK4_pr, K4m, K4e, ratio4)

# E5: calibration at 37 degC with the two phosphate buffers, electrode at 99.0% slope
s5 = 0.990 * SL37
off5 = 1.5
r5a = f(reading(pr(f(ph_phys37, 3)), s5, off5), 1)
r5b = f(reading(pr(f(ph_phos37, 3)), s5, off5), 1)
val.add("s92-e5-ra", r5a)
val.add("s92-e5-rb", r5b)
dE5 = pr(r5b) - pr(r5a)
dpH5 = pr(f(ph_phys37, 3)) - pr(f(ph_phos37, 3))
val.add("s92-e5-dE", f(dE5, 1))
val.add("s92-e5-dpH", f(dpH5, 3))
s5_pr = f(dE5 / dpH5, 2)
val.add("s92-e5-slope", s5_pr)
val.add("s92-e5-pct", f(100 * pr(s5_pr) / pr(SL37_PR), 1))
r5s = -21.3
val.add("s92-e5-rs", f(r5s, 1))
val.add("s92-e5-ds", f(pr(r5a) - r5s, 1))
ph5 = pr(f(ph_phys37, 3)) + (pr(r5a) - r5s) / pr(s5_pr)
val.add("s92-e5-pH", f(ph5, 2))
print("E5:", r5a, r5b, s5_pr, ph5)

# E6: fluoride and calcium electrodes, tenfold rise, 298.15 K: slopes printed above

# E7: Pt | H2 | H+ || Ag+ | Ag, dE/dT from Bratsch
d7 = dE0(C["Ag"])
val.add("s92-e7-dEdT", f(d7, 3))
# D24 / PC-031 (v2, 2026-11-21): q from the unrounded entropy (exact F), rounded once (v1: 28.4 from
# the printed -95.4; the full value is 28.45)
dS7 = F * d7 / 1000
dS7_pr = f(dS7, 1)   # a guard digit does not help here: 298.15 x 95.42 = 28.4495, the full 28.4507
val.add("s92-e7-dS", dS7_pr)
# OS 2026-11-22 (PC-031/D24): the factor in the shown q step keeps guard digits, so that
# 298.15 x 95.424 = 28.451 visibly rounds to the printed 28.5 (95.4 would give 28.44)
val.add("s92-e7-dS-g", f(dS7, 3))
val.add("s92-e7-q", f(T * dS7 / 1000, 1))
assert T * dS7 < 0                                        # heat given off; the text prints its size
val.add("s92-e7-qabs", f(-T * dS7 / 1000, 1))

# P1: gamma_pm of HCl from the measured emf at 0.00500 and 0.0200 mol/kg
EMF = {r["m"]: r["E"] for r in HC["emf_25C_bates_bower"]["value"]}
two_RTF = 2 * RTF
two_pr = f(two_RTF, 6)
val.add("s92-p1-2RTF", two_pr)
for key, b in (("a", 0.005), ("b", 0.02)):
    val.add(f"s92-p1-b{key}", f(b, 5 if b < 0.01 else 4))
    val.add(f"s92-p1-E{key}", f(EMF[b], 5))
    # D24 / PC-031 (v2, 2026-11-21): the prompt's inputs (E, E0, 2RT/F as printed) carried at full
    # precision; ln, gamma, the limiting-law values and the deviation each rounded once, for printing
    # (v1 fed the printed ln, root and gammas into the next step). The root is printed to four
    # figures, so that A times the printed root gives the printed log.
    x = (pr(E25_pr) - EMF[b]) / pr(two_pr)
    val.add(f"s92-p1-ln{key}", f(-x, 4))
    g = math.exp(x) / b
    g_pr = f(g, 4)                                          # four figures, so the shown steps check (N4)
    val.add(f"s92-p1-g{key}", g_pr)
    sq_pr = sig(math.sqrt(b), 4)
    val.add(f"s92-p1-sq{key}", sq_pr)
    lg = -pr(A_PR) * math.sqrt(b)
    val.add(f"s92-p1-lg{key}", f(-lg, 4))
    assert f(-lg, 4) == f(pr(A_PR) * pr(sq_pr), 4)
    gdh = 10 ** lg
    gdh_pr = f(gdh, 3)
    val.add(f"s92-p1-dh{key}", gdh_pr)
    val.add(f"s92-p1-dev{key}", sig(100 * abs(1 - gdh / g), 1))
    print("P1", b, x, g, g_pr, gdh_pr)

# P2: Delta_r H from E0 at 20.00 and 30.00 degC, two routes
Ed = dict(TAB)
t1, t2 = 20, 30
T1, T2 = t1 + T0, t2 + T0
val.add("s92-p2-t1", f(t1, 2))
val.add("s92-p2-t2", f(t2, 2))
val.add("s92-p2-T1", f(T1, 2))
val.add("s92-p2-T2", f(T2, 2))
val.add("s92-p2-E1", f(Ed[t1], 5))
val.add("s92-p2-E2", f(Ed[t2], 5))
gT1 = f(-FP * Ed[t1] / T1, 3)
gT2 = f(-FP * Ed[t2] / T2, 3)
val.add("s92-p2-gT1", gT1)
val.add("s92-p2-gT2", gT2)
iT1, iT2 = f(1e3 / T1, 5), f(1e3 / T2, 5)                   # 10^-3 K^-1
val.add("s92-p2-iT1", iT1)
val.add("s92-p2-iT2", iT2)
num = pr(gT2) - pr(gT1)
den = pr(iT2) - pr(iT1)
val.add("s92-p2-num", f(num, 3))
val.add("s92-p2-den", f(den, 5))
dH_gh = num / (den * 1e-3) / 1000
dH_gh_pr = f(dH_gh, 1)
val.add("s92-p2-dHgh", dH_gh_pr)
slope2 = (Ed[t2] - Ed[t1]) / (T2 - T1) * 1000              # mV/K
slope2_pr = f(slope2, 3)
val.add("s92-p2-dT", f(T2 - T1, 2))
val.add("s92-p2-slope", slope2_pr)
TdE2_pr = f(T * pr(slope2_pr) / 1000, 4)                   # V, to 0.1 mV (numbers N7)
val.add("s92-p2-TdE", TdE2_pr)
br2 = pr(E25_pr) - pr(TdE2_pr)
val.add("s92-p2-br", f(br2, 4))
dH_dt_pr = f(-FP * pr(f(br2, 4)) / 1000, 1)
val.add("s92-p2-dHdt", dH_dt_pr)
print("P2:", gT1, gT2, num, den, dH_gh_pr, slope2_pr, dH_dt_pr)

# P3: Fe3+(aq) + Ag(s) <=> Fe2+(aq) + Ag+(aq), start b(Fe3+) = 0.0500, nothing else dissolved
e3c = pr(EP["Fe32"]) - pr(EP["Ag"])
e3c_pr = f(e3c, 3)
val.add("s92-p3-E", e3c_pr)
lnK3_pr = f(pr(e3c_pr) / RTFP, 3)
val.add("s92-p3-lnK", lnK3_pr)
K3_pr = sig(math.exp(pr(lnK3_pr)), 2)
val.add("s92-p3-K", K3_pr)
b0 = 0.0500
val.add("s92-p3-b0", f(b0, 4))
for key, x in (("a", 0.0100), ("b", 0.0400)):
    Q = x * x / (b0 - x)
    Q_pr = sig(Q, 3)
    val.add(f"s92-p3-x{key}", f(x, 4))
    val.add(f"s92-p3-r{key}", f(b0 - x, 4))
    val.add(f"s92-p3-Q{key}", Q_pr)
    lnQ_pr = f(math.log(pr(Q_pr)), 3)
    val.add(f"s92-p3-lnQ{key}", lnQ_pr)
    val.add(f"s92-p3-mlnQ{key}", f(-pr(lnQ_pr), 3))
    val.add(f"s92-p3-EE{key}", f(pr(e3c_pr) - RTFP * pr(lnQ_pr), 3))
K3 = pr(K3_pr)
xe = (-K3 + math.sqrt(K3 * K3 + 4 * K3 * b0)) / 2
xe_pr = f(xe, 4)
val.add("s92-p3-xe", xe_pr)
val.add("s92-p3-disc", f(K3 * K3 + 4 * K3 * b0, 4))
val.add("s92-p3-4Kb", f(4 * K3 * b0, 4))
val.add("s92-p3-K2", f(K3 * K3, 4))
sqrt3_pr = f(math.sqrt(K3 * K3 + 4 * K3 * b0), 5)          # five decimals, so x follows (N8)
val.add("s92-p3-sqrt", sqrt3_pr)
assert f((-K3 + pr(sqrt3_pr)) / 2, 4) == xe_pr
val.add("s92-p3-re", f(b0 - pr(xe_pr), 4))
val.add("s92-p3-Qe", sig(pr(xe_pr) ** 2 / (b0 - pr(xe_pr)), 2))
val.add("s92-p3-pct", f(100 * pr(xe_pr) / b0, 0))
val.add("s92-p3-Kb", f(K3 * b0, 4))
print("P3:", e3c_pr, lnK3_pr, K3_pr, xe_pr)

# values are pasted into TeX: no comment or special characters (the {,} thousands group is allowed)
for key, text in val.items:
    t = text.replace("{,}", "")
    assert not any(c in t for c in "%#&_\\{}~$^"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
val.write()
for k, v in val.items:
    if not k.startswith("s92-fig"):
        print(k, v)
