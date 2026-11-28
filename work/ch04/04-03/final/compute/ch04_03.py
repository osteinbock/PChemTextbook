"""Section 4.3 Heat engines and the Carnot cycle: every number, the figures and their data.

Writes compute/out/ch04_03.tex (values for the text, boxes, captions, alt text, long descriptions,
exercises and solutions), figures/ch04_03_cycle.{pdf,svg,csv} (the Carnot cycle on a p-V diagram)
and figures/src/ch04_03_values.tex (the arrow widths and labels of the energy-flow schematic,
figures/src/ch04_03_flows.tex).

Registry values used: the gas constant (k_B N_A); 273.15 K for converting Celsius temperatures;
the NETL supercritical coal plant (main-steam temperature, condenser pressure and its saturation
temperature, cooling-water temperatures, net HHV efficiency); the EIA fleet heat rates of 2025 and
the 3,412 Btu per kWh factor; the Fraunhofer ISE field-trial seasonal performance factors of
air-source and ground-source heat pumps; formation enthalpies of CH4(g), CO2(g) and H2O(l); the
molar heat capacity and molar mass of liquid water.

Conditions that are not measurements (the amount and temperatures of the ideal-gas cycle, the
indoor and outdoor temperatures at which a heat pump or a freezer is compared with its limit, the
data of exercises) are chosen here, once, and reach the text through \\val like every computed
result. The Fraunhofer source gives no reservoir temperatures, so the Carnot comparison of the
heat pumps uses temperatures chosen and stated in the text (registry note).

Registry numbers check (work/ch04/flags_registry.json), as it affects this section:
  N3  The steam temperature is given to the degree (593 degC), so it is printed as 866 K and the
      Carnot limit to three figures (64.0%); the condenser temperature rests on a pressure given
      to three figures (50.8 mmHg), which fixes T to about 0.02 K, so it is printed as 311.5 K.
  N2  The main-steam pressure is a gauge pressure; it is not used here.
  N9  The EIA heat rates do not state an HHV or LHV basis. The text quotes the fleet efficiencies
      only as fleet averages and never sets them against NETL's HHV efficiency; problem P1 states
      its assumption explicitly.
  N8  No refrigerator COP is in the registry; the section gives only the Carnot limit of a freezer
      at chosen temperatures.
  N1, N4-N7, N10 concern other sections.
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

R = gas_constant()                       # J K-1 mol-1 (exact: k_B N_A)
BAR, LITRE = 1e5, 1e-3                   # Pa per bar, m3 per L (definitions)
ZERO_C = DATA["standards"]["T_celsius_zero"]["value"]   # 273.15 K
MAT = DATA["materials"]
FIG = os.path.join(ROOT, "figures")
os.makedirs(os.path.join(FIG, "src"), exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"
GOLDB = "#E7DCC4"

val = Values("ch04_03")


def kelvin(theta_c):
    """Celsius to kelvin, keeping the decimal places of the input (formatting.md sec. 7)."""
    return theta_c + ZERO_C


def pct(x, decimals=0):
    return f"{100 * x:.{decimals}f}"


# =================================================================================================
# 1. The Carnot cycle of an ideal gas (figure, derivation numbers, text)
#    1.00 mol of a monatomic ideal gas (C_V,m = 3/2 R), T_hot = 600 K, T_cold = 300 K,
#    V_1 = 5.00 L, V_2 = 15.0 L. States numbered 1 to 4 (packet sec. 4).
# =================================================================================================
cy_n, cy_Th, cy_Tc = 1.00, 600.0, 300.0
CV_MONO = 1.5 * R
cy_V1, cy_V2 = 5.00, 15.0                                   # L
cy_fac = (cy_Th / cy_Tc) ** (CV_MONO / R)                   # V3/V2 = V4/V1 (adiabats)
cy_V3, cy_V4 = cy_V2 * cy_fac, cy_V1 * cy_fac


def p_bar(n, T, V_L):
    return n * R * T / (V_L * LITRE) / BAR


cy_p = [p_bar(cy_n, cy_Th, cy_V1), p_bar(cy_n, cy_Th, cy_V2),
        p_bar(cy_n, cy_Tc, cy_V3), p_bar(cy_n, cy_Tc, cy_V4)]
q_hot = cy_n * R * cy_Th * math.log(cy_V2 / cy_V1)          # J, step 1 -> 2
q_cold = cy_n * R * cy_Tc * math.log(cy_V4 / cy_V3)         # J, step 3 -> 4 (negative)
w12, w34 = -q_hot, -q_cold
w23 = cy_n * CV_MONO * (cy_Tc - cy_Th)                      # adiabatic expansion (negative)
w41 = cy_n * CV_MONO * (cy_Th - cy_Tc)                      # adiabatic compression (positive)
w_net = w12 + w23 + w34 + w41
eta_cy = -w_net / q_hot
assert abs(w_net + q_hot + q_cold) < 1e-9                   # first law over the cycle
assert abs(eta_cy - (1 - cy_Tc / cy_Th)) < 1e-12            # Carnot efficiency
assert abs(q_hot / cy_Th + q_cold / cy_Tc) < 1e-9           # cyclic integral of dq_rev/T = 0
# adiabats: T V^(R/C_V,m) constant
assert abs(cy_Th * cy_V2 ** (R / CV_MONO) - cy_Tc * cy_V3 ** (R / CV_MONO)) < 1e-9
assert abs(cy_Tc * cy_V4 ** (R / CV_MONO) - cy_Th * cy_V1 ** (R / CV_MONO)) < 1e-9

val.add("s43-cy-n", "1.00")
val.add("s43-cy-Th", f"{cy_Th:.0f}")
val.add("s43-cy-Tc", f"{cy_Tc:.0f}")
val.add("s43-cy-V1", f"{cy_V1:.2f}")
val.add("s43-cy-V2", f"{cy_V2:.1f}")
val.add("s43-cy-V3", sig(cy_V3))
val.add("s43-cy-V4", sig(cy_V4))
val.add("s43-cy-r", sig(cy_V2 / cy_V1))                     # V2/V1 = V3/V4
val.add("s43-cy-ln", sig(math.log(cy_V2 / cy_V1), 4))
val.add("s43-cy-fac", sig(cy_fac, 4))
val.add("s43-cy-p1", sig(cy_p[0]))
val.add("s43-cy-p2", sig(cy_p[1]))
val.add("s43-cy-p3", sig(cy_p[2]))
val.add("s43-cy-p4", sig(cy_p[3]))
val.add("s43-cy-qh", sig(q_hot / 1e3))                      # kJ
val.add("s43-cy-qc", sig(q_cold / 1e3))                     # kJ, signed
val.add("s43-cy-qc-mag", sig(-q_cold / 1e3))
val.add("s43-cy-w", sig(w_net / 1e3))                       # kJ, signed (negative)
val.add("s43-cy-w-mag", sig(-w_net / 1e3))
val.add("s43-cy-wad", sig(-w23 / 1e3))                      # magnitude of each adiabatic work
val.add("s43-cy-qhT", sig(q_hot / cy_Th, 3))                # J K-1
val.add("s43-cy-eta", sig(eta_cy, 3))
val.add("s43-cy-eta-pct", pct(eta_cy))
val.add("s43-cy-cvm", sig(CV_MONO, 4))

# Heat taken in across a finite temperature gap: the gas of an otherwise reversible engine absorbs
# its heat at 500 K from the 600 K reservoir (cold side unchanged at 300 K)
gp_Tgas = 500.0
gp_eta = 1 - cy_Tc / gp_Tgas
gp_dS = 1000.0 * (1 / gp_Tgas - 1 / cy_Th)                  # J K-1 created per kJ crossing the gap
val.add("s43-gp-Tgas", f"{gp_Tgas:.0f}")
val.add("s43-gp-eta", f"{gp_eta:.3f}")
val.add("s43-gp-dS", sig(gp_dS))
val.add("s43-gp-q", "1.00")

# Irreversible isothermal expansion (Clausius inequality): 1.00 mol of ideal gas at 300 K doubles
# its volume in one step against a constant external pressure equal to its final pressure, in a
# bath at 300 K; q = -w = p_f (V_f - V_i) = nRT (1 - V_i/V_f); Delta S = nR ln(V_f/V_i)
ir_n, ir_T, ir_r = 1.00, 300.0, 2.0
ir_q = ir_n * R * ir_T * (1 - 1 / ir_r)
ir_qT = ir_q / ir_T
ir_dS = ir_n * R * math.log(ir_r)
val.add("s43-ir-n", "1.00")
val.add("s43-ir-T", "300")
val.add("s43-ir-q", sig(ir_q / 1e3))                        # kJ
# q/T and Delta S carry a guard digit, so that their printed difference matches the true one
val.add("s43-ir-qT", sig(ir_qT, 4))                         # J K-1
val.add("s43-ir-dS", sig(ir_dS, 4))
val.add("s43-ir-gen", sig(ir_dS - ir_qT))
assert abs(float(sig(ir_dS, 4)) - float(sig(ir_qT, 4)) - float(sig(ir_dS - ir_qT))) < 0.0051
assert ir_dS > ir_qT

# =================================================================================================
# 2. A real power plant: NETL supercritical pulverized-coal reference plant (Case B12A)
# =================================================================================================
PL = MAT["steam_power_plant_sc_pc"]
pl_steam_C = PL["main_steam_temperature"]["value"]          # 593 degC, to the degree
pl_Th = kelvin(pl_steam_C)                                  # 866.15 K -> printed 866 K (N3)
pl_Th_print = round(pl_Th)                                  # 866
pl_Tc = PL["condenser_saturation_T"]["value"]               # 311.53655 K
pl_Tc_print = round(pl_Tc, 1)                               # 311.5 K (N3)
pl_pcond = PL["condenser_pressure"]["value"]                # 50.8 mmHg
MMHG = DATA["standards"]["atm"]["value"] / DATA["standards"]["torr_per_atm"]["value"]
pl_pcond_kPa = pl_pcond * MMHG / 1e3
pl_cw_in, pl_cw_out = (PL["cooling_water_inlet_temperature"]["value"],
                       PL["cooling_water_outlet_temperature"]["value"])
pl_eta = PL["net_efficiency_hhv"]["value"] / 100            # 0.402
# Carnot limit from the printed temperatures (they reproduce the full-precision value to 3 figures)
pl_etaC = 1 - pl_Tc_print / pl_Th_print
assert abs(pl_etaC - (1 - pl_Tc / pl_Th)) < 5e-4
pl_frac = 100 * pl_eta / float(f"{pl_etaC:.3f}")            # actual as a percentage of the limit
pl_rej = (1 - pl_eta) / pl_eta                              # heat rejected per unit electricity
pl_rejC = (1 - pl_etaC) / pl_etaC
pl_in = 1 / pl_eta                                          # heat input per unit electricity
val.add("s43-pl-steam-C", f"{pl_steam_C:.0f}")
val.add("s43-pl-Th", f"{pl_Th_print:.0f}")
val.add("s43-pl-Tc", f"{pl_Tc_print:.1f}")
val.add("s43-pl-Tc-C", f"{pl_Tc - ZERO_C:.1f}")
val.add("s43-pl-pcond", f"{pl_pcond:.1f}")
val.add("s43-pl-pcond-kPa", sig(pl_pcond_kPa))
val.add("s43-pl-cw-in", f"{pl_cw_in:.0f}")
val.add("s43-pl-cw-out", f"{pl_cw_out:.0f}")
val.add("s43-pl-cw-in-K", f"{kelvin(pl_cw_in):.0f}")
val.add("s43-pl-ratio", f"{pl_Tc_print / pl_Th_print:.3f}")
val.add("s43-pl-etaC", f"{pl_etaC:.3f}")
val.add("s43-pl-etaC-pct", pct(pl_etaC, 1))
val.add("s43-pl-eta", f"{pl_eta:.3f}")
val.add("s43-pl-eta-pct", pct(pl_eta, 1))
val.add("s43-pl-frac", f"{pl_frac:.0f}")
val.add("s43-pl-1meta", f"{1 - pl_eta:.3f}")
val.add("s43-pl-1metaC", f"{1 - pl_etaC:.3f}")
val.add("s43-pl-in", sig(pl_in))
val.add("s43-pl-rej", sig(pl_rej))
val.add("s43-pl-rejC", sig(pl_rejC))
val.add("s43-pl-rejx", sig(pl_rej / pl_rejC))              # real / minimum, from full precision
val.add("s43-pl-rej-pct", pct(1 - pl_eta))                  # percent of the heat input, rounded
val.add("s43-pl-eta-pct0", pct(pl_eta))
# Your turn: the cooling-water inlet temperature as the cold reservoir
yt_Tc = round(kelvin(pl_cw_in))                             # 289 K
yt_etaC = 1 - yt_Tc / pl_Th_print
assert abs(yt_etaC - (1 - kelvin(pl_cw_in) / pl_Th)) < 5e-4
val.add("s43-yt-etaC-pct", pct(yt_etaC, 1))
val.add("s43-yt-gain", pct(yt_etaC - pl_etaC, 1))           # percentage points
# Which lever moves the limit more: a condenser 10 K colder or steam 10 K hotter
lv_d = 10
lv_cold = 1 - (pl_Tc_print - lv_d) / pl_Th_print
lv_hot = 1 - pl_Tc_print / (pl_Th_print + lv_d)
val.add("s43-lv-d", f"{lv_d:d}")
val.add("s43-lv-cold-pct", pct(lv_cold, 1))
val.add("s43-lv-hot-pct", pct(lv_hot, 1))
assert lv_cold > lv_hot
# Clausius inequality for the plant, per 1.00 MJ of heat released by its coal (the basis of NETL's
# net efficiency). The text credits that heat at the steam temperature and charges all the heat not
# turned into electricity at the condenser temperature; the coal burns hotter and the heat leaves to
# colder cooling water and air, so the true sum is more negative (the plant creates at least this much)
cl_qh = 1.00e6
cl_qc = -(1 - pl_eta) * cl_qh
val.add("s43-cl-qc-mag", f"{-cl_qc / 1e6:.3f}")             # MJ
cl_sum = cl_qh / pl_Th_print + cl_qc / pl_Tc_print          # J K-1, negative
val.add("s43-cl-qh", "1.00")
val.add("s43-cl-qc", f"{cl_qc / 1e6:.3f}")                  # MJ, signed
val.add("s43-cl-t1", f"{cl_qh / pl_Th_print:.0f}")          # J K-1
val.add("s43-cl-t2", f"{cl_qc / pl_Tc_print:.0f}")          # J K-1, signed
val.add("s43-cl-sum", f"{cl_sum:.0f}")
val.add("s43-cl-sum-mag", f"{-cl_sum:.0f}")
assert int(f"{cl_qh / pl_Th_print:.0f}") + int(f"{cl_qc / pl_Tc_print:.0f}") == int(f"{cl_sum:.0f}")

# US fleet averages, 2025 (EIA): efficiency = 3412 Btu/kWh / heat rate (basis not stated, N9)
FL = MAT["us_power_fleet_2025"]
btu = FL["btu_per_kwh"]["value"]
fl = {k: btu / FL["heat_rate_" + k]["value"] for k in ("coal", "natural_gas", "nuclear")}
val.add("s43-fl-coal-pct", pct(fl["coal"], 1))
val.add("s43-fl-gas-pct", pct(fl["natural_gas"], 1))
val.add("s43-fl-nuc-pct", pct(fl["nuclear"], 1))
val.add("s43-fl-coal-rate", f"{FL['heat_rate_coal']['value']:,}")
val.add("s43-fl-btu", f"{btu:,}")

# =================================================================================================
# 3. Clausius statement, refrigerator and heat pump
# =================================================================================================
# Freezer at -18 degC in a kitchen at 22 degC (chosen conditions)
fz_Tc, fz_Th = kelvin(-18), kelvin(22)
fz_Tc_p, fz_Th_p = round(fz_Tc), round(fz_Th)               # 255 K, 295 K
fz_cop = fz_Tc / (fz_Th - fz_Tc)                            # difference 40 K: two figures
val.add("s43-fz-Tc-C", "-18")
val.add("s43-fz-Th-C", "22")
val.add("s43-fz-Tc", f"{fz_Tc_p:.0f}")
val.add("s43-fz-Th", f"{fz_Th_p:.0f}")
val.add("s43-fz-dT", f"{fz_Th_p - fz_Tc_p:.0f}")
val.add("s43-fz-cop", sig(fz_cop, 2))
val.add("s43-fz-wmin", sig(1 / fz_cop, 2))                  # J of work per J removed, at least
# 1.00 kJ flowing by itself from the freezer interior to the kitchen (Clausius statement)
cs_q = 1000.0
cs_dS_cold, cs_dS_hot = -cs_q / fz_Tc, cs_q / fz_Th
cs_dS = cs_dS_cold + cs_dS_hot
val.add("s43-cs-q", "1.00")
val.add("s43-cs-dSc", f"{cs_dS_cold:.2f}")                  # signed
val.add("s43-cs-dSh", f"{cs_dS_hot:.2f}")
val.add("s43-cs-dS", f"{cs_dS:.2f}")                        # signed, negative
assert abs(float(f"{cs_dS_cold:.2f}") + float(f"{cs_dS_hot:.2f}") - float(f"{cs_dS:.2f}")) < 0.011

# Heat pump: heat delivered to floor heating at 35 degC from outdoor air at 0 degC (chosen), and
# from the ground at 10 degC (chosen); measured seasonal performance factors (Fraunhofer ISE)
HP = MAT["heat_pump_field_trial"]
spf_air, spf_gnd = HP["spf_air_source"]["value"], HP["spf_ground_source"]["value"]
spf_air_lo, spf_air_hi = HP["spf_air_source"]["range"]
hp_Th, hp_Tc_air, hp_Tc_gnd = kelvin(35), kelvin(0), kelvin(10)
cop_air = hp_Th / (hp_Th - hp_Tc_air)
cop_gnd = hp_Th / (hp_Th - hp_Tc_gnd)
val.add("s43-hp-Th-C", "35")
val.add("s43-hp-Tc-C", "0")
val.add("s43-hp-gnd-C", "10")
val.add("s43-hp-Th", f"{round(hp_Th):.0f}")
val.add("s43-hp-Tc", f"{round(hp_Tc_air):.0f}")
val.add("s43-hp-gnd", f"{round(hp_Tc_gnd):.0f}")
val.add("s43-hp-dT", f"{round(hp_Th) - round(hp_Tc_air):.0f}")
val.add("s43-hp-copC", sig(cop_air, 2))
val.add("s43-hp-copC-gnd", sig(cop_gnd, 2))
val.add("s43-hp-spf", f"{spf_air:.1f}")
val.add("s43-hp-spf-lo", f"{spf_air_lo:.1f}")
val.add("s43-hp-spf-hi", f"{spf_air_hi:.1f}")
val.add("s43-hp-spf-gnd", f"{spf_gnd:.1f}")
val.add("s43-hp-frac", f"{100 * spf_air / cop_air:.0f}")   # from the unrounded limits
val.add("s43-hp-frac-gnd", f"{100 * spf_gnd / cop_gnd:.0f}")
# per 1.00 kJ of electrical work: heat delivered and heat drawn from outside; entropy balance
hp_w = 1.00
hp_qh, hp_qc = spf_air * hp_w, (spf_air - 1) * hp_w
hp_dS_in = hp_qh * 1e3 / round(hp_Th)
hp_dS_out = -hp_qc * 1e3 / round(hp_Tc_air)
hp_dS = hp_dS_in + hp_dS_out
val.add("s43-hp-w", "1.00")
val.add("s43-hp-qh", f"{hp_qh:.1f}")
val.add("s43-hp-qc", f"{hp_qc:.1f}")
val.add("s43-hp-dSin", f"{hp_dS_in:.1f}")
val.add("s43-hp-dSout", f"{hp_dS_out:.1f}")                 # signed
val.add("s43-hp-dS", f"{hp_dS:.1f}")
assert abs(float(f"{hp_dS_in:.1f}") + float(f"{hp_dS_out:.1f}") - float(f"{hp_dS:.1f}")) < 0.051
assert hp_dS > 0

# =================================================================================================
# 4. Energy-flow schematic: arrow widths and labels (figures/src/ch04_03_values.tex)
#    (a) the NETL plant per unit of heat released by its coal (the basis of its net efficiency):
#    net electricity 40%, the other 60% rejected to the surroundings (condenser and flue gas
#    together); (b) the air-source heat pump per unit of heat delivered to the house (SPF 3.1:
#    work 1/3.1, heat from outside 2.1/3.1)
# =================================================================================================
fa_w = pl_eta
fa_c = 1 - pl_eta
fb_w = 1 / spf_air
fb_c = 1 - fb_w
fa = {k: f"{100 * v:.0f}" for k, v in (("w", fa_w), ("c", fa_c))}
fb = {k: f"{100 * v:.0f}" for k, v in (("w", fb_w), ("c", fb_c))}
assert int(fa["w"]) + int(fa["c"]) == 100 and int(fb["w"]) + int(fb["c"]) == 100
with open(os.path.join(FIG, "src", "ch04_03_values.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch04/ch04_03.py; do not edit.\n")
    fh.write("\\def\\faw{%.4f}\n\\def\\fac{%.4f}\n" % (fa_w, fa_c))
    fh.write("\\def\\fbw{%.4f}\n\\def\\fbc{%.4f}\n" % (fb_w, fb_c))
    fh.write("\\def\\fawpct{%s}\n\\def\\facpct{%s}\n" % (fa["w"], fa["c"]))
    fh.write("\\def\\fbwpct{%s}\n\\def\\fbcpct{%s}\n" % (fb["w"], fb["c"]))
val.add("s43-fa-w", fa["w"])
val.add("s43-fa-c", fa["c"])
val.add("s43-fb-w", fb["w"])
val.add("s43-fb-c", fb["c"])
val.add("s43-flow-alt", (
    f"Two energy-flow diagrams: a power plant turns {fa['w']} percent of the heat it takes in into "
    f"work, and a heat pump delivers its work plus heat drawn from outdoors."))
val.add("s43-flow-long", (
    f"Two panels, each with a hot reservoir at the top, a cold reservoir at the bottom and the "
    f"device between them; arrow widths are proportional to the energies. Panel (a), a coal-fired "
    f"power plant: an arrow labeled q hot, 100 percent, runs down from the hot reservoir (burning "
    f"coal) into the engine; an arrow labeled minus w, {fa['w']} percent, leaves to the right as "
    f"work; an arrow labeled minus q cold, {fa['c']} percent, runs down into the cold reservoir "
    f"(cooling water and air). Panel (b), a heat pump: an arrow labeled q cold, {fb['c']} percent, "
    f"runs up from the cold reservoir (outdoor air) into the pump; an arrow labeled w, "
    f"{fb['w']} percent, enters from the right as electrical work; an arrow labeled minus q hot, "
    f"100 percent, runs up into the hot reservoir (the house). In both panels the work equals the "
    f"difference between the two heats."))

# =================================================================================================
# 5. Exercises and problems
# =================================================================================================
# E1 ocean thermal plant: warm surface water 25 degC, deep water 5 degC (chosen)
e1_Th, e1_Tc = kelvin(25), kelvin(5)
e1_eta = 1 - e1_Tc / e1_Th
val.add("s43-e1-Th-C", "25")
val.add("s43-e1-Tc-C", "5")
val.add("s43-e1-Th", f"{round(e1_Th):.0f}")
val.add("s43-e1-Tc", f"{round(e1_Tc):.0f}")
val.add("s43-e1-eta-pct", pct(e1_eta, 1))
val.add("s43-e1-in", sig(1 / e1_eta, 2))                    # heat per unit work at the limit
val.add("s43-e1-rej", sig(1 / e1_eta - 1, 2))               # heat rejected per unit work

# E2 Carnot engine between 650 K and 300 K that absorbs 50.0 kJ per cycle
e2_Th, e2_Tc, e2_qh = 650.0, 300.0, 50.0
e2_eta = 1 - e2_Tc / e2_Th
e2_w = -e2_eta * e2_qh
e2_qc = -(e2_qh + e2_w)
val.add("s43-e2-Th", "650")
val.add("s43-e2-Tc", "300")
val.add("s43-e2-qh", "50.0")
val.add("s43-e2-eta", f"{e2_eta:.3f}")
val.add("s43-e2-w", f"{e2_w:.1f}")                          # kJ, signed
val.add("s43-e2-w-mag", f"{-e2_w:.1f}")
val.add("s43-e2-qc", f"{e2_qc:.1f}")                        # kJ, signed
val.add("s43-e2-qhT", f"{1e3 * e2_qh / e2_Th:.1f}")         # J K-1
val.add("s43-e2-qcT", f"{1e3 * e2_qc / e2_Tc:.1f}")
assert abs(e2_qh / e2_Th + e2_qc / e2_Tc) < 1e-12

# E3 freezer at -18 degC in a kitchen at 22 degC: minimum work to remove 50.0 kJ
e3_qc = 50.0
e3_w = e3_qc / fz_cop
e3_qh = e3_qc + e3_w
val.add("s43-e3-qc", "50.0")
val.add("s43-e3-w", sig(e3_w, 2))
val.add("s43-e3-qh", f"{e3_qh:.1f}")                       # 50.0 + 7.8: tenths place

# E4 heat pump delivering at 35 degC on a mild day (10 degC) and a cold day (-10 degC)
e4_Tm, e4_Tk = kelvin(10), kelvin(-10)
e4_cm, e4_ck = hp_Th / (hp_Th - e4_Tm), hp_Th / (hp_Th - e4_Tk)
val.add("s43-e4-Tm-C", "10")
val.add("s43-e4-Tk-C", "-10")
val.add("s43-e4-Tm", f"{round(e4_Tm):.0f}")
val.add("s43-e4-Tk", f"{round(e4_Tk):.0f}")
val.add("s43-e4-dm", f"{round(hp_Th) - round(e4_Tm):.0f}")
val.add("s43-e4-dk", f"{round(hp_Th) - round(e4_Tk):.0f}")
val.add("s43-e4-cm", sig(e4_cm, 2))
val.add("s43-e4-ck", sig(e4_ck, 2))
val.add("s43-e4-ratio", sig(e4_cm / e4_ck, 2))
val.add("s43-e4-qh", "10.0")
val.add("s43-e4-wm", sig(10.0 / e4_cm, 2))
val.add("s43-e4-wk", sig(10.0 / e4_ck, 2))

# E5 Carnot cycle of 1.00 mol of a monatomic ideal gas, 500 K and 300 K, V1 = 10.0 L, V2 = 20.0 L
e5_n, e5_Th, e5_Tc, e5_V1, e5_V2 = 1.00, 500.0, 300.0, 10.0, 20.0
e5_fac = (e5_Th / e5_Tc) ** (CV_MONO / R)
e5_V3, e5_V4 = e5_V2 * e5_fac, e5_V1 * e5_fac
e5_q12 = e5_n * R * e5_Th * math.log(e5_V2 / e5_V1)
e5_q34 = e5_n * R * e5_Tc * math.log(e5_V4 / e5_V3)
e5_w23 = e5_n * CV_MONO * (e5_Tc - e5_Th)
e5_w = -(e5_q12 + e5_q34)
assert abs(e5_q12 / e5_Th + e5_q34 / e5_Tc) < 1e-9
val.add("s43-e5-n", f"{e5_n:.2f}")
val.add("s43-e5-Th", "500")
val.add("s43-e5-Tc", "300")
val.add("s43-e5-V1", "10.0")
val.add("s43-e5-V2", "20.0")
val.add("s43-e5-fac", sig(e5_fac, 4))
val.add("s43-e5-V3", sig(e5_V3))
val.add("s43-e5-V4", sig(e5_V4))
val.add("s43-e5-r", sig(e5_V2 / e5_V1))
val.add("s43-e5-ln", sig(math.log(e5_V2 / e5_V1), 4))
val.add("s43-e5-q12", sig(e5_q12 / 1e3))
val.add("s43-e5-q34", sig(e5_q34 / 1e3))                    # signed
val.add("s43-e5-q34-mag", sig(-e5_q34 / 1e3))
val.add("s43-e5-wad", sig(-e5_w23 / 1e3))                   # magnitude
val.add("s43-e5-w", sig(e5_w / 1e3))                        # signed
val.add("s43-e5-qhT", sig(e5_q12 / e5_Th))                  # J K-1
val.add("s43-e5-qcT", sig(e5_q34 / e5_Tc))                  # J K-1, signed
val.add("s43-e5-eta", sig(-e5_w / e5_q12))
val.add("s43-e5-etaC", sig(1 - e5_Tc / e5_Th))

# E6 an inventor's engine: 500 K and 300 K, absorbs 10.0 kJ, delivers 4.50 kJ of work per cycle
e6_Th, e6_Tc, e6_qh, e6_wby = 500.0, 300.0, 10.0, 4.50
e6_qc = -(e6_qh - e6_wby)
e6_sum = 1e3 * (e6_qh / e6_Th + e6_qc / e6_Tc)
e6_wmax = e6_qh * (1 - e6_Tc / e6_Th)
val.add("s43-e6-Th", "500")
val.add("s43-e6-Tc", "300")
val.add("s43-e6-qh", "10.0")
val.add("s43-e6-wby", "4.50")
val.add("s43-e6-qc", f"{e6_qc:.2f}")                        # kJ, signed
val.add("s43-e6-t1", f"{1e3 * e6_qh / e6_Th:.1f}")
val.add("s43-e6-t2", f"{1e3 * e6_qc / e6_Tc:.1f}")          # signed
val.add("s43-e6-sum", f"{e6_sum:.1f}")
val.add("s43-e6-wmax", f"{e6_wmax:.2f}")
assert e6_sum > 0

# P1 heating with methane: furnace against a gas-fired plant driving a heat pump
dHc = (species("CO2", "dHf_298_g") + 2 * species("H2O", "dHf_298_l")
       - species("CH4", "dHf_298_g"))                       # kJ mol-1 (O2: zero)
p1_heat_furnace = -dHc
p1_elec = fl["natural_gas"] * p1_heat_furnace
p1_heat_hp = spf_air * p1_elec
p1_ratio = p1_heat_hp / p1_heat_furnace
p1_spf_break = 1 / fl["natural_gas"]
val.add("s43-p1-dHc", f"{dHc:.1f}")
val.add("s43-p1-qf", f"{p1_heat_furnace:.0f}")
val.add("s43-p1-gas", f"{fl['natural_gas']:.4f}")         # 3412/7781, four figures each
val.add("s43-p1-elec", f"{p1_elec:.0f}")
val.add("s43-p1-qhp", sig(p1_heat_hp / 1e3, 2))             # MJ; the COP 3.1 has two figures
val.add("s43-p1-ratio", sig(p1_ratio, 2))
# the printed factors reproduce the printed electricity (0.4385 x 890 = 390)
assert round(round(fl["natural_gas"], 4) * round(p1_heat_furnace)) == round(p1_elec)
val.add("s43-p1-break", sig(p1_spf_break, 2))
val.add("s43-p1-gas-rate", f"{FL['heat_rate_natural_gas']['value']:,}")
for k in ("CO2", "CH4"):
    val.add(f"s43-p1-dHf-{k.lower()}", f"{species(k, 'dHf_298_g'):.3f}".rstrip("0").rstrip("."))
val.add("s43-p1-dHf-h2o", f"{species('H2O', 'dHf_298_l'):.2f}")

# P2 maximum work from 1.00 kg of hot water (360 K) cooling to its surroundings (290 K)
p2_m, p2_Ti, p2_T0 = 1.00, 360.0, 290.0
p2_n = 1000 * p2_m / species("H2O", "molar_mass")
p2_C = p2_n * species("H2O", "cp_liquid_298K_1bar")         # J K-1, taken constant
p2_q = p2_C * (p2_Ti - p2_T0)                               # heat given up by the water, J
p2_dS = p2_C * math.log(p2_T0 / p2_Ti)                      # entropy change of the water, J K-1
p2_wmax = p2_q + p2_T0 * p2_dS                              # = q - T0 |dS|
p2_frac = p2_wmax / p2_q
p2_etaC = 1 - p2_T0 / p2_Ti
val.add("s43-p2-m", "1.00")
val.add("s43-p2-Ti", "360")
val.add("s43-p2-T0", "290")
val.add("s43-p2-dT", f"{p2_Ti - p2_T0:.0f}")
val.add("s43-p2-g", f"{1000 * p2_m:.0f}")
val.add("s43-p2-M", f"{species('H2O', 'molar_mass')}")
val.add("s43-R", sig(R, 4))
val.add("s43-p2-n", sig(p2_n, 4))
val.add("s43-p2-cpm", f"{species('H2O', 'cp_liquid_298K_1bar'):.2f}")
val.add("s43-p2-C", sig(p2_C / 1e3, 4))                     # kJ K-1
val.add("s43-p2-q", sig(p2_q / 1e3, 4))                     # kJ (guard digit: a difference follows)
val.add("s43-p2-ln", sig(math.log(p2_T0 / p2_Ti), 4))       # signed
val.add("s43-p2-dS", sig(p2_dS))                            # J K-1, signed
val.add("s43-p2-dS-mag", sig(-p2_dS))                       # J K-1, magnitude
val.add("s43-p2-T0dS", sig(-p2_T0 * p2_dS / 1e3, 4))        # kJ, magnitude
assert abs(float(sig(p2_q / 1e3, 4)) - float(sig(-p2_T0 * p2_dS / 1e3, 4))
           - float(sig(p2_wmax / 1e3))) < 0.051
val.add("s43-p2-wmax", sig(p2_wmax / 1e3))
val.add("s43-p2-frac", pct(p2_frac, 1))
val.add("s43-p2-etaC", pct(p2_etaC, 1))

# =================================================================================================
# 6. Figure: the Carnot cycle on a p-V diagram
# =================================================================================================
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
N = 200
V12 = np.linspace(cy_V1, cy_V2, N)
V23 = np.linspace(cy_V2, cy_V3, N)
V34 = np.linspace(cy_V3, cy_V4, N)
V41 = np.linspace(cy_V4, cy_V1, N)
p12 = p_bar(cy_n, cy_Th, V12)
T23 = cy_Th * (cy_V2 / V23) ** (R / CV_MONO)
p23 = p_bar(cy_n, T23, V23)
p34 = p_bar(cy_n, cy_Tc, V34)
T41 = cy_Tc * (cy_V4 / V41) ** (R / CV_MONO)
p41 = p_bar(cy_n, T41, V41)
XLIM, YLIM = (0, 50), (-0.7, 11)                            # room below p = 0 for a label

fig, ax = plt.subplots(figsize=(3.25, 2.7))
ax.fill(np.concatenate([V12, V23, V34, V41]), np.concatenate([p12, p23, p34, p41]),
        color=GOLDB, lw=0, zorder=1)
ax.plot(V12, p12, color=GARNET, lw=1.6, zorder=3)
ax.plot(V34, p34, color=BLUE, lw=1.6, ls=(0, (5, 2)), zorder=3)
for V, p in ((V23, p23), (V41, p41)):
    ax.plot(V, p, color=DGOLD, lw=1.3, ls=(0, (6, 2, 1.5, 2)), zorder=3)


def mid_arrow(V, p, color, frac=0.5):
    i = int(frac * (len(V) - 1))
    ax.annotate("", xy=(V[i + 3], p[i + 3]), xytext=(V[i - 3], p[i - 3]),
                arrowprops=dict(arrowstyle="-|>,head_length=0.5,head_width=0.25", color=color,
                                lw=1.0), zorder=4)


mid_arrow(V12, p12, GARNET)
mid_arrow(V23, p23, DGOLD, 0.45)
mid_arrow(V34, p34, BLUE)
mid_arrow(V41, p41, DGOLD, 0.5)
pts = [(cy_V1, cy_p[0], "1", (-2.6, 0.1)), (cy_V2, cy_p[1], "2", (0.9, 0.15)),
       (cy_V3, cy_p[2], "3", (0.9, 0.1)), (cy_V4, cy_p[3], "4", (-2.8, -0.6))]
for V, p, lab, (dx, dy) in pts:
    ax.plot([V], [p], "o", ms=3.5, color=SLATE, zorder=5)
    ax.text(V + dx, p + dy, lab, fontsize=8, fontweight="bold")
ax.text(11.0, 7.4, "isotherm at $T_\\mathrm{hot}$,\n$q_\\mathrm{hot}$ absorbed", color=GARNET,
        fontsize=7.5, ha="left", va="center")
ax.text(29.0, 2.1, "adiabat", color=DGOLD, fontsize=7.5, ha="left", va="center")
ax.text(0.8, 3.6, "adiabat", color=DGOLD, fontsize=7.5, ha="left", va="center")
ax.text(24.0, -0.05, "isotherm at $T_\\mathrm{cold}$, heat released", color=BLUE, fontsize=7.5,
        ha="center", va="center")
# leader enters the shaded area across its own upper boundary (the adiabat), not the hot isotherm
ax.annotate("net work, $-w$\n= enclosed area", xy=(18.0, 1.75), xytext=(23.0, 4.9),
            fontsize=7.5, color=SLATE, ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=2, shrinkB=0))
ax.set_xlim(*XLIM)
ax.set_ylim(*YLIM)
ax.set_yticks(range(0, 11, 2))
ax.set_xlabel("Volume, $V$/L")
ax.set_ylabel("Pressure, $p$/bar")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch04_03_cycle." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch04_03_cycle.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Step", "Volume/L", "Pressure/bar", "Temperature/K"])
    for name, V, T in (("1 to 2, isotherm", V12, np.full(N, cy_Th)), ("2 to 3, adiabat", V23, T23),
                       ("3 to 4, isotherm", V34, np.full(N, cy_Tc)), ("4 to 1, adiabat", V41, T41)):
        for k in range(0, N, N // 5):
            w.writerow([name, f"{V[k]:.2f}", f"{p_bar(cy_n, T[k], V[k]):.3f}", f"{T[k]:.1f}"])
    w.writerow(["back at 1", f"{cy_V1:.2f}", f"{cy_p[0]:.3f}", f"{cy_Th:.1f}"])
val.add("s43-fig-cycle-alt", (
    "Pressure–volume diagram of a Carnot cycle: two isotherms and two adiabats enclose a shaded "
    "area, the net work done by the gas in one cycle."))
val.add("s43-fig-cycle-long", (
    f"The horizontal axis shows volume from {XLIM[0]} to {XLIM[1]} L, the vertical axis pressure "
    f"from 0 to {YLIM[1]} bar. The cycle of {cy_n:.2f} mol of a monatomic ideal gas runs "
    f"clockwise through four marked states. From state 1 ({cy_V1:.2f} L, {sig(cy_p[0])} bar) the "
    f"solid isotherm at {cy_Th:.0f} K falls to state 2 ({cy_V2:.1f} L, {sig(cy_p[1])} bar) while "
    f"the gas absorbs heat. A dash-dot adiabat then falls more steeply to state 3 "
    f"({sig(cy_V3)} L, {sig(cy_p[2])} bar). The dashed isotherm at {cy_Tc:.0f} K leads back to "
    f"state 4 ({sig(cy_V4)} L, {sig(cy_p[3])} bar) while the gas releases heat, and a second "
    f"adiabat rises steeply to state 1. The shaded region enclosed by the four curves is the net "
    f"work done by the gas, {sig(-w_net / 1e3)} kJ per cycle."))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("cycle: V3 %.3f V4 %.3f p %s qh %.2f qc %.2f w %.2f eta %.4f" % (
    cy_V3, cy_V4, [round(x, 4) for x in cy_p], q_hot, q_cold, w_net, eta_cy))
print("plant: Th %.2f Tc %.5f etaC %.5f (printed %.5f) frac %.2f rej %.4f rejC %.4f cl %.1f" % (
    pl_Th, pl_Tc, 1 - pl_Tc / pl_Th, pl_etaC, pl_frac, pl_rej, pl_rejC, cl_sum))
print("fleet", {k: round(v, 4) for k, v in fl.items()})
print("freezer cop %.3f clausius dS %.4f; heat pump copC %.3f gnd %.3f dS %.3f" % (
    fz_cop, cs_dS, cop_air, cop_gnd, hp_dS))
print("P1 dHc %.2f elec %.1f hp %.1f ratio %.4f break %.3f; P2 C %.1f q %.1f dS %.2f wmax %.1f" % (
    dHc, p1_elec, p1_heat_hp, p1_ratio, p1_spf_break, p2_C, p2_q, p2_dS, p2_wmax))
