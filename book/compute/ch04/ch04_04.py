"""Section 4.4 Entropy at absolute zero and above: every number, the figure and its data.

Writes compute/out/ch04_04.tex (values for the text, table, boxes, exercises, solutions, alt text
and long description) and figures/ch04_04_heptane.{pdf,svg,csv}.

Registry values used (registry/data.json):
- n-heptane (species.C7H16): the heat-capacity table of the crystal and of the liquid
  (Douglas et al. 1954, Table 5), the enthalpy of fusion and its temperature, the tabulated
  entropy at 25 degC (S_298_l). The paper's own Debye fit (debye_low_T) is not used for the
  calculation: the text uses the T^3 law from the lowest measured point, 20 K, and compares the
  result with the paper's tabulated S(20 K), which comes from that fit.
- standard molar entropies S_298_* (CODATA, NIST-JANAF, WebBook, USGS), diamond (WebBook,
  DeSorbo 1953, added by this writer), formation enthalpies dHf_298_* and Shomate heat
  capacities cp_shomate for the problems.
- ice: the measured residual entropy (Giauque and Stout 1936, in cal_th; added by this writer)
  and the IAPWS zero-point entropy (Nagle's refined count) with the molar mass of water.
- R = k_B N_A; ln 2 and ln(3/2) are exact consequences of the counting.

Registry check findings (work/ch04/flags_registry.json) and how this script handles them:
- N4: alkane combustion entropies can be computed; the section uses methane only.
- N5: sucrose is not used (glucose, the only WebBook value, appears in the table instead).
- N6: the calorimetric entropy of CO is missing, so the text gives the model value R ln 2 and the
  history (from the registry) without a measured CO number; ice carries the measured comparison.
  The 1 atm / 1 bar difference does not enter: the residual entropy of ice is a difference of
  two entropies of the same crystal, and the heptane values are for a liquid at its saturation
  pressure, where the pressure difference is negligible.
- The heptane table is on the 1948 temperature scale (298.16 K = 25 degC). The integral runs
  over the measured rows up to the 298.16 K row, which the registry says to use as 298.15 K, and
  is compared with the paper's value in that row (editor, 2026-11-12; the writer's draft
  interpolated to 298.16 - 0.01 K on the paper's scale).
- Printed results that the text derives from printed inputs are computed here from those
  rounded inputs (editor, 2026-11-12), so that every displayed sum reproduces.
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

R = gas_constant()                      # J K-1 mol-1, exact
T298 = 298.15
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"
GOLDB = "#E7DCC4"


def dec(x, d):
    """x rounded half-up to d decimals, as a plain string (sign included)."""
    q = Decimal(1).scaleb(-d) if d > 0 else Decimal(1)
    return str(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def mag(x, d):
    """|x| with d decimals; the sign is written in the TeX source."""
    return dec(abs(x), d)


def rp(x, d):
    """The number a reader sees: x rounded half-up to d decimals, as a float."""
    return float(dec(x, d))


def S(sp, phase):
    return species(sp, "S_298_" + phase)


val = Values("ch04_04")
val.add("s44-R", dec(R, 4))
val.add("s44-T", "298.15")

# =========================================================================================
# n-heptane: absolute entropy of the liquid at 298.15 K from heat-capacity data
# =========================================================================================
cryst = species("C7H16", "heat_capacity_crystal")
liq = species("C7H16", "heat_capacity_liquid")
dHfus = species("C7H16", "dHfus") * 1e3                      # J mol-1
Ttp = DATA["species"]["C7H16"]["dHfus"]["T"]                   # 182.56 K
Ttab = cryst[-1]["T"]                                          # 182.562 K, the table's value
S_paper = species("C7H16", "S_298_l")                          # 327.98 at 298.16 K
TLOW = 20.0                                                    # lowest measured point used

cT = np.array([r["T"] for r in cryst if r["T"] >= TLOW])
cC = np.array([r["Cp"] for r in cryst if r["T"] >= TLOW])
lT_all = np.array([r["T"] for r in liq])
lC_all = np.array([r["Cp"] for r in liq])
# liquid: the measured rows up to the 298.16 K row (25 degC on the 1948 scale, used as 298.15 K)
k295 = int(np.where(np.isclose(lT_all, 295.0))[0][0])
k2981 = int(np.where(np.isclose(lT_all, 298.16))[0][0])
lT = lT_all[:k2981 + 1]
lC = lC_all[:k2981 + 1]

C_low = cC[0]
S_debye = C_low / 3.0                                          # T^3 law: S(T_low) = Cp(T_low)/3
S_cryst = float(np.trapezoid(cC / cT, cT))
S_fus = dHfus / Ttp
S_liq = float(np.trapezoid(lC / lT, lT))
S_total = S_debye + S_cryst + S_fus + S_liq
# the paper's own entropy at 20 K (from its Debye-function fit), for the comparison
S20_paper = [r["S"] for r in cryst if r["T"] == TLOW][0]

# printed parts (2 decimals) must add up to the printed total
parts2 = [rp(x, 2) for x in (S_debye, S_cryst, S_fus, S_liq)]
S_total_p = rp(sum(parts2), 2)
assert dec(S_total_p, 2) == dec(S_total, 2), (parts2, S_total)
# checks against the registry agent's numbers (work/ch04/registry_values.md)
assert abs(S_cryst - 144.704) < 0.01 and abs(S_fus - 76.807) < 0.01
assert abs(S_liq - 102.008) < 0.01
assert abs(S_total - S_paper) < 1.0

val.add("s44-hep-Tlow", f"{TLOW:.0f}")
steps = set(np.round(np.diff(cT[:-1]), 6)) | set(np.round(np.diff(lT_all[1:k295 + 1]), 6))
assert len(steps) == 1, steps                                 # one uniform step in both tables
val.add("s44-hep-step", f"{steps.pop():.0f}")
val.add("s44-hep-Clow", dec(C_low, 2))
val.add("s44-hep-Sdebye", dec(S_debye, 2))
val.add("s44-hep-S20paper", dec(S20_paper, 2))
val.add("s44-hep-debye-diff", dec(rp(S20_paper, 2) - parts2[0], 2))
val.add("s44-hep-Scryst", dec(S_cryst, 2))
val.add("s44-hep-dHfus", f"{dHfus:.0f}")                     # siunitx groups the digits
val.add("s44-hep-dHfus-kJ", dec(dHfus / 1e3, 3))
val.add("s44-hep-Ttp", dec(Ttp, 2))
assert dec(dHfus / rp(Ttp, 2), 2) == dec(S_fus, 2)
val.add("s44-hep-Sfus", dec(S_fus, 2))
val.add("s44-hep-Sliq", dec(S_liq, 2))
val.add("s44-hep-Stot", dec(S_total_p, 2))
val.add("s44-hep-Spaper", dec(S_paper, 2))
hep_diff = rp(S_paper, 2) - S_total_p                         # from the two printed values
val.add("s44-hep-diff", dec(hep_diff, 2))
val.add("s44-hep-diff-pct", sig(100 * rp(hep_diff, 2) / S_paper, 1))
val.add("s44-hep-n-cryst", str(len(cT) - 1))
val.add("s44-hep-n-liq", str(len(lT) - 1))
# shares of the four contributions, from the printed parts and total
for key, x in zip(("debye", "cryst", "fus", "liq"), parts2):
    val.add(f"s44-hep-share-{key}", dec(100 * x / S_total_p, 1))
# the first two trapezoids of the crystal, shown by hand in the worked example; each printed
# step is computed from the printed numbers before it
t0, t1, t2 = cT[0], cT[1], cT[2]
y0, y1, y2 = (rp(cC[k] / cT[k], 4) for k in range(3))
for k, (t, c, y) in enumerate(((t0, cC[0], y0), (t1, cC[1], y1), (t2, cC[2], y2))):
    val.add(f"s44-ex-T{k}", dec(t, 0))
    val.add(f"s44-ex-C{k}", dec(c, 2))
    val.add(f"s44-ex-y{k}", dec(y, 4))
assert dec(rp(cC[1], 2) / t1, 4) == dec(y1, 4)
m1, m2 = rp((y0 + y1) / 2, 4), rp((y1 + y2) / 2, 4)
a1, a2 = rp((t1 - t0) * m1, 3), rp((t2 - t1) * m2, 3)
val.add("s44-ex-w", dec(t1 - t0, 0))
val.add("s44-ex-a1", dec(a1, 3))
val.add("s44-ex-a2", dec(a2, 3))
val.add("s44-ex-a12", dec(a1 + a2, 3))
val.add("s44-ex-m1", dec(m1, 4))
val.add("s44-ex-m2", dec(m2, 4))
# the table's own entropy rise over the same 10 K, for comparison
S30_paper = [r["S"] for r in cryst if r["T"] == 30.0][0]
val.add("s44-ex-S30-S20", dec(S30_paper - S20_paper, 2))
# the crystal integral with every second point dropped (10 K steps from 20 K to 180 K, then the
# last short step to the melting point), against the full 5 K grid
_k = list(range(0, len(cT) - 1, 2))
if _k[-1] != len(cT) - 2:
    _k.append(len(cT) - 2)
_k.append(len(cT) - 1)
S_cryst10 = float(np.trapezoid(cC[_k] / cT[_k], cT[_k]))
val.add("s44-hep-Scryst10", dec(S_cryst10, 2))
val.add("s44-hep-Scryst5", dec(S_cryst, 2))
val.add("s44-hep-coarse-diff", dec(abs(rp(S_cryst10, 2) - rp(S_cryst, 2)), 2))
assert S_cryst10 < S_cryst
val.add("s44-hep-step2", dec(2 * (cT[1] - cT[0]), 0))
# where the coarse sum loses: pair the 5 K points; the text says the shortfall comes from
# 20-70 K, where Cp/T bulges upward, and that the two sums hardly differ above 70 K
_lo = _hi = 0.0
for k in range(0, len(cT) - 2, 2):
    yk = cC[k:k + 3] / cT[k:k + 3]
    fine = (cT[k + 1] - cT[k]) * (yk[0] + yk[1]) / 2 + (cT[k + 2] - cT[k + 1]) * (yk[1] + yk[2]) / 2
    coarse = (cT[k + 2] - cT[k]) * (yk[0] + yk[2]) / 2
    if cT[k + 2] <= 70.0 + 1e-9:
        _lo += coarse - fine
    else:
        _hi += coarse - fine
assert _lo < 0 and abs(_hi) < 0.25 * abs(_lo), (_lo, _hi)
val.add("s44-hep-bend-T", "70")
# range of Cp/T for the text
val.add("s44-hep-Cmax-T", dec(cT[np.argmax(cC / cT)], 0))
val.add("s44-hep-CTmax", dec(np.max(cC / cT), 2))
val.add("s44-hep-Cp-liq-tp", dec(lC_all[0], 2))
val.add("s44-hep-Cp-cr-tp", dec(cC[-1], 2))
val.add("s44-hep-Smelt-cr", dec(cryst[-1]["S"], 2))
val.add("s44-hep-Smelt-l", dec(liq[0]["S"], 2))

# =========================================================================================
# The perfect crystal: W = 1 gives S = 0; residual entropies
# =========================================================================================
S_co_model = R * math.log(2)
S_ice_pauling = R * math.log(1.5)
cal = DATA["standards"]["cal_th"]["value"]
ice_meas_cal = species("H2O", "ice_residual_entropy_measured")
ice_meas_unc_cal = float(
    DATA["species"]["H2O"]["ice_residual_entropy_measured"]["uncertainty"].split()[-1])
ice_meas = ice_meas_cal * cal
ice_meas_unc = ice_meas_unc_cal * cal
M_w = species("H2O", "molar_mass")
ice_iapws = species("H2O", "ice_zero_point_entropy") * M_w / 1000.0
val.add("s44-co-Rln2", dec(S_co_model, 3))                  # 5.763, as in 4.1-4.3 (chapter flag C10)
val.add("s44-ice-Rln32", dec(S_ice_pauling, 2))
val.add("s44-ice-meas", dec(ice_meas, 1))
val.add("s44-ice-meas-unc", dec(ice_meas_unc, 1))
val.add("s44-ice-meas-cal", dec(ice_meas_cal, 2))
val.add("s44-ice-meas-cal-unc", dec(ice_meas_unc_cal, 2))
val.add("s44-ice-iapws", dec(ice_iapws, 2))
val.add("s44-ice-diff-pct", sig(100 * (ice_iapws - S_ice_pauling) / S_ice_pauling, 1))
val.add("s44-ln2", dec(math.log(2), 4))
kB = DATA["constants"]["k_B"]["value"]
_x = kB * math.log(2)
_e = int(math.floor(math.log10(_x)))
val.add("s44-kbln2-m", dec(_x / 10**_e, 2))
val.add("s44-kbln2-e", str(_e))
val.add("s44-ln32", dec(math.log(1.5), 4))
assert abs(S_ice_pauling - ice_meas) < ice_meas_unc
# share of the residual entropy in the standard entropy of liquid water
val.add("s44-ice-share-l", sig(100 * S_ice_pauling / S("H2O", "l"), 2))

# =========================================================================================
# Table of standard molar entropies at 298.15 K (one decimal, half-up)
# =========================================================================================
TABLE = [
    ("s", "diamond", species("C", "S_298_s_diamond_webbook")),
    ("s", "graphite", S("C", "s")),
    ("s", "nacl", S("NaCl", "s")),
    ("s", "glucose", S("C6H12O6", "s")),
    ("l", "water", S("H2O", "l")),
    ("l", "heptane", S("C7H16", "l")),
    ("l", "octane", S("C8H18", "l")),
    ("g", "he", S("He", "g")),
    ("g", "h2", S("H2", "g")),
    ("g", "ar", S("Ar", "g")),
    ("g", "watergas", S("H2O", "g")),
    ("g", "n2", S("N2", "g")),
    ("g", "nh3", S("NH3", "g")),
]
for ph, key, x in TABLE:
    val.add(f"s44-tab-{key}", dec(x, 1))
tab = {key: x for ph, key, x in TABLE}
tabp = {key: rp(x, 1) for ph, key, x in TABLE}               # the printed table values
val.add("s44-graphite-diamond-ratio", dec(tabp["graphite"] / tabp["diamond"], 1))
assert dec(tab["graphite"] / tab["diamond"], 1) == dec(tabp["graphite"] / tabp["diamond"], 1)
val.add("s44-water-vap-diff", dec(tabp["watergas"] - tabp["water"], 1))
# volume per molecule: ideal gas at 298.15 K and p = 1 bar against liquid water at 298.15 K
p_std = DATA["standards"]["p_standard"]["value"]
rho_w = [r["rho"] for r in species("H2O", "liquid_density_isobar_1bar") if r["T"] == T298][0]
vol_ratio = (R * T298 / p_std) / (1e-3 / rho_w)               # m3 mol-1 over m3 mol-1
val.add("s44-vol-ratio", f"{round(vol_ratio, -2):.0f}")   # 1400: four digits ungrouped (D25)
val.add("s44-pstd", f"{p_std / 1e5:.0f}")
val.add("s44-octane-heptane-diff", dec(tabp["octane"] - tabp["heptane"], 1))
val.add("s44-ar-he-diff", dec(tabp["ar"] - tabp["he"], 1))
val.add("s44-he-water-diff", dec(tabp["he"] - tabp["water"], 1))
# crystalline elements from hard to soft (not in the table; text only)
for key in ("Al", "Cu", "Na", "K"):
    val.add(f"s44-el-{key.lower()}", dec(S(key, "s"), 1))
assert S("Al", "s") < S("Cu", "s") < S("Na", "s") < S("K", "s")

# =========================================================================================
# Standard reaction entropies (J K-1 mol-1)
# =========================================================================================
def rxn(terms):
    return sum(nu * x for nu, x in terms)


# Quick example: N2 + 3 H2 -> 2 NH3, from the one-decimal table values
nh3_tab = rxn([(2, float(dec(tab["nh3"], 1))), (-1, float(dec(tab["n2"], 1))),
               (-3, float(dec(tab["h2"], 1)))])
nh3_full = rxn([(2, S("NH3", "g")), (-1, S("N2", "g")), (-3, S("H2", "g"))])
assert dec(nh3_tab, 1) == dec(nh3_full, 1), (nh3_tab, nh3_full)
val.add("s44-qe-nh3", dec(nh3_full, 1))                       # signed
val.add("s44-qe-nh3-mag", mag(nh3_full, 1))                   # "198.1 ... lost"
val.add("s44-qe-2nh3", dec(2 * float(dec(tab["nh3"], 1)), 1))
val.add("s44-qe-3h2", dec(3 * float(dec(tab["h2"], 1)), 1))
assert nh3_full < 0
# the ammonia synthesis and its surroundings at 298.15 K (Section 4.1: dS_sur = -dH/T)
# Chapter editor 2026-11-12 (chapter flag C22): twice the formation enthalpy as Section 3.2's table
# prints it (-45.9 kJ mol-1), so the reaction enthalpy is -91.8 kJ mol-1 as in Sections 3.2 and 3.3.
nh3_H = 2 * rp(species("NH3", "dHf_298_g"), 1) * 1e3         # J mol-1
nh3_Ssur = -rp(nh3_H / 1e3, 1) * 1e3 / T298                   # from the printed enthalpy
val.add("s44-nh3-H", dec(nh3_H / 1e3, 1))
val.add("s44-nh3-H-J", mag(nh3_H / 1e3, 1))                   # 91.8, printed with x 10^3 J
val.add("s44-nh3-Ssur", sig(nh3_Ssur, 3))                     # three figures, as -91.8 kJ
val.add("s44-nh3-Stot", dec(rp(nh3_full, 1) + float(sig(nh3_Ssur, 3)), 0))
assert nh3_full + nh3_Ssur > 0

# Text: water formed as liquid and as vapor; carbon burning to CO2
# Chapter editor 2026-11-12 (chapter flag C11): from the entropies as the table and the text print
# them (one decimal), so that the difference of the two reaction entropies is the table's jump
# between liquid water and water vapor (s44-water-vap-diff), as the text says.
w_l = rxn([(1, tabp["water"]), (-1, tabp["h2"]), (-0.5, rp(S("O2", "g"), 1))])
w_g = rxn([(1, tabp["watergas"]), (-1, tabp["h2"]), (-0.5, rp(S("O2", "g"), 1))])
assert dec(w_g - w_l, 1) == dec(tabp["watergas"] - tabp["water"], 1)
c_co2 = rxn([(1, S("CO2", "g")), (-1, S("C", "s")), (-1, S("O2", "g"))])
val.add("s44-rx-wl", dec(w_l, 1))                             # signed
val.add("s44-rx-wg", dec(w_g, 1))                             # signed
val.add("s44-rx-cco2", dec(c_co2, 1))
# the text names all three entropies; the printed ones reproduce the printed result
assert dec(rp(S("CO2", "g"), 1) - rp(S("O2", "g"), 1) - tabp["graphite"], 1) == dec(c_co2, 1)
val.add("s44-rx-cco2-ratio", sig(rp(S("CO2", "g"), 1) / rp(c_co2, 1), 2))
val.add("s44-S-o2", dec(S("O2", "g"), 1))
val.add("s44-S-co2", dec(S("CO2", "g"), 1))
assert w_l < 0 and w_g < 0 and c_co2 > 0
# combustion of glucose: Delta nu_g = 0, yet the entropy rises
glu = rxn([(6, S("CO2", "g")), (6, S("H2O", "l")), (-1, S("C6H12O6", "s")), (-6, S("O2", "g"))])
val.add("s44-rx-glu", dec(glu, 1))
val.add("s44-rx-glu-6w", dec(6 * S("H2O", "l"), 1))
assert glu > 0 and abs(glu - 262.308) < 0.001

# =========================================================================================
# Exercises and problems
# =========================================================================================
# E1: T^3 law at 15 K (the paper's Debye fit gives Cp(15 K); its tabulated S(15 K))
r15 = [r for r in cryst if r["T"] == 15.0][0]
val.add("s44-e1-T", "15")
val.add("s44-e1-C", dec(r15["Cp"], 3))
val.add("s44-e1-S", dec(r15["Cp"] / 3, 3))
val.add("s44-e1-Spaper", dec(r15["S"], 3))
_e1S = rp(r15["Cp"] / 3, 3)
val.add("s44-e1-pct", sig(100 * (r15["S"] - _e1S) / r15["S"], 1))

# E2: trapezoid over liquid heptane, 200 K to 240 K, 5 K steps and 10 K steps
sel = (lT_all >= 200.0 - 1e-9) & (lT_all <= 240.0 + 1e-9)
T5, C5 = lT_all[sel], lC_all[sel]
I5 = float(np.trapezoid(C5 / T5, T5))
T10, C10 = T5[::2], C5[::2]
I10 = float(np.trapezoid(C10 / T10, T10))
S200 = [r["S"] for r in liq if r["T"] == 200.0][0]
S240 = [r["S"] for r in liq if r["T"] == 240.0][0]
val.add("s44-e2-Ta", "200")
val.add("s44-e2-Tb", "240")
val.add("s44-e2-step5", dec(T5[1] - T5[0], 0))
val.add("s44-e2-step10", dec(T10[1] - T10[0], 0))
for t, c in zip(T10, C10):
    val.add(f"s44-e2-T{int(t)}", dec(t, 0))
    val.add(f"s44-e2-C{int(t)}", dec(c, 2))
    val.add(f"s44-e2-y{int(t)}", dec(c / t, 4))
# the four 10 K trapezoids, for the solution, from the printed heights; their sum is printed
_e2y = [rp(c / t, 4) for t, c in zip(T10, C10)]
_e2a = [rp((T10[k + 1] - T10[k]) * (_e2y[k] + _e2y[k + 1]) / 2, 3) for k in range(len(T10) - 1)]
for k, a in enumerate(_e2a):
    val.add(f"s44-e2-a{k}", dec(a, 3))
I10p = rp(sum(_e2a), 3)
assert abs(I10p - I10) < 0.002, (I10p, I10)
val.add("s44-e2-I10", dec(I10p, 3))
val.add("s44-e2-I5", dec(I5, 3))
val.add("s44-e2-Stab", dec(S240 - S200, 2))
val.add("s44-e2-diff", dec(abs(I10p - rp(I5, 3)), 3))
val.add("s44-e2-Cmid", dec(lC_all[np.isclose(lT_all, 220.0)][0], 2))

# E3: melting: crystal S at the triple point plus dHfus/Ttp
e3 = cryst[-1]["S"] + rp(S_fus, 2)                            # printed terms, two decimals
val.add("s44-e3-Scr", dec(cryst[-1]["S"], 2))
val.add("s44-e3-Sl", dec(e3, 2))
val.add("s44-e3-Sltab", dec(liq[0]["S"], 2))

# E4: combustion of methane, CH4 + 2 O2 -> CO2 + 2 H2O(l)
e4_full = rxn([(1, S("CO2", "g")), (2, S("H2O", "l")), (-1, S("CH4", "g")), (-2, S("O2", "g"))])
# from the one-decimal values the exercise prints, the precision of the table and the text
# (chapter editor 2026-11-12, chapter flag C20)
e4 = rxn([(1, rp(S("CO2", "g"), 1)), (2, rp(S("H2O", "l"), 1)), (-1, rp(S("CH4", "g"), 1)),
          (-2, rp(S("O2", "g"), 1))])
for key, x in (("ch4", S("CH4", "g")), ("o2", S("O2", "g")), ("co2", S("CO2", "g")),
               ("h2ol", S("H2O", "l"))):
    val.add(f"s44-e4-{key}", dec(x, 1))
val.add("s44-e4", mag(e4, 1))
assert e4 < 0 and abs(e4_full + 242.870) < 0.001 and abs(e4 - e4_full) < 0.1

# E5: dimerization of nitrogen dioxide, 2 NO2 -> N2O4
e5 = rxn([(1, S("N2O4", "g")), (-2, S("NO2", "g"))])
val.add("s44-e5-no2", dec(S("NO2", "g"), 3))
val.add("s44-e5-n2o4", dec(S("N2O4", "g"), 3))
val.add("s44-e5", mag(e5, 3))
assert e5 < 0

# E6: carbon monoxide, two orientations
val.add("s44-e6-Sco", dec(S("CO", "g"), 3))
val.add("s44-e6-pct", sig(100 * rp(S_co_model, 3) / S("CO", "g"), 2))

# E7: diamond and graphite, at the table's one decimal (chapter editor 2026-11-12, flag C20)
val.add("s44-e7-diamond", dec(species("C", "S_298_s_diamond_webbook"), 1))
val.add("s44-e7-graphite", dec(S("C", "s"), 1))
val.add("s44-e7-ratio", dec(rp(S("C", "s"), 1) / rp(species("C", "S_298_s_diamond_webbook"), 1), 1))

# P1: ammonia synthesis carried to 700 K
SHOM = {g: species(g, "cp_shomate") for g in ("N2", "H2", "NH3")}


def cp(gas, T):
    for s in SHOM[gas]:
        if s["T_min"] - 1e-9 <= T <= s["T_max"] + 1e-9:
            t = T / 1000.0
            return s["A"] + s["B"] * t + s["C"] * t**2 + s["D"] * t**3 + s["E"] / t**2
    raise ValueError((gas, T))


def drcp(T):
    return 2 * cp("NH3", T) - cp("N2", T) - 3 * cp("H2", T)


P1_T = 700.0
drcp298 = drcp(T298)
p1_const_full = nh3_full + drcp298 * math.log(P1_T / T298)
_TT = np.linspace(T298, P1_T, 40001)
p1_full = nh3_full + float(np.trapezoid([drcp(x) / x for x in _TT], _TT))
val.add("s44-p1-T", f"{P1_T:.0f}")
for g in ("N2", "H2", "NH3"):
    val.add(f"s44-p1-cp-{g.lower()}", dec(cp(g, T298), 2))
# the solution's chain, each step from the printed numbers before it
drcp_p = rp(2 * rp(cp("NH3", T298), 2) - rp(cp("N2", T298), 2) - 3 * rp(cp("H2", T298), 2), 2)
ln_p = rp(math.log(P1_T / T298), 4)
corr_p = rp(drcp_p * ln_p, 2)
p1_const = rp(rp(nh3_full, 2) + corr_p, 1)
assert abs(p1_const - p1_const_full) < 0.06, (p1_const, p1_const_full)
assert drcp_p < 0
val.add("s44-p1-ln", dec(ln_p, 4))
val.add("s44-p1-full", dec(p1_full, 1))                       # signed
val.add("s44-p1-cp700-drcp", dec(drcp(P1_T), 1))              # signed
val.add("s44-p1-drcp-s", dec(drcp_p, 2))                       # signed
val.add("s44-p1-const-s", dec(p1_const, 1))                    # signed
val.add("s44-p1-corr-s", dec(corr_p, 2))                       # signed
val.add("s44-p1-S298", dec(nh3_full, 2))                        # signed
val.add("s44-p1-gap", dec(rp(p1_full, 1) - p1_const, 1))
assert drcp(P1_T) < 0
# text: the same reaction at 500 K (full Shomate integral), to show the size of the change
TX = 500.0
_TT = np.linspace(T298, TX, 20001)
nh3_500 = nh3_full + float(np.trapezoid([drcp(x) / x for x in _TT], _TT))
val.add("s44-tx-T", f"{TX:.0f}")
val.add("s44-tx-nh3", dec(nh3_500, 1))
val.add("s44-tx-pct", sig(100 * abs(rp(nh3_500, 1) - rp(nh3_full, 1)) / abs(rp(nh3_full, 1)), 1))

# P2: lime burning, CaCO3(s) -> CaO(s) + CO2(g): Delta S_tot at 298.15 K and the crossover
p2_S = rxn([(1, S("CaO", "s")), (1, S("CO2", "g")), (-1, S("CaCO3", "s"))])
dHf = lambda sp, ph: species(sp, "dHf_298_" + ph) * 1e3      # noqa: E731
p2_H = dHf("CaO", "s") + dHf("CO2", "g") - dHf("CaCO3", "s")  # J mol-1
# each printed step from the printed numbers before it (enthalpies to 0.01 kJ mol-1)
p2_Sp = rp(rp(S("CaO", "s"), 1) + rp(S("CO2", "g"), 2) - rp(S("CaCO3", "s"), 2), 1)
p2_Hp = rp(p2_H / 1e3, 2) * 1e3                               # J mol-1, as printed
assert dec(p2_Sp, 1) == dec(p2_S, 1)
p2_Ssur = -p2_Hp / T298
p2_Stot = p2_Sp + rp(p2_Ssur, 1)
p2_Tx = p2_Hp / p2_Sp
val.add("s44-p2-H-J", f"{p2_Hp:.0f}")
for key, x in (("caco3", S("CaCO3", "s")), ("cao", S("CaO", "s")), ("co2", S("CO2", "g"))):
    val.add(f"s44-p2-S-{key}", dec(x, 2 if key != "cao" else 1))
for key, sp, ph in (("caco3", "CaCO3", "s"), ("cao", "CaO", "s"), ("co2", "CO2", "g")):
    val.add(f"s44-p2-H-{key}", mag(species(sp, "dHf_298_" + ph), 2))
val.add("s44-p2-S", dec(p2_S, 1))
val.add("s44-p2-H", dec(p2_H / 1e3, 2))
val.add("s44-p2-Ssur", mag(p2_Ssur, 1))
val.add("s44-p2-Stot", mag(p2_Stot, 1))
val.add("s44-p2-Tx", f"{p2_Tx:.0f}")
val.add("s44-p2-Tx-C", f"{rp(p2_Tx, 0) - DATA['standards']['T_celsius_zero']['value']:.0f}")
assert p2_S > 0 and p2_H > 0 and p2_Stot < 0

# P3 (editor, 2026-11-12, pedagogy flag P6): the whole third-law sum from a coarse table of the
# n-heptane data. The temperatures are printed as the text prints them (the melting point as
# 182.56 K, the 298.16 K row as 298.15 K), and every step is computed from the printed numbers.
_rowc = {r["T"]: r["Cp"] for r in cryst}
_rowl = {r["T"]: r["Cp"] for r in liq}
P3C = [(20.0, 20.0), (40.0, 40.0), (80.0, 80.0), (120.0, 120.0), (160.0, 160.0), (Ttab, Ttp)]
P3L = [(Ttab, Ttp), (240.0, 240.0), (298.16, T298)]
p3_debye = rp(_rowc[20.0] / 3, 2)
p3_total = p3_debye + rp(S_fus, 2)
for tag, pts, rows in (("c", P3C, _rowc), ("l", P3L, _rowl)):
    Tp = [rp(tp, 2) for _, tp in pts]
    Cp_ = [rp(rows[tt], 2) for tt, _ in pts]
    yp = [rp(c / t, 4) for t, c in zip(Tp, Cp_)]
    ap = [rp((Tp[k + 1] - Tp[k]) * (yp[k] + yp[k + 1]) / 2, 2) for k in range(len(Tp) - 1)]
    for k, (t, c, y) in enumerate(zip(Tp, Cp_, yp)):
        val.add(f"s44-p3-T{tag}{k}", dec(t, 2) if t != round(t) else f"{t:.0f}")
        val.add(f"s44-p3-C{tag}{k}", dec(c, 2))
        val.add(f"s44-p3-y{tag}{k}", dec(y, 4))
    for k, a in enumerate(ap):
        val.add(f"s44-p3-a{tag}{k}", dec(a, 2))
    val.add(f"s44-p3-S{tag}", dec(sum(ap), 2))
    p3_total += rp(sum(ap), 2)
    # against the full 5 K table of the worked example (printed values)
    full = parts2[1] if tag == "c" else parts2[3]
    val.add(f"s44-p3-d{tag}", dec(abs(rp(sum(ap), 2) - full), 2))
    # the solution says the coarse crystal sum is low and the coarse liquid sum high
    assert (rp(sum(ap), 2) < full) == (tag == "c"), (tag, sum(ap), full)
val.add("s44-p3-Sdebye", dec(p3_debye, 2))
val.add("s44-p3-tot", dec(p3_total, 2))
val.add("s44-p3-diff", dec(abs(rp(S_paper, 2) - rp(p3_total, 2)), 2))
val.add("s44-p3-diff-pct", sig(100 * abs(rp(S_paper, 2) - rp(p3_total, 2)) / S_paper, 1))
assert abs(p3_total - S_paper) < 2.0, p3_total

# =========================================================================================
# Figure: (a) Cp/T against T with the area under it; (b) S_m(T) from 0 K to 298.15 K
# =========================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XMAX = 310
YA = (0, 1.3)
YB = (0, 380)                                                 # room above the end-point label
Td = np.linspace(0.0, TLOW, 81)
yd = (C_low / TLOW) * (Td / TLOW) ** 2                       # Cp/T = (Cp(T_low)/T_low)(T/T_low)^2
Sd = S_debye * (Td / TLOW) ** 3
# running entropy along the data (trapezoid sums)
Sc = S_debye + np.concatenate(([0.0], np.cumsum(np.diff(cT) * (cC[1:] / cT[1:] + cC[:-1] / cT[:-1]) / 2)))
Sl0 = Sc[-1] + S_fus
Sl = Sl0 + np.concatenate(([0.0], np.cumsum(np.diff(lT) * (lC[1:] / lT[1:] + lC[:-1] / lT[:-1]) / 2)))
assert abs(Sl[-1] - S_total) < 1e-9

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 4.3), sharex=True,
                               gridspec_kw={"hspace": 0.08})
# (a)
ax1.fill_between(Td, 0, yd, color=GOLDB, lw=0)
ax1.fill_between(cT, 0, cC / cT, color=GOLDB, lw=0)
ax1.fill_between(lT, 0, lC / lT, color=GOLDB, lw=0)
ax1.plot(Td, yd, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax1.plot(cT, cC / cT, color=GARNET, lw=1.0)
ax1.plot(lT, lC / lT, color=GARNET, lw=1.0)
ax1.plot(cT, cC / cT, ls="none", marker="o", ms=2.6, mfc="white", mec=GARNET, mew=0.8)
_m = lT_all <= 298.2                                          # measured rows up to 25 degC
ax1.plot(lT_all[_m], lC_all[_m] / lT_all[_m], ls="none",
         marker="o", ms=2.6, mfc="white", mec=GARNET, mew=0.8)
for ax in (ax1, ax2):
    ax.axvline(Ttp, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
    ax.axvline(T298, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
# PC-327 (v2): the dashed segment is Cp/T, which rises as T^2, so the label names the method,
# not "T^3 law"; slate text and leader on the gold fill (10.5:1; steel blue there was 4.02:1)
ax1.text(30, 0.2, "Debye extrapolation", color=SLATE, ha="left", va="center", fontsize=7.5)
ax1.plot([17, 29], [0.36, 0.22], color=SLATE, lw=0.6)
ax1.text(100, 1.06, "crystal", ha="center", va="bottom", fontsize=8, color=GARNET)
ax1.text(240, 0.95, "liquid", ha="center", va="bottom", fontsize=8, color=GARNET)
ax1.text(Ttp - 3, 0.3, "melting", ha="right", va="center", fontsize=7.5, color=SLATEB)
ax1.text(100, 0.45, "area = entropy gained\nwithin each phase", ha="center", va="center",
         fontsize=7.5)                                        # PC-633 (v2)
ax1.set_ylim(*YA)
ax1.set_ylabel("Heat capacity over $T$,\n$(C_{p,\\mathrm{m}}/T)$/(J K$^{-2}$ mol$^{-1}$)")
ax1.text(0.02, 0.97, "(a)", transform=ax1.transAxes, ha="left", va="top", fontsize=8,
         fontweight="bold")
# (b)
ax2.plot(Td, Sd, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax2.plot(cT, Sc, color=GARNET, lw=1.4)
ax2.plot([Ttp, Ttp], [Sc[-1], Sl0], color=GARNET, lw=1.4)
ax2.plot(lT, Sl, color=GARNET, lw=1.4)
ax2.plot([T298], [S_total], ls="none", marker="o", ms=3.5, color=GARNET)
ax2.text(Ttp + 4, 0.5 * (Sc[-1] + Sl0), "fusion\n+" + dec(S_fus, 2), ha="left", va="center",
         fontsize=7.5)
ax2.text(T298 - 9, S_total + 6, dec(S_total_p, 2), ha="right", va="bottom", fontsize=7.5)
ax2.text(Ttp - 3, 20, dec(Ttp, 2) + " K", ha="right", va="bottom", fontsize=7.5, color=SLATEB)
ax2.text(T298 - 3, 20, dec(T298, 2) + " K", ha="right", va="bottom", fontsize=7.5, color=SLATEB)
ax2.set_ylim(*YB)
ax2.set_xlim(0, XMAX)
ax2.set_xlabel("Temperature, $T$/K")
ax2.set_ylabel("Molar entropy,\n$S_\\mathrm{m}$/(J K$^{-1}$ mol$^{-1}$)")
ax2.text(0.02, 0.97, "(b)", transform=ax2.transAxes, ha="left", va="top", fontsize=8,
         fontweight="bold")
assert dec(Ttp, 2) == "182.56"
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch04_04_heptane." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch04_04_heptane.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Phase", "Cp,m/(J K-1 mol-1)", "Cp,m/T/(J K-2 mol-1)",
                "Sm/(J K-1 mol-1)", "Origin of Cp,m"])
    for t in (0.0, 5.0, 10.0, 15.0):
        c = C_low * (t / TLOW) ** 3
        w.writerow([f"{t:.0f}", "crystal", f"{c:.3f}", f"{c / t if t else 0:.4f}",
                    f"{S_debye * (t / TLOW) ** 3:.2f}", "T^3 law from the 20 K point"])
    for t, c, s in zip(cT, cC, Sc):
        w.writerow([f"{t:g}", "crystal", f"{c:.2f}", f"{c / t:.4f}", f"{s:.2f}", "measured"])
    for t, c, s in zip(lT, lC, Sl):
        w.writerow([f"{t:g}", "liquid", f"{c:.2f}", f"{c / t:.4f}", f"{s:.2f}", "measured"])

val.add("s44-fig-alt", (
    "Two stacked graphs for n-heptane: the shaded area under heat capacity divided by "
    "temperature, plus a step at melting, adds up to its absolute entropy."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
yliq_tp, yliq_end = lC[0] / lT[0], lC[-1] / lT[-1]
val.add("s44-fig-long", (
    f"Both panels share a horizontal axis of temperature from 0 to {XMAX} K. Panel (a) plots the "
    f"molar heat capacity divided by temperature, from 0 to {YA[1]} J per kelvin squared per mole. "
    f"A dashed curve, the Debye extrapolation, rises as T squared (the Debye T-cubed law) from zero "
    f"at 0 K to {dec(C_low / TLOW, 3)} at {TLOW:.0f} K. Measured crystal points continue it, reach a broad maximum of "
    f"{dec(np.max(cC / cT), 2)} near {dec(cT[np.argmax(cC / cT)], 0)} K and fall to "
    f"{dec(cC[-1] / cT[-1], 2)} at the melting point, {dec(Ttp, 2)} K, marked by a dotted line. "
    f"The liquid starts higher, at {dec(yliq_tp, 2)}, and falls to {dec(yliq_end, 2)} at "
    f"298.15 K. The shaded area under the points is the entropy gained within each phase. "
    f"Panel (b) plots the molar entropy, "
    f"from 0 to {YB[1]} J per kelvin per mole. It rises from zero to "
    f"{dec(Sc[-1], 1)} at the melting point, jumps by {dec(S_fus, 2)} to {dec(Sl0, 1)}, and "
    f"rises again to {dec(S_total_p, 2)} at 298.15 K."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print(f"heptane: debye {S_debye:.3f} (paper S20 {S20_paper}), cryst {S_cryst:.3f}, fus {S_fus:.3f},"
      f" liq {S_liq:.3f}, total {S_total:.3f} vs {S_paper}")
print(f"a1 {a1:.4f} a2 {a2:.4f}; S30-S20 {S30_paper - S20_paper:.3f}; coarse lo {_lo:.3f} hi {_hi:.3f}")
print(f"P3 coarse total {p3_total:.2f}")
print(f"ice: Rln1.5 {S_ice_pauling:.4f}, meas {ice_meas:.3f}+-{ice_meas_unc:.3f}, IAPWS {ice_iapws:.4f};"
      f" Rln2 {S_co_model:.4f}")
print(f"NH3 {nh3_full:.3f} (table {nh3_tab:.2f}); water l {w_l:.3f} g {w_g:.3f}; C->CO2 {c_co2:.3f}")
print(f"E1 {r15['Cp'] / 3:.4f} vs {r15['S']}; E2 I5 {I5:.4f} I10 {I10:.4f} table {S240 - S200:.2f}")
print(f"E3 {e3:.3f} vs {liq[0]['S']}; E4 {e4:.3f}; E5 {e5:.3f}")
print(f"P1 drcp {drcp298:.3f}, const {p1_const:.3f}, full {p1_full:.3f}, drcp700 {drcp(P1_T):.3f}")
print(f"P2 S {p2_S:.3f} H {p2_H:.1f} Ssur {p2_Ssur:.3f} Stot {p2_Stot:.3f} Tx {p2_Tx:.1f}")
