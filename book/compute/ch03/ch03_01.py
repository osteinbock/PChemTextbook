"""Section 3.1 Transition and reaction enthalpies: every number, the table, the figure
values, the exercises and the solutions.

Writes compute/out/ch03_01.tex (\\opchemsetval lines for \\val{s31-...}) and
figures/src/ch03_01_values.tex (values drawn into the TikZ enthalpy-level diagram).

Registry values used (registry/data.json):
  standards: p_standard, atm, T_conventional (added by this section), T_celsius_zero
  species.H2O: saturation_enthalpies (WebBook, IAPWS-95), ice_enthalpy_triple_point (IAPWS
    R10-06), molar_mass, liquid_density_isobar_1bar, cp_liquid_298K_1bar, dHf_298_l and dHf_298_g
    (CODATA; used only for their difference, the standard enthalpy of vaporization at 298.15 K)
  species.N2, NH3, C6H6, CH3OH: saturation_enthalpies (enthalpy of vaporization at 1 atm),
    molar_mass (table column)
  history.standard-pressure-1982: year; history.plimsoll-load-line-1876: year (version 2)
  species.N2: jt_coefficient_298K_1bar, cp_298K_1bar, molar_mass
  species.CO2: dHsub, molar_mass
  species.CH4: dHc_298_g_measured, molar_mass
  species.C6H12O6, C12H22O11: dHc_298_s, molar_mass; species.C2H5OH: dHc_298_l
  R = k_B N_A (exact)
Input conditions (amounts, masses, times) are chosen here, once, and reach the text through \\val.
Every gas is treated as ideal where the text says so.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, species  # noqa: E402

R = gas_constant()                       # J K-1 mol-1
STD = DATA["standards"]
P_STD = STD["p_standard"]["value"]       # Pa
ATM = STD["atm"]["value"]                # Pa
T0 = STD["T_conventional"]["value"]      # K, 298.15
TC0 = STD["T_celsius_zero"]["value"]     # K, 273.15


def sig(x, n=3):
    """x rounded to n significant figures, plain decimal string, sign included."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    d = max(d, 0)
    return f"{round(x, d):.{d}f}"


def dec(x, d):
    """x with d decimals (sign included); avoids '-0.00'."""
    s = f"{x:.{d}f}"
    return s[1:] if s.startswith("-") and float(s) == 0 else s


def mag(x, d):
    """|x| with d decimals: the TeX source writes the sign (true minus) itself."""
    return dec(abs(x), d)


def sat(sp):
    return species(sp, "saturation_enthalpies")


def nbp_row(sp):
    """Saturation row at 1 atm (normal boiling point)."""
    rows = [r for r in sat(sp) if abs(r["p"] - ATM / 1e5) < 1e-6]
    assert len(rows) == 1, sp
    return rows[0]


def row_at(sp, T):
    rows = [r for r in sat(sp) if abs(r["T"] - T) < 1e-6]
    assert len(rows) == 1, (sp, T)
    return rows[0]


val = Values("ch03_01")

# ---------------------------------------------------------------------------------------
# Standard state and conventions
# ---------------------------------------------------------------------------------------
val.add("s31-pstd-bar", f"{P_STD / 1e5:.0f}")                 # 1 bar
val.add("s31-pstd-kpa", f"{P_STD / 1e3:.0f}")                 # 100 kPa
val.add("s31-atm", "1")                                       # 1 atm (unit name in text)
val.add("s31-atm-kpa", f"{ATM / 1e3:.3f}")                    # 101.325 kPa (exact)
val.add("s31-atm-pct", sig(100 * (ATM / P_STD - 1), 2))      # 1.3
val.add("s31-year-pstd", str(DATA["history"]["standard-pressure-1982"]["year"]))   # 1982
# the load-line mark that gives the plimsoll sign its name (version 2, OS [159])
val.add("s31-year-plimsoll", str(DATA["history"]["plimsoll-load-line-1876"]["year"]))  # 1876
val.add("s31-T0", f"{T0:.2f}")                                # 298.15
val.add("s31-T0-c", f"{T0 - TC0:.0f}")                        # 25 (degrees Celsius, exact)
assert abs(T0 - TC0 - 25) < 1e-9

# Nitrogen at 1 bar against its ideal-gas standard state: H(real) - H(ideal) is about
# -C_p mu_JT p for a low pressure, because (dH/dp)_T = -C_p mu_JT (Section 2.5) hardly varies
# between 0 and 1 bar.
n2_cp = species("N2", "cp_298K_1bar")
n2_mu = species("N2", "jt_coefficient_298K_1bar")             # K bar-1
n2_dev = -n2_cp * n2_mu * (P_STD / 1e5)                       # J mol-1
val.add("s31-n2-dev", sig(abs(n2_dev), 1))                    # 6 J mol-1

# Water at 298.15 K: standard enthalpy of vaporization (to the ideal-gas standard state), from
# the CODATA difference DfH(g) - DfH(l), against vaporization into the real saturated vapor.
dvap_std_298 = species("H2O", "dHf_298_g") - species("H2O", "dHf_298_l")   # kJ mol-1
r298 = row_at("H2O", T0)
dvap_sat_298 = r298["h_vapor"] - r298["h_liquid"]
val.add("s31-w-dvap-std", dec(dvap_std_298, 2))               # 44.00
val.add("s31-w-dvap-sat", dec(dvap_sat_298, 2))               # 43.99
assert abs(dvap_std_298 - dvap_sat_298) < 0.05

# ---------------------------------------------------------------------------------------
# Lead: warming liquid water from 298 K to its normal boiling point, then boiling it
# ---------------------------------------------------------------------------------------
wb = nbp_row("H2O")
w_Tb = wb["T"]
w_dvap_b = wb["h_vapor"] - wb["h_liquid"]                     # kJ mol-1 at 1 atm
w_warm = wb["h_liquid"] - r298["h_liquid"]                    # kJ mol-1, liquid 298.15 K -> Tb
val.add("s31-lead-T", f"{T0:.0f}")                            # 298 K
val.add("s31-lead-warm", dec(w_warm, 2))                      # 5.66
val.add("s31-w-Tb", dec(w_Tb, 2))                             # 373.12
val.add("s31-w-dvap", dec(w_dvap_b, 2))                       # 40.65
val.add("s31-lead-ratio", sig(w_dvap_b / w_warm, 2))          # 7.2

# ---------------------------------------------------------------------------------------
# Table: enthalpies of vaporization at the normal boiling point (all at 1 atm, WebBook fluids)
# ---------------------------------------------------------------------------------------
TAB = [("n2", "N2"), ("nh3", "NH3"), ("bz", "C6H6"), ("meoh", "CH3OH"), ("w", "H2O")]
tab = {}
for tag, sp in TAB:
    r = nbp_row(sp)
    tab[tag] = (r["T"], r["h_vapor"] - r["h_liquid"])
    val.add(f"s31-tab-{tag}-Tb", dec(r["T"], 2))
    val.add(f"s31-tab-{tag}-dvap", dec(r["h_vapor"] - r["h_liquid"], 2))
    val.add(f"s31-tab-{tag}-M", dec(species(sp, "molar_mass"), 2))   # g mol-1, WebBook
val.add("s31-nh3-n2-ratio", sig(tab["nh3"][1] / tab["n2"][1], 2))  # 4.2
assert tab["meoh"][1] > tab["bz"][1] and tab["w"][1] == max(v[1] for v in tab.values())

# ---------------------------------------------------------------------------------------
# Water at its triple point: fusion, vaporization and sublimation (figure and text)
# ---------------------------------------------------------------------------------------
Mw = species("H2O", "molar_mass")                             # g mol-1
rtp = row_at("H2O", STD["T_triple_water"]["value"])
h_ice = species("H2O", "ice_enthalpy_triple_point") * Mw / 1e6     # J kg-1 -> kJ mol-1
tp_fus = rtp["h_liquid"] - h_ice
tp_vap = rtp["h_vapor"] - rtp["h_liquid"]
tp_sub = rtp["h_vapor"] - h_ice
assert abs(tp_fus + tp_vap - tp_sub) < 1e-9
# printed values add up exactly at two decimals
assert abs(float(dec(tp_fus, 2)) + float(dec(tp_vap, 2)) - float(dec(tp_sub, 2))) < 1e-9
val.add("s31-tp-T", dec(rtp["T"], 2))                         # 273.16
val.add("s31-tp-fus", dec(tp_fus, 2))                         # 6.01
val.add("s31-tp-vap", dec(tp_vap, 2))                         # 45.05
val.add("s31-tp-sub", dec(tp_sub, 2))                         # 51.06
val.add("s31-tp-ratio", sig(tp_vap / tp_fus, 2))              # 7.5
val.add("s31-ice-fus-kg", sig(tp_fus / Mw * 1e3, 3))          # 333 kJ kg-1

# In practice: dry ice
co2_sub = species("CO2", "dHsub")                             # kJ mol-1 at 195 K
co2_T = DATA["species"]["CO2"]["dHsub"]["T"]
Mco2 = species("CO2", "molar_mass")
co2_kg = co2_sub / Mco2 * 1e3                                 # kJ kg-1
val.add("s31-co2-sub", dec(co2_sub, 1))                       # 25.2
val.add("s31-co2-T", f"{co2_T:.0f}")                          # 195 K
val.add("s31-co2-Tc-mag", f"{abs(co2_T - TC0):.0f}")
val.add("s31-co2-kg", sig(co2_kg, 3))                         # 573 kJ kg-1
val.add("s31-co2-ice-ratio", sig(co2_kg / (tp_fus / Mw * 1e3), 2))   # 1.7

# ---------------------------------------------------------------------------------------
# Reaction enthalpy: combustion of methane (measured), the equation halved and reversed
# ---------------------------------------------------------------------------------------
ch4_c = species("CH4", "dHc_298_g_measured")                  # -890.7
val.add("s31-xi-one", "1")                                   # a mole of reaction
val.add("s31-ch4-c", mag(ch4_c, 1))                           # 890.7 (minus in TeX)
val.add("s31-ch4-c-half", mag(ch4_c / 2, 1))                  # 445.4 (precision of the input)
Mch4 = species("CH4", "molar_mass")
val.add("s31-ch4-c-g", sig(-ch4_c / Mch4, 3))                 # 55.5 kJ g-1

# ---------------------------------------------------------------------------------------
# Worked example: fermentation of glucose from two enthalpies of combustion (Hess)
# C6H12O6(s) -> 2 C2H5OH(l) + 2 CO2(g)
# ---------------------------------------------------------------------------------------
glu_c = species("C6H12O6", "dHc_298_s")                       # -2805.0
eth_c = species("C2H5OH", "dHc_298_l")                        # -1367.6
ferm = glu_c - 2 * eth_c
val.add("s31-glu-c", mag(glu_c, 1))
val.add("s31-eth-c", mag(eth_c, 1))
val.add("s31-eth-c2", mag(2 * eth_c, 1))                      # 2735.2
val.add("s31-ferm", mag(ferm, 1))                             # 69.8 (negative)
assert ferm < 0
val.add("s31-ferm-pct", sig(100 * -ferm / -glu_c, 2))         # 2.5 % of the combustion enthalpy
# Your turn: sucrose, C12H22O11(s) + H2O(l) -> 4 C2H5OH(l) + 4 CO2(g)
suc_c = species("C12H22O11", "dHc_298_s")                     # -5643.4
suc_ferm = suc_c - 4 * eth_c
val.add("s31-suc-c", mag(suc_c, 1))
val.add("s31-suc-ferm", mag(suc_ferm, 1))                     # 173.0 (negative)
assert suc_ferm < 0

# ---------------------------------------------------------------------------------------
# Delta H versus Delta U
# ---------------------------------------------------------------------------------------
# Vaporization of water at its normal boiling point
RT_b = R * w_Tb / 1e3                                         # kJ mol-1
val.add("s31-w-RTb", dec(RT_b, 2))                            # 3.10
val.add("s31-w-dvapU", dec(w_dvap_b - RT_b, 2))               # 37.55
val.add("s31-w-RT-pct", sig(100 * RT_b / w_dvap_b, 2))        # 7.6
val.add("s31-w-dvapU-pct", sig(100 * (1 - RT_b / w_dvap_b), 2))  # 92
Vg = R * w_Tb / ATM * 1e3                                     # L mol-1, ideal vapor at 1 atm
rho298 = [r["rho"] for r in species("H2O", "liquid_density_isobar_1bar")
          if abs(r["T"] - T0) < 1e-6][0]                      # mol L-1
Vl = 1 / rho298                                               # L mol-1
val.add("s31-w-Vg", sig(Vg, 3))                               # 30.6 L
val.add("s31-w-Vl-ml", sig(Vl * 1e3, 4))                      # 18.07 mL
val.add("s31-w-Vl-pct", sig(100 * Vl / Vg, 1))                # 0.06 %

# Combustion of methane, Delta nu_g = -2, at 298.15 K
RT0 = R * T0 / 1e3
val.add("s31-ch4-2RT", dec(2 * RT0, 2))                       # 4.96
ch4_cU = ch4_c + 2 * RT0
val.add("s31-ch4-cU", mag(ch4_cU, 1))                         # 885.7 (negative)
val.add("s31-ch4-cU-pct", sig(100 * (ch4_cU - ch4_c) / -ch4_c, 1))   # 0.6
ch4_unc = float(DATA["species"]["CH4"]["dHc_298_g_measured"]["uncertainty"].split()[-1])
val.add("s31-ch4-unc", dec(ch4_unc, 1))                       # 0.4 kJ mol-1
val.add("s31-ch4-2RT-unc", sig(2 * RT0 / ch4_unc, 2))         # 12 times the uncertainty

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 hydrogen: 2 H2(g) + O2(g) -> 2 H2O(l); combustion enthalpy of H2 = DfH(H2O, l), printed
# at 0.1 kJ/mol, the precision of the formation table in Section 3.2 (chapter editor, flag C3)
h2_c = round(species("H2O", "dHf_298_l"), 1)                  # -285.8
e1_H = 2 * h2_c
val.add("s31-e1-h2c", mag(h2_c, 1))                           # 285.8
val.add("s31-e1-H", mag(e1_H, 1))                             # 571.6

# E2 liquid nitrogen boiling off in a storage dewar
Mn2 = species("N2", "molar_mass")
n2b = nbp_row("N2")
n2_dvap = n2b["h_vapor"] - n2b["h_liquid"]
e2_m, e2_t = 2.50, 24.0                                       # kg per day, h
e2_n = e2_m * 1e3 / Mn2
e2_q = e2_n * n2_dvap                                         # kJ
e2_P = e2_q * 1e3 / (e2_t * 3600)                             # W
val.add("s31-e2-m", "2.50")
val.add("s31-kg-exp", "3")                                   # 1 kg = 10^3 g
val.add("s31-e2-t", "24.0")
val.add("s31-e2-n", sig(e2_n, 3))
val.add("s31-e2-q", sig(e2_q, 3))
assert abs(e2_t * 3600 - 8.64e4) < 1e-6
val.add("s31-e2-ts-man", "8.64")
val.add("s31-e2-ts-exp", "4")
val.add("s31-e2-P", sig(e2_P, 3))
val.add("s31-n2-M", dec(Mn2, 4))

# E3 ice subliming in a frost-free freezer (triple-point values)
e3_m = 10.0
e3_n = e3_m / Mw
e3_q = e3_n * tp_sub
val.add("s31-e3-m", "10.0")
val.add("s31-w-M", dec(Mw, 4))
val.add("s31-e3-n", sig(e3_n, 3))
val.add("s31-e3-q", sig(e3_q, 3))

# E4 liquid ammonia boiling at its normal boiling point: Delta_vap U = Delta_vap H - R T_b
# (replaces an ethanol combustion that repeated Example ex-ch03-cal-bomb; chapter flag C6)
nh3_Tb, nh3_dvap = tab["nh3"]
e4_RT = R * nh3_Tb / 1e3                                      # kJ mol-1
val.add("s31-e4-RT", dec(e4_RT, 2))                           # 1.99
val.add("s31-e4-U", dec(float(dec(nh3_dvap, 2)) - float(dec(e4_RT, 2)), 2))   # 21.34, printed inputs
val.add("s31-e4-pct", sig(100 * e4_RT / nh3_dvap, 2))         # 8.5 %

# E5 a steam burn: 1.00 g of steam condensing at the normal boiling point, then cooling to 310 K
e5_m, e5_T = 1.00, 310.0
e5_n = e5_m / Mw
cpw = species("H2O", "cp_liquid_298K_1bar")                  # J K-1 mol-1
e5_dT = w_Tb - e5_T
e5_cond = e5_n * w_dvap_b                                     # kJ
e5_cool = e5_n * cpw * e5_dT / 1e3                            # kJ
val.add("s31-e5-m", "1.00")
val.add("s31-e5-T", "310")
val.add("s31-e5-n", sig(e5_n, 3))
val.add("s31-e5-dT", f"{e5_dT:.0f}")                          # 63 K (310 K sets the precision)
val.add("s31-w-cp", sig(cpw, 4))                              # 75.33
val.add("s31-e5-cond", sig(e5_cond, 3))                       # 2.26 kJ
val.add("s31-e5-cool", sig(e5_cool, 2))                       # 0.26 kJ (2 s.f. from 63 K)
val.add("s31-e5-total", sig(e5_cond + e5_cool, 3))            # 2.52 kJ
val.add("s31-e5-ratio", sig((e5_cond + e5_cool) / e5_cool, 1))  # about 10 (cooling term to 2 s.f.)

# P1 methane burning to water vapor: CH4 + 2 O2 -> CO2 + 2 H2O(g)
p1_H = ch4_c + 2 * dvap_std_298
val.add("s31-p1-2vap", dec(2 * dvap_std_298, 2))              # 88.01
val.add("s31-p1-H", mag(p1_H, 1))                             # 802.7 (negative)
val.add("s31-p1-pct", sig(100 * p1_H / ch4_c, 3))             # 90.1
val.add("s31-p1-g", sig(-p1_H / Mch4, 3))                    # kJ per gram of methane
val.add("s31-ch4-M", dec(Mch4, 4))

# P2 a fermenter: heat released per kilogram of glucose, and the enthalpy kept in the ethanol
Mglu = species("C6H12O6", "molar_mass")
p2_m = 1.00
p2_n = p2_m * 1e3 / Mglu
p2_q = p2_n * ferm                                            # kJ (negative: released)
val.add("s31-p2-m", "1.00")
val.add("s31-glu-M", dec(Mglu, 4))
val.add("s31-p2-n", sig(p2_n, 3))
val.add("s31-p2-q", sig(-p2_q, 3))                            # 387 kJ released
# (b) work done on the atmosphere by the escaping CO2: Delta nu_g = +2, p Delta V = 2RT per mole
p2_w = p2_n * 2 * RT0                                         # kJ
val.add("s31-p2-2RT", dec(2 * RT0, 2))                        # 4.96 kJ mol-1
val.add("s31-p2-w", sig(p2_w, 3))                             # 27.5 kJ

# ---------------------------------------------------------------------------------------
# Figure: enthalpy levels of ice, liquid water and water vapor at the triple point (schematic
# drawn to scale from these values)
# ---------------------------------------------------------------------------------------
val.add("s31-fig-levels-alt", (
    "Enthalpy-level diagram of water at its triple point: the sublimation arrow from ice to "
    "vapor equals the fusion and vaporization arrows stacked end to end."))
val.add("s31-fig-levels-long", (
    f"Drawn to scale, at {dec(rtp['T'], 2)} K. Three horizontal lines mark the molar enthalpy of "
    "ice at the bottom, of liquid water a little higher, and of water vapor far above both. On "
    "the left, a short upward arrow from ice to liquid is labeled with the enthalpy of fusion, "
    f"{dec(tp_fus, 2)} kJ per mole, and a long upward arrow from liquid to vapor, starting where "
    f"the first ends, with the enthalpy of vaporization, {dec(tp_vap, 2)} kJ per mole. On the "
    "right, a single upward arrow runs from ice directly to vapor and is labeled with the "
    f"enthalpy of sublimation, {dec(tp_sub, 2)} kJ per mole, the sum of the other two."))

for key, text in val.items:                    # values are pasted into TeX
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

with open(os.path.join(ROOT, "figures", "src", "ch03_01_values.tex"), "w",
          encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch03/ch03_01.py; do not edit.\n")
    fh.write("\\def\\trnT{%s}\n" % dec(rtp["T"], 2))
    fh.write("\\def\\trnFus{%s}\n" % dec(tp_fus, 2))
    fh.write("\\def\\trnVap{%s}\n" % dec(tp_vap, 2))
    fh.write("\\def\\trnSub{%s}\n" % dec(tp_sub, 2))

print(f"lead warm {w_warm:.4f} vap {w_dvap_b:.4f} ratio {w_dvap_b / w_warm:.3f}")
print(f"tp fus {tp_fus:.4f} vap {tp_vap:.4f} sub {tp_sub:.4f}; n2 dev {n2_dev:.2f} J/mol")
print(f"std vap 298 {dvap_std_298:.4f} sat {dvap_sat_298:.4f}; co2 {co2_kg:.1f} kJ/kg")
print(f"ferm {ferm:.2f} sucrose {suc_ferm:.2f}; ch4 cU {ch4_cU:.3f}; Vg {Vg:.3f} Vl {Vl:.5f}")
print(f"E1 H {e1_H:.3f}; E2 n {e2_n:.3f} q {e2_q:.2f} P {e2_P:.3f}; E3 {e3_q:.3f}; E4 RT {e4_RT:.4f}")
print(f"E5 cond {e5_cond:.4f} cool {e5_cool:.4f}; P1 {p1_H:.3f}; P2 q {p2_q:.2f}")
print({k: v for k, v in val.items if k.startswith("s31-tab")})
