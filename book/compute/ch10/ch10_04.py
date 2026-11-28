"""Section 10.4 Activation energy and the Arrhenius plot: every number, the figures and their data.

Writes compute/out/ch10_04.tex (values for the text, boxes, practice items, challenges, solutions,
alt text and long descriptions) and figures/ch10_04_plot.{pdf,svg,csv},
figures/ch10_04_curved.{pdf,svg,csv}.

Registry values used (registry/data.json, group kinetics; all IUPAC values from Atkinson et al.
2004/2006, the Berg points from Berg et al. 2024):
  OH_CH4: berg_2024_table (14 measurements, seven nominal temperatures for each of two methane
    canisters, A and B), berg_2024_arrhenius (the authors' fit), arrhenius_iupac (200-300 K),
    three_parameter_iupac (195-420 K), k_1234K_bott_cohen (measured, 1234 K), k_298_iupac.
  NO_O3: arrhenius_iupac (195-308 K), curvature_michael_1981.
  NO_O2_termolecular: arrhenius_iupac (270-600 K), k_minimum_T_olbregts.
  N2O4_dissociation: kinf_iupac; NO2_dimerization: kinf_iupac (independent of T).
  N2O5_dissociation: kinf_iupac, dH_r_iupac; NO2_NO3_association: kinf_iupac.
  species NO2, N2O4: JANAF dHf at 298.15 K, the one reaction enthalpy of N2O4 <=> 2 NO2 printed in
    this section (text and practice item), as in Section 8.2 (editor, 2026-11-13).
  constants k_B, N_A (R = k_B N_A).

Registry check (work/ch10/flags_registry.json), how this script handles the findings:
  N1 (N2O5 Kc_298 is a room-temperature value, not a ratio of rate constants): Kc_298_iupac is not
    used; the N2O5 energy balance uses the two kinf expressions only.
  N2 (the N2O5 half-life holds only with NO3 scavenged): no half-life is computed here; the
    dissociation rate constant kinf itself is used, as the elementary step it is.
  N3, N4, N5, N8: concern other sections' keys; not used here.
  N6 (the IUPAC A for OH + CH4 is 3% above its own three-parameter recipe): the conversion between
    the two forms is not shown; the Arrhenius line and the three-parameter curve are each computed
    from their own stored parameters, and the In practice box compares their ratios (3-4% apart).
  N7 (14 measurements at seven nominal temperatures per canister): the text says so.

Chapter rules (packet): gas-phase k in molecule units; values at 298 K are the stored preferred
values, ratios come from the expressions; printed results follow from printed inputs; 298 K, not
298.15 K, for IUPAC values.

Version 2 (PC-031, D24): the keys marked v2 in the comments carry unrounded intermediates and
print guard figures where the solution shows its steps.

Chosen conditions (not registry data, stated in the text as chosen): the interval 288-298 K for
the "doubling every 10 K" comparison (inside every evaluated range, unlike 298-308 K for the N2O5
and N2O4 expressions, which end at 300 K); 373-383 K for the same activation energy at a higher
temperature; 230 K as an upper-tropospheric temperature (In practice); the temperatures of the
practice items and challenges.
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
NA = DATA["constants"]["N_A"]["value"]
KIN = DATA["kinetics"]
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"
MINUS = "−"
F = float


def fx(x, d):
    """x with d decimal places, rounded half up."""
    q = Decimal(1).scaleb(-d)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def mant_exp(x, n):
    """x as (mantissa string with n significant figures, exponent) for a x 10^e."""
    e = int(math.floor(math.log10(abs(x))))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return sig(m, n), e


def sci(x, n):
    """float value of x rounded to n significant figures in a x 10^e form."""
    m, e = mant_exp(x, n)
    return F(m) * 10 ** e


def um(s):
    """Unicode minus sign for literal text (figures_and_accessibility.md section 5)."""
    return s.replace("-", MINUS)


def ulit(m, e):
    """Literal text of a x 10^e for alt text and long descriptions."""
    return f"{um(m)} × 10^{um(str(e))}"


val = Values("ch10_04")


def add_sci(key, x, n):
    m, e = mant_exp(x, n)
    val.add(key, m)
    val.add(key + "-exp", str(e))
    return m, e


s_R = val.add("s104-R", sig(R, 5))                     # 8.3145
RP = F(s_R)
T298 = 298.0
val.add("s104-T298", "298")
s_RT298 = val.add("s104-RT298", sig(RP * T298 / 1e3, 3))   # 2.48 kJ/mol
add_sci("s104-NA", NA, 4)                              # 6.022 x 10^23

# =====================================================================================
# OH + CH4: the Berg et al. measurements and an unweighted least-squares fit
# =====================================================================================
OHC = KIN["OH_CH4"]
ROWS = OHC["berg_2024_table"]["value"]
assert len(ROWS) == 14
TB = np.array([r["T"] for r in ROWS])
KB = np.array([r["k"] for r in ROWS]) * 1e-14          # cm3 molecule-1 s-1
KU = np.array([r["k_unc"] for r in ROWS]) * 1e-14
CAN = [r["canister"] for r in ROWS]
assert CAN.count("A") == 7 and CAN.count("B") == 7
val.add("s104-kexp", "-14")                             # the table's unit, 10^-14 cm3 molecule-1 s-1
val.add("s104-n5-Tref", "300")                          # reference temperature of the IUPAC forms
assert "(T/300 K)" in KIN["N2O5_dissociation"]["kinf_iupac"]["unit"].replace("(T/300 K)^n", "(T/300 K)")
val.add("s104-b-n", "14")
val.add("s104-b-nT", "seven")
val.add("s104-b-Tlo", fx(TB.min(), 1))                  # 284.4
val.add("s104-b-Thi", fx(TB.max(), 1))                  # 340.7
val.add("s104-b-Tlo0", fx(TB.min(), 0))                 # 284
val.add("s104-b-Thi0", fx(TB.max(), 0))                 # 341
i_lo, i_hi = int(TB.argmin()), int(TB.argmax())
assert CAN[i_lo] == "B" and CAN[i_hi] == "B"
s_blo_k = val.add("s104-b-klo", fx(KB[i_lo] * 1e14, 2))   # 0.48
s_bhi_k = val.add("s104-b-khi", fx(KB[i_hi] * 1e14, 2))   # 1.32
s_bratio = val.add("s104-b-ratio", sig(F(s_bhi_k) / F(s_blo_k), 2))   # 2.8 (0.48 has two figures)
val.add("s104-b-Tpct", sig(100 * (TB.max() / TB.min() - 1), 2))      # 20 percent warmer
# the mean speed of the molecules grows as the square root of T (Section 1.2)
val.add("s104-b-vpct", sig(100 * (math.sqrt(TB.max() / TB.min()) - 1), 1))   # 9 percent
val.add("s104-b-dT", fx(TB.max() - TB.min(), 0))                    # 56 K
# largest pair difference in nominal temperature between the canisters
pairs = sorted(zip([r["T"] for r in ROWS if r["canister"] == "A"],
                   [r["T"] for r in ROWS if r["canister"] == "B"]))
val.add("s104-b-dTmax", fx(max(abs(a - b) for a, b in pairs), 1))     # 1.6 K

slope, icpt = np.polyfit(1 / TB, np.log(KB), 1)
EoR_fit = -slope
A_fit = math.exp(icpt)
s_fEoR = val.add("s104-f-EoR", sig(EoR_fit, 4))         # 1721 K
s_fEa = val.add("s104-f-Ea", sig(RP * F(s_fEoR) / 1e3, 3))   # 14.3 kJ/mol
# the intercept ln A, and A from it; the standard error of ln A is about 0.12 (12 percent in A),
# so A gets two significant figures
s_flnA = val.add("s104-f-lnA", fx(icpt, 2))             # -26.90
val.add("s104-f-lnA-mag", s_flnA.lstrip("-"))
m_fA, e_fA = add_sci("s104-f-A", math.exp(F(s_flnA)), 2)   # 2.1 x 10^-12
# a fit weighted by the stated uncertainties (sigma of ln k = u_k/k), for the comparison of slopes
slope_w, _ = np.polyfit(1 / TB, np.log(KB), 1, w=KB / KU)
val.add("s104-f-EoRw", sig(-slope_w, 4))                # 1711 K
# the exponential factor at 298 K, from the printed E_a/R
add_sci("s104-f-boltz", math.exp(-F(s_fEoR) / T298), 2)  # 3.1 x 10^-3
val.add("s104-f-boltzpct", sig(100 * math.exp(-F(s_fEoR) / T298), 2))   # 0.31 percent
A_molar = F(m_fA) * 10 ** e_fA * NA / 1e3               # L mol-1 s-1, from the printed A
add_sci("s104-f-Amol", A_molar, 2)                      # 1.3 x 10^9
BA = OHC["berg_2024_arrhenius"]["value"]
val.add("s104-p-EoR", str(BA["E_over_R"]))              # 1706
val.add("s104-p-EoRu", str(BA["E_over_R_uncertainty"]))  # 35
m_pA, e_pA = mant_exp(BA["A"], 2)
val.add("s104-p-A", m_pA)                               # 2.0
val.add("s104-p-A-exp", str(e_pA))
val.add("s104-p-Au", sig(BA["A_uncertainty"] / 10 ** e_pA, 1))   # 0.2
val.add("s104-p-Tlo", str(BA["T_range"][0]))
val.add("s104-p-Thi", str(BA["T_range"][1]))
assert abs(F(s_fEoR) - BA["E_over_R"]) < BA["E_over_R_uncertainty"]
# reading the slope off Figure 1 by eye: two points on the line, two decimals in ln k
RX1, RX2 = 2.95, 3.50
val.add("s104-r-x1", fx(RX1, 2))
val.add("s104-r-x2", fx(RX2, 2))
s_ry1 = val.add("s104-r-y1", fx(icpt + slope * RX1 / 1e3, 2))       # -31.93
s_ry2 = val.add("s104-r-y2", fx(icpt + slope * RX2 / 1e3, 2))       # -32.88
s_rdy = val.add("s104-r-dy", fx(F(s_ry2) - F(s_ry1), 2))            # -0.95
s_rdx = val.add("s104-r-dx", fx(RX2 - RX1, 2))                      # 0.55
s_rsl = val.add("s104-r-sl", sig(F(s_rdy) / F(s_rdx), 3))           # -1.73
add_sci("s104-r-EoR", -F(s_rsl) * 1e3, 3)                           # 1.73 x 10^3 K
val.add("s104-r-dy-mag", s_rdy.lstrip("-"))
val.add("s104-r-sl-mag", s_rsl.lstrip("-"))
# residual scatter of the points about the line (percent, root mean square)
resid = np.log(KB) - (icpt + slope / TB)
val.add("s104-f-rms", sig(100 * math.sqrt(np.mean(resid ** 2)), 1))  # about 2 percent

# -------------------------------------------------------------------------------------
# Worked example: Ea from the two canister-A end points; A from the colder one
# -------------------------------------------------------------------------------------
ia = [i for i in range(14) if CAN[i] == "A"]
iA1 = min(ia, key=lambda i: TB[i])
iA2 = max(ia, key=lambda i: TB[i])
s_w_T1 = val.add("s104-w-T1", fx(TB[iA1], 1))           # 286.0
s_w_T2 = val.add("s104-w-T2", fx(TB[iA2], 1))           # 340.3
s_w_k1 = val.add("s104-w-k1", fx(KB[iA1] * 1e14, 2))    # 0.50
s_w_k2 = val.add("s104-w-k2", fx(KB[iA2] * 1e14, 2))    # 1.40
val.add("s104-w-u1", sig(100 * KU[iA1] / KB[iA1], 2))   # 4.0 percent
val.add("s104-w-u2", sig(100 * KU[iA2] / KB[iA2], 2))   # 5.0 percent
s_w_r = val.add("s104-w-r", sig(F(s_w_k2) / F(s_w_k1), 3))   # 2.80
s_w_ln = val.add("s104-w-ln", sig(math.log(F(s_w_r)), 4))    # 1.030
s_w_i1 = val.add("s104-w-i1", sig(1e3 / F(s_w_T1), 5))  # 3.4965 (x 10^-3 K-1)
s_w_i2 = val.add("s104-w-i2", sig(1e3 / F(s_w_T2), 5))  # 2.9386
val.add("s104-w-i-exp", "-3")                            # both inverse temperatures x 10^-3 K-1
m_wd, e_wd = mant_exp((F(s_w_i1) - F(s_w_i2)) * 1e-3, 4)
val.add("s104-w-d", m_wd)                               # 5.579 (1/T1 - 1/T2)
val.add("s104-w-d-exp", str(e_wd))                      # -4
s_w_EoR = val.add("s104-w-EoR", sig(F(s_w_ln) / (F(m_wd) * 10 ** e_wd), 4))   # 1846 K
s_w_Ea = val.add("s104-w-Ea", sig(RP * F(s_w_EoR) / 1e3, 3))                  # 15.3 kJ/mol
s_w_x1 = val.add("s104-w-x1", sig(F(s_w_EoR) / F(s_w_T1), 4))                 # 6.455
s_w_ex1 = val.add("s104-w-ex1", sig(math.exp(F(s_w_x1)), 3))                   # 636
m_wA, e_wA = add_sci("s104-w-A", F(s_w_k1) * 1e-14 * F(s_w_ex1), 2)            # 3.2 x 10^-12
val.add("s104-w-pct", sig(100 * (F(s_w_Ea) / F(s_fEa) - 1), 1))               # 7 percent
# how far the stated uncertainties can move ln(k2/k1): the sum of the two relative errors
add_sci("s104-w-inv", float(np.mean(1 / TB)), 1)          # 1/T of the data, about 3 x 10^-3 K-1
val.add("s104-w-lnu",sig(100 * (KU[iA1] / KB[iA1] + KU[iA2] / KB[iA2]) / F(s_w_ln), 1))  # 9 percent
# Your turn: the canister-B end points (the coldest and the warmest measurement)
s_y_ln = val.add("s104-y-ln", sig(math.log(F(s_bhi_k) / F(s_blo_k)), 4))       # 1.012
m_yd, e_yd = mant_exp(1 / TB.min() - 1 / TB.max(), 4)
val.add("s104-y-d", m_yd)                                                       # 5.810
val.add("s104-y-d-exp", str(e_yd))
# v2 (PC-031, D24): from the prompt's four values with the logarithm and 1/T1 - 1/T2 unrounded, and
# the comparison made between unrounded activation energies (1741.0 K against the fit's 1720.8 K)
y_EoR_full = (math.log(F(s_bhi_k) / F(s_blo_k))
              / (1 / F(fx(TB.min(), 1)) - 1 / F(fx(TB.max(), 1))))
s_y_EoR = val.add("s104-y-EoR", sig(y_EoR_full, 4))                              # 1741 K (v1: 1742 K)
s_y_Ea = val.add("s104-y-Ea", sig(RP * y_EoR_full / 1e3, 3))                     # 14.5 kJ/mol
val.add("s104-y-pct", sig(100 * (y_EoR_full / EoR_fit - 1), 2))                  # 1.2 percent above (v1: 1.4)
val.add("s104-w-Apct", sig(100 * (F(m_wA) * 10 ** e_wA / (F(m_fA) * 10 ** e_fA) - 1), 2))  # 54 percent

# =====================================================================================
# "Rates double every 10 K" (Common misconception): 288 K -> 298 K
# =====================================================================================
T1m, T2m = 288.0, 298.0
val.add("s104-m-T1", "288")
val.add("s104-m-T2", "298")
val.add("s104-m-step", fx(T2m - T1m, 0))                # the 10 K of the rule of thumb
val.add("s104-cstd", "1")                               # c° = 1 mol L-1 (standard concentration)
m_md, e_md = mant_exp(1 / T1m - 1 / T2m, 4)
val.add("s104-m-d", m_md)                               # 1.165 x 10^-4 K-1
val.add("s104-m-d-exp", str(e_md))
s_ln2 = val.add("s104-ln2", sig(math.log(2), 4))         # 0.6931
s_m_Ea = val.add("s104-m-Ea", sig(RP * F(s_ln2) / (F(m_md) * 10 ** e_md) / 1e3, 3))   # 49.5
D_md = F(m_md) * 10 ** e_md
NOO3 = KIN["NO_O3"]["arrhenius_iupac"]["value"]
# from the printed E_a of NO + O3 (s104-o-Ea, 10.9 kJ/mol)
val.add("s104-m-no", sig(math.exp(F(sig(RP * NOO3["E_over_R"] / 1e3, 3)) * 1e3 / RP * D_md), 3))
val.add("s104-m-oh", sig(math.exp(F(s_fEoR) * D_md), 3))              # 1.22
N5 = KIN["N2O5_dissociation"]["kinf_iupac"]["value"]


def k_n2o5(T):
    return N5["C"] * (T / 300) ** N5["n"] * math.exp(-N5["E_over_R"] / T)


assert N5["T_range"][0] <= T1m and T2m <= N5["T_range"][1]
val.add("s104-m-n5", sig(k_n2o5(T2m) / k_n2o5(T1m), 3))               # 3.65
# the same activation energy between 373 K and 383 K
val.add("s104-m-T3", "373")
val.add("s104-m-T4", "383")
val.add("s104-m-hot", sig(math.exp(F(s_m_Ea) * 1e3 / RP * (1 / 373.0 - 1 / 383.0)), 3))   # 1.52

# =====================================================================================
# General activation energy E_a = R T^2 dln k/dT, and the forms with a power of T
# =====================================================================================
def Ea_local(D, n, T):
    """E_a = R(D + nT) for k = C T^n exp(-D/T), in kJ/mol."""
    return R * (D + n * T) / 1e3


# N2O5 dissociation (kinf) and the NO2 + NO3 association (kinf): E_a at 298 K
s_n5_Eaf = val.add("s104-n5-Eaf", sig(Ea_local(N5["E_over_R"], N5["n"], T298), 3))   # 92.4
NA5 = KIN["NO2_NO3_association"]["kinf_iupac"]["value"]
s_n5_Ear = val.add("s104-n5-Ear", sig(Ea_local(NA5["E_over_R"], NA5["n"], T298), 2))  # 0.50
s_n5_dH = val.add("s104-n5-dH", fx(KIN["N2O5_dissociation"]["dH_r_iupac"]["value"], 1))   # 95.6
val.add("s104-n5-EoR", str(N5["E_over_R"]))   # 11080; used only inside \SI, which adds the comma
val.add("s104-n5-n", str(N5["n"]))                     # 0.1
val.add("s104-n5-nr", str(NA5["n"]))                   # 0.2
m_n5C, e_n5C = mant_exp(N5["C"], 2)
val.add("s104-n5-C", m_n5C)
val.add("s104-n5-C-exp", str(e_n5C))
m_n5Cr, e_n5Cr = mant_exp(NA5["C"], 2)
val.add("s104-n5-Cr", m_n5Cr)
val.add("s104-n5-Cr-exp", str(e_n5Cr))
s_n5_diff = val.add("s104-n5-diff", fx(F(s_n5_Eaf) - F(s_n5_Ear), 1))          # 91.9
s_n5_dU = val.add("s104-n5-dU", fx(F(s_n5_dH) - F(s_RT298), 1))                # 93.1
s_n5_res = val.add("s104-n5-res", fx(F(s_n5_dU) - F(s_n5_diff), 1))            # 1.2
val.add("s104-n5-respct", sig(100 * F(s_n5_res) / F(s_n5_dH), 1))              # 1 percent
val.add("s104-n5-RTp", sig(0.2 * F(s_RT298), 2))       # 0.2 RT = 0.50 (solution arithmetic)
s_n5_nT = val.add("s104-n5-nT", fx(N5["n"] * T298, 1))  # 0.1 T = 29.8 K
s_n5_sum = val.add("s104-n5-sum", fx(N5["E_over_R"] + F(s_n5_nT), 1))   # 11109.8 K
assert abs(F(s_n5_Eaf) - F(sig(RP * F(s_n5_sum) / 1e3, 3))) < 1e-9
s_n5_nTr = val.add("s104-n5-nTr", fx(NA5["n"] * T298, 1))   # 0.2 T = 59.6 K
assert abs(F(s_n5_Ear) - F(sig(RP * F(s_n5_nTr) / 1e3, 2))) < 1e-9

# =====================================================================================
# E_a,f - E_a,r for N2O4 <=> 2 NO2 (text, after the Derivation)
# =====================================================================================
N4 = KIN["N2O4_dissociation"]["kinf_iupac"]["value"]
N4r = KIN["NO2_dimerization"]["kinf_iupac"]["value"]
assert N4["n"] == 0 and N4r["n"] == 0 and N4r["E_over_R"] == 0
val.add("s104-n4-EoR", str(N4["E_over_R"]))            # 6460
m_n4C, e_n4C = mant_exp(N4["C"], 3)
val.add("s104-n4-C", m_n4C)                            # 1.15
val.add("s104-n4-C-exp", str(e_n4C))                   # 16
val.add("s104-n4-Tlo", str(N4["T_range"][0]))          # 250
val.add("s104-n4-Thi", str(N4["T_range"][1]))          # 300
val.add("s104-n4-rTlo", str(N4r["T_range"][0]))
val.add("s104-n4-rThi", str(N4r["T_range"][1]))
m_n4kr, e_n4kr = mant_exp(N4r["C"], 2)
val.add("s104-n4-kr", m_n4kr)                          # 1.0
val.add("s104-n4-kr-exp", str(e_n4kr))                 # -12
s_n4_Eaf = val.add("s104-n4-Eaf", sig(RP * N4["E_over_R"] / 1e3, 3))          # 53.7
# One reaction enthalpy for N2O4 <=> 2 NO2 in the whole section (text and practice item): the
# JANAF value from formation enthalpies, which Section 8.2 uses for the same reaction, at 0.1 kJ/mol
# (formatting.md section 7). The IUPAC data-sheet header (dH_r_iupac, 57.3) is not printed.
dH_n4_janaf = 2 * species("NO2", "dHf_298_g") - species("N2O4", "dHf_298_g")      # 57.11
s_n4_dH = val.add("s104-n4-dH", fx(dH_n4_janaf, 1))                            # 57.1
s_n4_dU = val.add("s104-n4-dU", fx(F(s_n4_dH) - F(s_RT298), 1))                # 54.6
val.add("s104-n4-res", fx(F(s_n4_dU) - F(s_n4_Eaf), 1))                        # 0.9
val.add("s104-n4-gap", fx(F(s_n4_dH) - F(s_n4_Eaf), 1))                        # 3.4
val.add("s104-n4-rel", sig(RP * 500 / 1e3, 2))          # reliability E/R +/-500 K -> 4.2 kJ/mol
assert "E/R = +/-500 K" in KIN["N2O4_dissociation"]["kinf_iupac"]["conditions"]
val.add("s104-n4-relK", "500")

# =====================================================================================
# Curved plots: OH + CH4 from 200 K to 1234 K; NO + O3; 2 NO + O2
# =====================================================================================
ARR = OHC["arrhenius_iupac"]["value"]
TP = OHC["three_parameter_iupac"]["value"]
HT = OHC["k_1234K_bott_cohen"]["value"]


def k_arr(T, p=ARR):
    return p["A"] * math.exp(-p["E_over_R"] / T)


def k_3p(T):
    return TP["C"] * T ** TP["n"] * math.exp(-TP["D"] / T)


val.add("s104-c-Arr-EoR", str(ARR["E_over_R"]))          # 1690
m_cA, e_cA = mant_exp(ARR["A"], 3)
val.add("s104-c-Arr-A", m_cA)                            # 1.85
val.add("s104-c-Arr-A-exp", str(e_cA))
val.add("s104-c-Arr-Tlo", str(ARR["T_range"][0]))        # 200
val.add("s104-c-Arr-Thi", str(ARR["T_range"][1]))        # 300
m_cC, e_cC = mant_exp(TP["C"], 3)
val.add("s104-c-3p-C", m_cC)                             # 1.85
val.add("s104-c-3p-C-exp", str(e_cC))                    # -20
val.add("s104-c-3p-n", str(TP["n"]))                     # 2.82
val.add("s104-c-3p-D", str(TP["D"]))                     # 987
val.add("s104-c-3p-Tlo", str(TP["T_range"][0]))          # 195
val.add("s104-c-3p-Thi", str(TP["T_range"][1]))          # 420
val.add("s104-c-Tlow", "250")
val.add("s104-c-Ea250", sig(Ea_local(TP["D"], TP["n"], 250.0), 3))            # 14.1
val.add("s104-c-Ea298", sig(Ea_local(TP["D"], TP["n"], T298), 3))             # 15.2
val.add("s104-c-Ea1234", sig(Ea_local(TP["D"], TP["n"], HT["T"]), 3))         # 37.1
val.add("s104-c-Thigh", str(HT["T"]))                    # 1234
val.add("s104-c-Thighu", str(HT["T_uncertainty"]))       # 15
m_hk, e_hk = mant_exp(HT["k"], 2)
val.add("s104-c-khigh", m_hk)                            # 4.3
val.add("s104-c-khigh-exp", str(e_hk))                   # -12
val.add("s104-c-khighu", sig(HT["k_uncertainty"] / 10 ** e_hk, 1))           # 0.9
add_sci("s104-c-k3p", k_3p(HT["T"]), 3)                  # 4.34 x 10^-12
add_sci("s104-c-kline", k_arr(HT["T"]), 3)               # 4.70 x 10^-13
val.add("s104-c-over", sig(HT["k"] / sci(k_arr(HT["T"]), 3), 2))             # 9.1
val.add("s104-c-Ea-arr", sig(RP * ARR["E_over_R"] / 1e3, 3))                 # 14.1 (IUPAC line)
# NO + O3
CUR = KIN["NO_O3"]["curvature_michael_1981"]["value"]
val.add("s104-o-EoR", str(NOO3["E_over_R"]))             # 1310
m_oA, e_oA = mant_exp(NOO3["A"], 2)
val.add("s104-o-A", m_oA)
val.add("s104-o-A-exp", str(e_oA))
val.add("s104-o-Tlo", str(NOO3["T_range"][0]))           # 195
val.add("s104-o-Thi", str(NOO3["T_range"][1]))           # 308
val.add("s104-o-Ea", sig(RP * NOO3["E_over_R"] / 1e3, 3))                    # 10.9
val.add("s104-o-EoR1", str(CUR["E_over_R_195_260K"]))    # 1258
val.add("s104-o-EoR2", str(CUR["E_over_R_260_369K"]))    # 1656
val.add("s104-o-Ea1", sig(RP * CUR["E_over_R_195_260K"] / 1e3, 3))           # 10.5
val.add("s104-o-Ea2", sig(RP * CUR["E_over_R_260_369K"] / 1e3, 3))           # 13.8
# the reverse barrier of NO + O3 (a single step with Delta nu_g = 0): Ea,r = Ea,f - dH_r
s_o_dH = val.add("s104-o-dH", fx(KIN["NO_O3"]["dH_r_iupac"]["value"], 1))     # -199.8
# E/R of NO + O3 is reliable to about +/-200 K (+/-1.7 kJ/mol), so the sum gets three figures
s_o_Ear = val.add("s104-o-Ear", sig(F(sig(RP * NOO3["E_over_R"] / 1e3, 3)) - F(s_o_dH), 3))  # 211
val.add("s104-o-dH-mag", s_o_dH.lstrip("-"))
val.add("s104-o-ff", sig(math.exp(-F(sig(RP * NOO3["E_over_R"] / 1e3, 3)) * 1e3 / (RP * T298)), 2))  # 0.012
m_ofr, e_ofr = mant_exp(math.exp(-F(s_o_Ear) * 1e3 / (RP * T298)), 1)
val.add("s104-o-fr", m_ofr)                                                   # 1 x 10^-37
val.add("s104-o-fr-exp", str(e_ofr))
val.add("s104-o-T1", "195")
val.add("s104-o-T2", "260")
val.add("s104-o-T3", "369")
assert "195-260 K" in KIN["NO_O3"]["curvature_michael_1981"]["conditions"]
assert "260-369 K" in KIN["NO_O3"]["curvature_michael_1981"]["conditions"]
# 2 NO + O2
NOO2 = KIN["NO_O2_termolecular"]["arrhenius_iupac"]["value"]
val.add("s104-t-EoR", str(-NOO2["E_over_R"]))            # 530 (printed exp(+530 K/T))
m_tA, e_tA = mant_exp(NOO2["A"], 2)
val.add("s104-t-A", m_tA)                                # 3.3
val.add("s104-t-A-exp", str(e_tA))                       # -39
s_t_Ea = val.add("s104-t-Ea", sig(RP * NOO2["E_over_R"] / 1e3, 3))           # -4.41
val.add("s104-t-Ea-mag", s_t_Ea.lstrip("-"))
val.add("s104-t-Tlo", str(NOO2["T_range"][0]))           # 270
val.add("s104-t-Thi", str(NOO2["T_range"][1]))           # 600
val.add("s104-t-Tmin", str(KIN["NO_O2_termolecular"]["k_minimum_T_olbregts"]["value"]))   # 600

# =====================================================================================
# In practice: OH + CH4 in the cold upper troposphere (230 K) against 298 K
# =====================================================================================
TC = 230.0
assert ARR["T_range"][0] <= TC <= ARR["T_range"][1]
val.add("s104-i-T", "230")
add_sci("s104-i-k", k_arr(TC), 3)                        # 1.19 x 10^-15
r_arr = k_arr(T298) / k_arr(TC)
r_3p = k_3p(T298) / k_3p(TC)
val.add("s104-i-ratio", sig(r_arr, 2))                   # 5.3
val.add("s104-i-ratio3", sig(r_3p, 2))                   # 5.5
val.add("s104-i-pct", sig(100 * abs(r_3p / r_arr - 1), 1))   # 3 percent
m_k298, e_k298 = mant_exp(OHC["k_298_iupac"]["value"], 2)
val.add("s104-i-k298", m_k298)                           # 6.4
val.add("s104-i-k298-exp", str(e_k298))                  # -15
val.add("s104-i-rel", "0.08")                            # reliability of log k at 298 K
val.add("s104-i-relpct", sig(100 * (10 ** 0.08 - 1), 2))  # a factor 10^0.08: 20 percent
assert "log k = +/-0.08" in OHC["k_298_iupac"]["conditions"]

# =====================================================================================
# Practice items
# =====================================================================================
# P1 NO + O3: k at 220 K and 300 K from the evaluated expression; Ea, A; k at 260 K
P1T1, P1T2, P1T3 = 220.0, 300.0, 260.0
val.add("s104-e1-T1", "220")
val.add("s104-e1-T2", "300")
val.add("s104-e1-T3", "260")
m_e1k1, e_e1k1 = add_sci("s104-e1-k1", k_arr(P1T1, NOO3), 3)      # 3.63 x 10^-15
m_e1k2, e_e1k2 = add_sci("s104-e1-k2", k_arr(P1T2, NOO3), 3)      # 1.78 x 10^-14
k1p, k2p = F(m_e1k1) * 10 ** e_e1k1, F(m_e1k2) * 10 ** e_e1k2
s_e1r = val.add("s104-e1-r", sig(k2p / k1p, 4))                   # 4.904
s_e1ln = val.add("s104-e1-ln", sig(math.log(F(s_e1r)), 4))         # 1.590
m_e1d, e_e1d = mant_exp(1 / P1T1 - 1 / P1T2, 4)
val.add("s104-e1-d", m_e1d)                                        # 1.212 x 10^-3
val.add("s104-e1-d-exp", str(e_e1d))
s_e1EoR = val.add("s104-e1-EoR", sig(F(s_e1ln) / (F(m_e1d) * 10 ** e_e1d), 4))   # 1312
val.add("s104-e1-Ea", sig(RP * F(s_e1EoR) / 1e3, 3))               # 10.9
s_e1x = val.add("s104-e1-x", sig(F(s_e1EoR) / P1T2, 4))            # 4.373
s_e1ex = val.add("s104-e1-ex", sig(math.exp(F(s_e1x)), 4))         # 79.30
m_e1A, e_e1A = add_sci("s104-e1-A", k2p * F(s_e1ex), 3)            # 1.41 x 10^-12
s_e1x3 = val.add("s104-e1-x3", sig(F(s_e1EoR) / P1T3, 4))          # 5.046
m_e1e3, e_e1e3 = mant_exp(math.exp(-F(s_e1x3)), 4)
val.add("s104-e1-e3", m_e1e3)
val.add("s104-e1-e3-exp", str(e_e1e3))
add_sci("s104-e1-k3", F(m_e1A) * 10 ** e_e1A * F(m_e1e3) * 10 ** e_e1e3, 3)   # 9.07 x 10^-15

# P2 N2O5 dissociation (high-pressure limit): factor between 273 K and 298 K from Ea = 92.4
P2T1 = 273.0
val.add("s104-e2-T1", "273")
m_e2d, e_e2d = mant_exp(1 / P2T1 - 1 / T298, 4)
val.add("s104-e2-d", m_e2d)                                        # 3.073 x 10^-4
val.add("s104-e2-d-exp", str(e_e2d))
m_e2E, e_e2E = add_sci("s104-e2-EoR", F(s_n5_Eaf) * 1e3 / RP, 4)  # 1.111 x 10^4 K
s_e2x = val.add("s104-e2-x", sig(F(m_e2E) * 10 ** e_e2E * F(m_e2d) * 10 ** e_e2d, 4))   # 3.414
s_e2f = val.add("s104-e2-f", sig(math.exp(F(s_e2x)), 3))           # 30.4
val.add("s104-e2-fx", sig(k_n2o5(T298) / k_n2o5(P2T1), 3))         # from the full expression

# P3 the activation energy that doubles k between 310 K and 320 K
P3T1, P3T2 = 310.0, 320.0
val.add("s104-e3-T1", "310")
val.add("s104-e3-T2", "320")
m_e3d, e_e3d = mant_exp(1 / P3T1 - 1 / P3T2, 4)
val.add("s104-e3-d", m_e3d)                                        # 1.008 x 10^-4
val.add("s104-e3-d-exp", str(e_e3d))
s_e3Ea = val.add("s104-e3-Ea", sig(RP * F(s_ln2) / (F(m_e3d) * 10 ** e_e3d) / 1e3, 3))   # 57.2
val.add("s104-e3-pct", sig(100 * (F(s_e3Ea) / F(s_m_Ea) - 1), 2))  # 16 percent more
# 1/T1 - 1/T2 is close to (T2 - T1)/T^2 at the mean temperature
val.add("s104-e3-ratio", sig((F(m_md) * 10 ** e_md) / (F(m_e3d) * 10 ** e_e3d), 3))   # 1.16

# P4 d ln k/dT at 298 K for OH + CH4 (fit) and d ln K/dT for N2O4 <=> 2 NO2 (JANAF, Section 8.2)
s_e4oh = val.add("s104-e4-oh", sig(100 * F(s_fEa) * 1e3 / (RP * T298 ** 2), 2))   # 1.9 %/K
s_e4n4 = val.add("s104-e4-n4", sig(100 * F(s_n4_dH) * 1e3 / (RP * T298 ** 2), 2))  # 7.7 %/K
val.add("s104-e4-dbl-oh", sig(math.log(2) / (F(s_e4oh) / 100), 2))                # 36 K
val.add("s104-e4-dbl-n4", sig(math.log(2) / (F(s_e4n4) / 100), 2))                # 9.0 K
WORDS = {"2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven",
         "8": "eight", "9": "nine"}
val.add("s104-e4-ratio", WORDS[sig(F(s_e4n4) / F(s_e4oh), 1)])                   # four

# P5 N2O5: Ea,f - Ea,r against dH - RT (the s104-n5-* values above)

# P6 2 NO + O2: the factor by which k falls between 298 K and 400 K
P6T = 400.0
val.add("s104-e6-T2", "400")
m_e6d, e_e6d = mant_exp(1 / P6T - 1 / T298, 4)
val.add("s104-e6-d", m_e6d.lstrip("-"))                            # 8.557 x 10^-4 (negative)
val.add("s104-e6-d-exp", str(e_e6d))
s_e6x = val.add("s104-e6-x", sig(-NOO2["E_over_R"] * F(m_e6d) * 10 ** e_e6d, 4))   # -0.4535
val.add("s104-e6-x-mag", s_e6x.lstrip("-"))
s_e6f = val.add("s104-e6-f", sig(math.exp(F(s_e6x)), 3))           # 0.635
val.add("s104-e6-pct", sig(100 * (1 - math.exp(F(s_e6x))), 2))     # 36 percent lower

# =====================================================================================
# Challenges
# =====================================================================================
# C1 the three-parameter form: local Ea at 298 K and 800 K, k at 800 K from both forms
TC1 = 800.0
val.add("s104-p1-T", "800")
s_p1_sum = val.add("s104-p1-sum", fx(TP["D"] + TP["n"] * TC1, 0))               # 3243 K
val.add("s104-p1-Ea", sig(RP * F(s_p1_sum) / 1e3, 3))                            # 27.0
s_p1_sum298 = val.add("s104-p1-sum298", fx(TP["D"] + TP["n"] * T298, 0))         # 1827 K
val.add("s104-p1-Ea298", sig(RP * F(s_p1_sum298) / 1e3, 3))                      # 15.2
m_p1k3, e_p1k3 = add_sci("s104-p1-k3p", k_3p(TC1), 3)                             # 8.29 x 10^-13
m_p1kl, e_p1kl = add_sci("s104-p1-kline", k_arr(TC1), 3)                          # 2.24 x 10^-13
val.add("s104-p1-ratio", sig((F(m_p1k3) * 10 ** e_p1k3) / (F(m_p1kl) * 10 ** e_p1kl), 3))   # 3.70
val.add("s104-p1-agree", "12")                          # three-parameter form within 12% at 800 K
assert "within 12% of the measured k at 800 K" in OHC["three_parameter_iupac"]["conditions"]
# intermediate factors of k_3p(800 K) for the solution
m_p1pow, e_p1pow = add_sci("s104-p1-pow", TC1 ** TP["n"], 4)                     # 1.537 x 10^8
s_p1_ex = val.add("s104-p1-ex", sig(math.exp(-TP["D"] / TC1), 4))                # 0.2912
s_p1_exl = val.add("s104-p1-exl", sig(math.exp(-ARR["E_over_R"] / TC1), 4))      # 0.1210
# why the evaluated form gives 15.2 kJ/mol at 298 K and the fit of Figure 1 14.3 (solution, part b):
# the difference of the printed values, and how closely the two agree in k itself at 298 K
val.add("s104-p1-dEa", fx(F(sig(Ea_local(TP["D"], TP["n"], T298), 3)) - F(s_fEa), 1))   # 0.9
val.add("s104-p1-k298pct", sig(100 * abs(k_3p(T298) / (A_fit * math.exp(-EoR_fit / T298)) - 1), 1))

# C2 two-point activation energies from neighboring canister-A temperatures
rowsA = sorted([(TB[i], KB[i]) for i in ia])
pair_vals = []
for j, ((Ta, ka), (Tb, kb)) in enumerate(zip(rowsA[:-1], rowsA[1:]), start=1):
    sTa, sTb = fx(Ta, 1), fx(Tb, 1)
    ska, skb = fx(ka * 1e14, 2), fx(kb * 1e14, 2)
    ea = RP * math.log(F(skb) / F(ska)) / (1 / F(sTa) - 1 / F(sTb)) / 1e3
    s_ea = sig(ea, 3)
    pair_vals.append(F(s_ea))
    val.add(f"s104-p2-T{j}", sTa)
    val.add(f"s104-p2-k{j}", ska)
    val.add(f"s104-p2-Ea{j}", s_ea)
val.add("s104-p2-T7", fx(rowsA[-1][0], 1))
val.add("s104-p2-k7", fx(rowsA[-1][1] * 1e14, 2))
val.add("s104-p2-min", sig(min(pair_vals), 3))
val.add("s104-p2-max", sig(max(pair_vals), 3))
# mean of the six printed values, rounded half up (Decimal, so 15.55 gives 15.6)
mean_dec = sum(Decimal(sig(v, 3)) for v in pair_vals) / Decimal(len(pair_vals))
val.add("s104-p2-mean", str(mean_dec.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)))
# the stated relative uncertainties of the seven canister-A points: their range
urelA = [100 * KU[i] / KB[i] for i in ia]
val.add("s104-p2-ulo", sig(min(urelA), 2))                                       # 4.0
val.add("s104-p2-uhi", sig(max(urelA), 2))                                       # 5.1
s_p2_ue = val.add("s104-p2-ue", sig(max(urelA), 1))                              # about 5 percent
# the shortest step in ln k between neighbors, and how much a 5 percent error moves it
dln = [math.log(rowsA[j + 1][1] / rowsA[j][1]) for j in range(6)]
s_p2_dlnmin = val.add("s104-p2-dlnmin", sig(min(dln), 2))                       # 0.12
s_p2_dlnerr = val.add("s104-p2-dlnerr", sig(math.log(1 + F(s_p2_ue) / 100), 1))  # 0.05
val.add("s104-p2-dlnpct", sig(100 * F(s_p2_dlnerr) / F(s_p2_dlnmin), 1))         # 40 percent
val.add("s104-p2-dT", fx(np.mean(np.diff([r[0] for r in rowsA])), 1))           # about 9 K
# fit to the seven canister-A points alone
sA, bA = np.polyfit(1 / np.array([r[0] for r in rowsA]), np.log([r[1] for r in rowsA]), 1)
val.add("s104-p2-fitA", sig(RP * -sA / 1e3, 3))

# Practice item: E_a and A from a line on an Arrhenius plot (canister B alone, slope and intercept)
ib = [i for i in range(14) if CAN[i] == "B"]
sB, bB = np.polyfit(1000.0 / TB[ib], np.log(KB[ib]), 1)  # slope per unit of 1000 K/T
SX1, SX2 = 2.90, 3.55                                   # the ends of the axis of Figure 1
s_sx1 = val.add("s104-sl-x1", fx(SX1, 2))
s_sx2 = val.add("s104-sl-x2", fx(SX2, 2))
s_sy1 = val.add("s104-sl-y1", fx(bB + sB * SX1, 3))
s_sy2 = val.add("s104-sl-y2", fx(bB + sB * SX2, 3))
s_sdy = val.add("s104-sl-dy", fx(F(s_sy2) - F(s_sy1), 3))
val.add("s104-sl-dy-mag", s_sdy.lstrip("-"))
s_sdx = val.add("s104-sl-dx", fx(F(s_sx2) - F(s_sx1), 2))
# v2 (PC-031, D24): the slope printed with one guard figure (-1.706, v1 -1.71), so that the printed
# product m x1 in (b) reproduces from the printed slope
s_ssl = val.add("s104-sl-sl", sig(F(s_sdy) / F(s_sdx), 4))                     # per unit of the axis
val.add("s104-sl-sl-mag", s_ssl.lstrip("-"))
# v2 (PC-031, D24): the slope is carried unrounded from the prompt's two points into E_a/R, the
# product m x1 and the intercept, rather than its printed three figures
sl_full = F(s_sdy) / F(s_sdx)
m_sE, e_sE = add_sci("s104-sl-EoR", -sl_full * 1000.0, 3)                       # x 10^3 K
s_sEa = val.add("s104-sl-Ea", sig(RP * -sl_full * 1000.0 / 1e3, 3))
# intercept at 1000 K/T = 0: b = y1 - slope x1
s_sprod = val.add("s104-sl-prod", fx(sl_full * F(s_sx1), 3))                    # slope x x1, -4.948 (v1: -4.96); three decimals avoid a rounding tie in the sum (numbers N3)
val.add("s104-sl-prod-mag", s_sprod.lstrip("-"))
sb_full = F(s_sy1) - sl_full * F(s_sx1)
s_sb = val.add("s104-sl-b", fx(sb_full, 2))                                     # -26.96 (v1: -26.95)
val.add("s104-sl-b-mag", s_sb.lstrip("-"))
add_sci("s104-sl-A", math.exp(sb_full), 2)
assert F(s_sprod) < 0 and F(s_sb) < 0

# =====================================================================================
# Figures (matplotlib)
# =====================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XS = 1000.0
val.add("s104-fig-xs", "1000")
YLAB = "Rate constant,\nln[$k$/(cm$^3$ molecule$^{-1}$ s$^{-1}$)]"

# ---- Figure 1: the Arrhenius plot of the Berg measurements -----------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.75))
X1 = (2.90, 3.55)
xl = np.linspace(X1[0], X1[1], 50)
ax.plot(xl, icpt + slope * xl / XS, color=GARNET, lw=1.3, zorder=2)
# v2 (PC-681): a large open circle for canister A and a small open square for canister B, so that
# both stay visible where the pairs nearly coincide (331 K and 312 K), also in grayscale
for c, mk, col, size, z in (("A", "o", BLUE, 6.2, 3), ("B", "s", DGOLD, 3.4, 4)):
    sel = [i for i in range(14) if CAN[i] == c]
    x = XS / TB[sel]
    y = np.log(KB[sel])
    yerr = KU[sel] / KB[sel]
    ax.errorbar(x, y, yerr=yerr, fmt=mk, ms=size, color=col, mfc="white", mec=col, mew=0.9,
                elinewidth=0.7, capsize=0, zorder=z)
ax.text(3.08, -31.98, "least-squares line", color=GARNET, fontsize=8, ha="left", va="center")
ax.text(3.00, -32.82, "circles: canister A\nsquares: canister B", fontsize=8, ha="left",
        va="center", linespacing=1.3)
Y1 = (-33.2, -31.7)
ax.set_xlim(*X1)
ax.set_ylim(*Y1)
ax.set_xlabel("Inverse temperature, 1000 K/$T$")
ax.set_ylabel(YLAB)
top = ax.secondary_xaxis("top", functions=(lambda x: x, lambda x: x))
TT1 = [290, 300, 310, 320, 330, 340]
top.set_xticks([XS / T for T in TT1])
top.set_xticklabels([str(T) for T in TT1])
top.set_xlabel("Temperature, $T$/K")
top.tick_params(direction="in", color=SLATE, labelcolor=SLATE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_04_plot." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch10_04_plot.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Canister", "Temperature/K", "1000 K/T",
                "k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), measured",
                "Uncertainty of k/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹)",
                "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured",
                "ln[k/(cm³ molecule⁻¹ s⁻¹)], least-squares line"])
    for i in sorted(range(14), key=lambda i: (CAN[i], -TB[i])):
        w.writerow([CAN[i], fx(TB[i], 1), fx(XS / TB[i], 4), fx(KB[i] * 1e14, 2),
                    fx(KU[i] * 1e14, 2), fx(math.log(KB[i]), 3), fx(icpt + slope / TB[i], 3)])
val.add("s104-fig1-alt", (
    "Graph of ln k against 1/T for OH + CH4: fourteen measured points fall close to a straight "
    "line whose slope gives the activation energy."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
y_lo_line = icpt + slope / TB.min()
y_hi_line = icpt + slope / TB.max()
val.add("s104-fig1-long", (
    f"The horizontal axis is the inverse temperature, 1000 kelvin divided by T, from {X1[0]:.2f} to "
    f"{X1[1]:.2f}; a scale along the top gives the temperature itself, from {TT1[0]} to {TT1[-1]} "
    f"kelvin. The vertical axis is the natural logarithm of the rate constant k of OH + CH4 in cubic "
    f"centimeters per molecule per second, from {um(str(Y1[0]))} to {um(str(Y1[1]))}. Fourteen measured "
    f"points, seven with methane from canister A (large open circles) and seven from canister B "
    f"(small open squares), lie at seven nominal temperatures between {fx(TB.min(), 1)} and {fx(TB.max(), 1)} "
    f"kelvin, each with a short vertical error bar. They fall along a straight least-squares line "
    f"that rises from {um(fx(y_lo_line, 2))} at the coldest point (right) to {um(fx(y_hi_line, 2))} "
    f"at the warmest (left); its slope is {um(fx(-EoR_fit / XS, 3))} per unit of the axis, that is "
    f"{um(sig(-EoR_fit, 4))} kelvin. The points scatter about the line by about {sig(100 * math.sqrt(np.mean(resid ** 2)), 1)} "
    f"percent in k."))

# ---- Figure 2: a plot that curves --------------------------------------------------------
fig, ax = plt.subplots(figsize=(3.25, 2.75))
X2 = (0.7, 5.15)
T_curve = np.linspace(196.0, 1300.0, 400)
x_c = XS / T_curve
ax.plot(x_c, [math.log(k_3p(T)) for T in T_curve], color=GARNET, lw=1.4, zorder=3)
x_line = np.linspace(X2[0], X2[1], 50)
ax.plot(x_line, [math.log(ARR["A"]) - ARR["E_over_R"] * x / XS for x in x_line], color=BLUE,
        lw=1.2, ls=(0, (5, 2)), zorder=2)
xh = XS / HT["T"]
ax.errorbar([xh], [math.log(HT["k"])],
            yerr=[[math.log(HT["k"]) - math.log(HT["k"] - HT["k_uncertainty"])],
                  [math.log(HT["k"] + HT["k_uncertainty"]) - math.log(HT["k"])]],
            fmt="s", ms=3.2, color=NAVY, mfc="white", mec=NAVY, mew=0.9, elinewidth=0.9,
            capsize=2.2, capthick=0.9, zorder=4)
ax.axvspan(XS / ARR["T_range"][1], XS / ARR["T_range"][0], color="#E7DCC4", lw=0, zorder=0)
ax.text(1.03, -25.95, f"measured, {HT['T']} K", color=NAVY, fontsize=8, ha="left", va="center")
ax.text(1.55, -27.25, "three-parameter\nexpression", color=GARNET, fontsize=8, ha="left",
        va="center", linespacing=1.2)
ax.text(0.8, -31.45, "Arrhenius line,\nextended", color=BLUE, fontsize=8, ha="left",
        va="center", linespacing=1.2)
ax.text(XS / 250.0, -26.4, "range of\nthe line", fontsize=7.5, ha="center", va="center",
        linespacing=1.2)
Y2 = (-36.2, -25.2)
ax.set_xlim(*X2)
ax.set_ylim(*Y2)
ax.set_xlabel("Inverse temperature, 1000 K/$T$")
ax.set_ylabel(YLAB)
top = ax.secondary_xaxis("top", functions=(lambda x: x, lambda x: x))
TT2 = [200, 300, 500, 1000]
top.set_xticks([XS / T for T in TT2])
top.set_xticklabels([str(T) for T in TT2])
top.set_xlabel("Temperature, $T$/K")
top.tick_params(direction="in", color=SLATE, labelcolor=SLATE)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch10_04_curved." + ext))
plt.close(fig)
TCSV = [200, 250, 300, 350, 400, 500, 600, 800, 1000, 1234]
with open(os.path.join(FIG, "ch10_04_curved.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "1000 K/T",
                f"ln[k/(cm³ molecule⁻¹ s⁻¹)], three-parameter expression "
                f"({TP['T_range'][0]}–{TP['T_range'][1]} K), extended",
                f"ln[k/(cm³ molecule⁻¹ s⁻¹)], Arrhenius line "
                f"({ARR['T_range'][0]}–{ARR['T_range'][1]} K), extended",
                "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured",
                "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, lower end of error bar",
                "ln[k/(cm³ molecule⁻¹ s⁻¹)], measured, upper end of error bar",
                "Local activation energy/(kJ mol⁻¹), three-parameter"])
    # v2 (PC-835): the plotted error-bar ends of the measured point, ln(k - u) and ln(k + u)
    for T in TCSV:
        meas = fx(math.log(HT["k"]), 2) if T == HT["T"] else ""
        mlo = fx(math.log(HT["k"] - HT["k_uncertainty"]), 2) if T == HT["T"] else ""
        mhi = fx(math.log(HT["k"] + HT["k_uncertainty"]), 2) if T == HT["T"] else ""
        w.writerow([str(T), fx(XS / T, 4), fx(math.log(k_3p(T)), 2), fx(math.log(k_arr(T)), 2), meas,
                    mlo, mhi, fx(Ea_local(TP["D"], TP["n"], T), 1)])
TA0, TA1 = ARR["T_range"]
val.add("s104-fig2-alt", (
    f"Graph of ln k against 1/T for OH + CH4 from {TA0} to {HT['T']} K: the evaluated curve bends "
    f"upward, far above the extended straight line."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s104-fig2-long", (
    f"The horizontal axis is the inverse temperature, 1000 kelvin divided by T, from {X2[0]} to "
    f"{X2[1]}; a scale along the top marks {', '.join(str(T) for T in TT2[:-1])}, and {TT2[-1]} "
    f"kelvin. The vertical axis is "
    f"the natural logarithm of the rate constant k of OH + CH4 in cubic centimeters per molecule "
    f"per second, from {um(str(Y2[0]))} to {um(str(Y2[1]))}. A shaded band marks {TA0} to {TA1} "
    f"kelvin, the range of the evaluated Arrhenius expression. Its straight line (dashed) runs from "
    f"{um(fx(math.log(k_arr(float(TA0))), 1))} at {TA0} kelvin to "
    f"{um(fx(math.log(k_arr(HT['T'])), 1))} at {HT['T']} kelvin. The three-parameter expression "
    f"(solid curve), fitted to measurements between {TP['T_range'][0]} and {TP['T_range'][1]} kelvin "
    f"and drawn beyond them, follows the line inside the band and bends above it at higher "
    f"temperatures, reaching {um(fx(math.log(k_3p(HT['T'])), 1))} "
    f"at {HT['T']} kelvin. A single measured point at {HT['T']} kelvin (open square, with an error "
    f"bar) lies at {um(fx(math.log(HT['k']), 1))}, on the curve and about "
    f"{sig(HT['k'] / sci(k_arr(HT['T']), 3), 2)} times above the line."))

# ---- Figure 3: the energy profile (TikZ schematic, figures/src/ch10_04_profile.tex) ---------
val.add("s104-fig3-alt", (
    "Schematic energy profile: the energy rises from the reactants over a barrier and falls to "
    "products that lie higher than the reactants."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s104-fig3-long", (
    "Energy is plotted upward against the progress of the reaction, with no scale. A flat line on "
    "the left marks the reactants. The curve rises steeply to a single smooth maximum, labeled top "
    "of the barrier, and falls to a flat line on the right, the products, which lie a little "
    "more than halfway up. A two-headed arrow on the left spans from the reactant level to the top, "
    "the forward activation energy. A second arrow on the right spans from the product level to the "
    "top, the reverse activation energy. A third arrow at the far right spans from the reactant "
    "level, extended as a dotted line, to the product level and is labeled as the difference of the "
    "two activation energies."))

# ---------------------------------------------------------------------------------------
# values are pasted into TeX: no special characters (thousands separators written as {,})
for key, text in val.items:
    t = text.replace("{,}", "")
    assert not any(c in t for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), "duplicate key"
val.write()

print("fit: E/R %.2f K, A %.4g, Ea %.3f; rms %.2f%%" % (EoR_fit, A_fit, R * EoR_fit / 1e3,
                                                     100 * math.sqrt(np.mean(resid ** 2))))
print("pairs A:", pair_vals, "fitA", RP * -sA / 1e3)
print("1234 K: 3p %.4g line %.4g" % (k_3p(1234), k_arr(1234)))
print("ratios 230: arr %.4f 3p %.4f" % (r_arr, r_3p))
for k, v in val.items:
    print("  ", k, "=", v[:90])
