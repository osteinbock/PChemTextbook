"""Section 9.3 Electrochemistry at work: every number, the figure and the exercises.

Writes compute/out/ch09_03.tex (values for the text, boxes, exercises, solutions, alt text and long
description) and figures/ch09_03_nerve.{pdf,svg,csv}.

Registry values used (registry/data.json):
- constants e, N_A, k_B (F = e N_A and R = k_B N_A, both exact); standards T_conventional,
  T_celsius_zero, p_standard.
- Standard potentials: materials.standard_electrode_potentials.bratsch_table (Bratsch 1989, the
  chapter's one table source): O2,H+/H2O, Fe2+/Fe, Zn2+/Zn, Mg2+/Mg, Al3+/Al, Sn2+/Sn, Li+/Li.
  Bratsch's gas standard state is 1 atm; the shift to 1 bar (0.25 mV for O2/H2O, 0.17 mV for
  M^z+/M) lies below the printed three decimals (registry note).
- Formation values (CODATA; PbO2 from USGS Bulletin 2131) for the hydrogen-oxygen cell and the
  lead-acid cell. The PbSO4 electrodes are not in Bratsch, so the lead-acid E is computed from
  formation values of the whole cell reaction and never printed as a row of the Bratsch table
  (registry check flag N2). The reaction is written with HSO4- (the dominant form in battery
  acid), as the packet asks: Pb + PbO2 + 2 H+ + 2 HSO4- -> 2 PbSO4 + 2 H2O.
- Device data: lead_acid_battery (Nobel background "about 2 V"; Yuasa NP7-12), lithium_ion_cell
  (Panasonic CGR18650CG, Li et al. 2021), alkaline_aa_cell (Energizer E91), lithium_coin_cell
  (Energizer CR2032), pem_fuel_cell.rated_power_voltage_doe (DOE MEA targets, footnote h).
  Registry flag N5: the DOE page does not state "H2/air"; the text says only "a working cell".
  Registry flag N6: the LiCoO2 "4 V" is against Li+/Li; it is not used here.
- Corrosion: materials.dry_air.composition (O2 mole fraction); Fe2+ activity 1e-6 is a low value
  chosen for the calculation and said so in the text (no source claimed); the Fe2+/Fe potential has two
  decimals in Bratsch, so every corrosion driving potential is printed to 0.01 V (flag N7).
- Atomic weights (CIAAW 2024, abridged; added by this writer) for the anode metals and the
  lead-acid reactants.
- Nerve: materials.neuron (OpenStax Biology 2e, Table 35.1, and the resting and peak potentials),
  specific_membrane_capacitance_gentet (added by this writer); materials.human_body (37 degC,
  so T = 310 K, keeping the decimals of the input, formatting.md section 7).
- ATP, ADP, Pi and H2O transformed formation Gibbs energies (Alberty 1994, the keys Section 8.3 uses)
  for problem 2.

Precision rules of the chapter (packet section 2): drG at 298.15 K from dfH and S, printed to
0.1 kJ/mol; E from a printed drG printed to 0.001 V; measured potentials as the registry gives
them; computed membrane and Nernst potentials to 1 mV; differences in mV.
"""
import csv
import math
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"

R = gas_constant()                                    # J K-1 mol-1
F = const("e") * const("N_A")                         # C mol-1, exact
T0 = DATA["standards"]["T_conventional"]["value"]     # 298.15 K
TC0 = DATA["standards"]["T_celsius_zero"]["value"]    # 273.15 K
MAT = DATA["materials"]
BR = {row["couple"]: row for row in MAT["standard_electrode_potentials"]["bratsch_table"]["value"]}


def E0(couple):
    return BR[couple]["E0"]


def mval(mat, prop):
    return MAT[mat][prop]["value"]


def rnd(x, nd):
    """x rounded half-up to nd decimals (float)."""
    q = Decimal(1).scaleb(-nd)
    return float(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def fx(x, nd):
    """x with nd decimals, signed (a minus sign for siunitx)."""
    return f"{rnd(x, nd):.{nd}f}"


def mag(x, nd):
    """|x| with nd decimals (the sign is written in the TeX source)."""
    return f"{abs(rnd(x, nd)):.{nd}f}"


def words(s):
    """A formatted number for literal text (alt text, long description)."""
    return "minus " + s[1:] if s.startswith("-") else ("plus " + s if s != "0" else s)


def sci(x, n):
    """(mantissa, exponent) strings for x to n significant figures."""
    e = math.floor(math.log10(abs(x)))
    m = float(sig(x / 10 ** e, n))
    if abs(m) >= 10:                                  # rounding carried to the next decade
        e += 1
        m = float(sig(x / 10 ** e, n))
    return sig(m, n), str(e)


val = Values("ch09_03")
val.add("s93-T", f"{T0:.2f}")
val.add("s93-F", f"{F:.0f}")                          # 96485, for the solutions
val.add("s93-Fexact", f"{F:.2f}")
RT_F_298 = R * T0 / F                                 # V
slope298 = 1000 * RT_F_298 * math.log(10)             # mV per decade
val.add("s93-slope298", f"{slope298:.2f}")            # 59.16 mV, Section 9.2's Nernst slope
val.add("s93-RTF298", f"{1000 * RT_F_298:.3f}")       # 25.693 mV

# ---------------------------------------------------------------------------------------------
# Hydrogen-oxygen cell: H2(g) + 1/2 O2(g) -> H2O(l), z = 2 (also the 1.23 V of water)
# ---------------------------------------------------------------------------------------------
fc_H = rnd(species("H2O", "dHf_298_l"), 1)
fc_S = rnd(species("H2O", "S_298_l") - species("H2", "S_298_g") - 0.5 * species("O2", "S_298_g"), 1)
fc_TS = rnd(T0 * fc_S / 1000, 1)
fc_G = rnd(fc_H - fc_TS, 1)
fc_E = fc_G * -1000 / (2 * F)
fc_Ep = rnd(fc_E, 3)
assert fx(fc_G, 1) == "-237.1" and f"{fc_Ep:.3f}" == "1.229"
assert abs(fc_Ep - E0("O2 (g), H+ / H2O (liq)")) < 0.0005   # agrees with Bratsch 1.2291 V
val.add("s93-fc-H", mag(fc_H, 1))
val.add("s93-fc-S", mag(fc_S, 1))
val.add("s93-fc-TS", mag(fc_TS, 1))
val.add("s93-fc-G", mag(fc_G, 1))
val.add("s93-fc-E", f"{fc_Ep:.3f}")
# thermoneutral voltage, -dH/2F: the voltage at which a cell would turn all of dH into work
val.add("s93-fc-Eth", f"{-fc_H * 1000 / (2 * F):.3f}")

# Quick example: a stack at the DOE rated-power voltage at 80 degC
DOE = mval("pem_fuel_cell", "rated_power_voltage_doe")
q_t = 80                                              # degC, chosen operating temperature
q_V = rnd(DOE["numerator"] / (DOE["offset"] + q_t), 3)    # V, 0.760
q_stack = 250                                         # V, chosen stack voltage
q_N = math.ceil(q_stack / q_V)
q_w = rnd(2 * F * q_V / 1000, 1)                      # kJ per mol H2
q_heat = rnd(-fc_H - q_w, 1)
q_frac = 100 * q_V / fc_Ep
val.add("s93-q-t", f"{q_t}")
val.add("s93-q-TK", f"{round(q_t + TC0)}")            # 353 K, decimals of the input
val.add("s93-q-num", f"{DOE['numerator']}")
val.add("s93-q-off", f"{DOE['offset']}")
val.add("s93-q-V", f"{q_V:.3f}")
val.add("s93-q-stack", f"{q_stack}")
val.add("s93-q-ratio", sig(q_stack / q_V, 4))
val.add("s93-q-N", f"{q_N}")
val.add("s93-q-w", f"{q_w:.1f}")
val.add("s93-q-heat", f"{q_heat:.1f}")
val.add("s93-q-frac", sig(q_frac, 3))
val.add("s93-q-maxw", mag(fc_G, 1))

# ---------------------------------------------------------------------------------------------
# Batteries: lithium and lead; charge per kilogram of metal, F z / M
# ---------------------------------------------------------------------------------------------
M_LI, M_PB = species("Li", "molar_mass"), species("Pb", "molar_mass")
M_ZN, M_MG, M_AL = species("Zn", "molar_mass"), species("Mg", "molar_mass"), species("Al", "molar_mass")
M_H, M_O, M_S = species("H", "molar_mass"), species("O", "molar_mass"), species("S", "molar_mass")
chg_li = F * 1 / (M_LI / 1000) / 1e6                  # MC per kg
chg_pb = F * 2 / (M_PB / 1000) / 1e6
val.add("s93-chg-li", sig(chg_li, 3))
val.add("s93-chg-pb", sig(chg_pb, 2))                 # Pb: 207.2 +- 1.1 limits it
val.add("s93-chg-ratio", sig(chg_li / chg_pb, 2))
val.add("s93-M-pb", f"{M_PB}")
val.add("s93-E-li", f"{E0('Li+ / Li (c)'):.3f}")
val.add("s93-E-k", f"{E0('K+ / K (c)'):.3f}")

# Lead-acid cell: Pb + PbO2 + 2 H+ + 2 HSO4- -> 2 PbSO4 + 2 H2O(l), z = 2
la_H = rnd(2 * species("PbSO4", "dHf_298_s") + 2 * species("H2O", "dHf_298_l")
           - species("PbO2", "dHf_298_s") - 2 * species("HSO4-", "dHf_298_aq")
           - 2 * species("H+", "dHf_298_aq"), 1)
la_S = rnd(2 * species("PbSO4", "S_298_s") + 2 * species("H2O", "S_298_l") - species("Pb", "S_298_s")
           - species("PbO2", "S_298_s") - 2 * species("HSO4-", "S_298_aq") - 2 * species("H+", "S_298_aq"), 1)
la_TS = rnd(T0 * la_S / 1000, 1)
la_G = rnd(la_H - la_TS, 1)
la_E = rnd(-la_G * 1000 / (2 * F), 3)
assert abs(la_E - 1.925) < 0.003, la_E
val.add("s93-la-H", mag(la_H, 1))
val.add("s93-la-S", fx(la_S, 1))
val.add("s93-la-TS", fx(la_TS, 1))
val.add("s93-la-G", mag(la_G, 1))
val.add("s93-la-E", f"{la_E:.3f}")
la_six = 6 * la_E
val.add("s93-la-six", f"{la_six:.2f}")
la_nobel = mval("lead_acid_battery", "cell_voltage_nobel")
val.add("s93-la-cell", f"{la_nobel}")
np_V = mval("lead_acid_battery", "np7_12_nominal_voltage")
np_C = mval("lead_acid_battery", "np7_12_capacity_20h")       # A h
np_m = mval("lead_acid_battery", "np7_12_mass")               # kg
n_cells = round(np_V / la_nobel)
assert n_cells == 6
val.add("s93-la-V12", f"{np_V}")

# ---------------------------------------------------------------------------------------------
# Misconception: voltage is not energy. Energy = charge x voltage (1 mA h = 3.6 C; 1 W h = 3.6 kJ)
# ---------------------------------------------------------------------------------------------
aa_V, aa_C, aa_m = mval("alkaline_aa_cell", "nominal_voltage"), mval("alkaline_aa_cell", "capacity_25mA"), mval("alkaline_aa_cell", "mass")
cr_V, cr_C, cr_m = mval("lithium_coin_cell", "nominal_voltage"), mval("lithium_coin_cell", "typical_capacity"), mval("lithium_coin_cell", "mass")
aa_Q = aa_C * 3.6                                      # C
cr_Q = cr_C * 3.6
aa_E = aa_Q * aa_V / 1000                              # kJ
cr_E = cr_Q * cr_V / 1000
val.add("s93-aa-V", f"{aa_V}")
val.add("s93-aa-C", f"{aa_C / 1000:.1f}")              # A h, 3.0 (read from a chart, +-0.1)
val.add("s93-aa-Q", sig(aa_Q, 2))                      # 11000 C -> write as 1.1e4 below
aa_Qm, aa_Qe = sci(aa_Q, 2)
val.add("s93-aa-Qm", aa_Qm)
val.add("s93-aa-Qe", aa_Qe)
val.add("s93-aa-E", sig(aa_E, 2))
val.add("s93-aa-Wh", sig(aa_E / 3.6, 2))
val.add("s93-cr-V", f"{cr_V:.1f}")
val.add("s93-cr-C", f"{cr_C}")
val.add("s93-cr-Q", sig(cr_Q, 3))
val.add("s93-cr-E", sig(cr_E, 2))
val.add("s93-cr-Wh", sig(cr_E / 3.6, 2))
# both energies at the cells' nominal voltages (the text says so; numbers flag N1)
val.add("s93-cr-pct", sig(100 * float(sig(cr_E, 2)) / float(sig(aa_E, 2)), 2))
HOUR_S = 60 * 60                                       # s per hour (definition)
MILLI = 1e-3
val.add("s93-hour-s", f"{HOUR_S}")
val.add("s93-mA", f"{MILLI:.3f}")
val.add("s93-mAh", sig(MILLI * HOUR_S, 2))             # 3.6 C
val.add("s93-Wh", sig(HOUR_S / 1000, 2))               # 3.6 kJ
# specific energies: 18650 lithium-ion cell and a 12 V lead-acid battery
li_V = mval("lithium_ion_cell", "nominal_voltage_nmc_graphite")
li_C = mval("lithium_ion_cell", "nominal_capacity_nmc_graphite")      # mA h
li_m = mval("lithium_ion_cell", "mass_nmc_graphite")                 # g
li_Q = li_C * 3.6                                                    # C
li_E = li_Q * li_V / 1000                                            # kJ
li_spec = li_E / (li_m / 1000)                                       # kJ/kg
np_E = np_V * np_C * 3.6                                             # kJ (V A h = W h; x 3.6 kJ)
np_spec = np_E / np_m
val.add("s93-li-V", f"{li_V}")
val.add("s93-li-C", f"{li_C}")
val.add("s93-li-m", f"{li_m}")
val.add("s93-li-spec", sig(li_spec, 2))
val.add("s93-li-spec-Wh", sig(li_V * li_C / li_m, 2))   # W h per kg (mA h / g = A h / kg)
val.add("s93-li-Wh", sig(li_V * li_C / 1000, 2))
val.add("s93-li-E", sig(li_E, 2))
val.add("s93-np-Wh", f"{np_V * np_C:.0f}")
val.add("s93-R", f"{R:.4f}")
val.add("s93-np-C", f"{np_C}")
val.add("s93-np-m", f"{np_m}")
val.add("s93-np-spec", sig(np_spec, 2))
spec_ratio = float(sig(li_spec, 2)) / float(sig(np_spec, 2))
val.add("s93-spec-ratio", sig(spec_ratio, 2))
volt_ratio = li_V / la_nobel
val.add("s93-volt-ratio", sig(volt_ratio, 2))
val.add("s93-chgkg-ratio", sig(spec_ratio / volt_ratio, 2))

# ---------------------------------------------------------------------------------------------
# Corrosion of iron in neutral water: O2 couple at pH 7 and air's p_O2 against Fe2+/Fe at a(Fe2+)
# ---------------------------------------------------------------------------------------------
x_o2 = [r["x"] for r in mval("dry_air", "composition") if r["species"] == "O2"][0]
x_o2p = float(sig(x_o2, 4))                           # 0.2095
E_o2 = rnd(E0("O2 (g), H+ / H2O (liq)"), 3)          # 1.229, printed to three decimals
E_fe = E0("Fe2+ / Fe (c)")                            # -0.44 (two decimals in Bratsch)
a_fe = 1e-6                                           # low Fe2+ activity, chosen for the calculation
pH_n = 7
t_po2 = 1000 * RT_F_298 / 4 * math.log(x_o2p)         # mV
t_pH = slope298 * pH_n                                # mV
co_O2u = E_o2 + (t_po2 - t_pH) / 1000                 # V, unrounded
co_O2 = rnd(co_O2u, 3)
t_fe = 1000 * RT_F_298 / 2 * math.log(a_fe)           # mV
co_Feu = E_fe + t_fe / 1000                           # V, unrounded
co_Fe = rnd(co_Feu, 2)
co_drive = rnd(co_O2u - co_Feu, 2)                    # rounded once (numbers flag N2): 1.42 V
val.add("s93-co-xo2", f"{x_o2p}")
val.add("s93-co-lnxo2", fx(math.log(x_o2p), 3))
val.add("s93-co-Eo2", f"{E_o2:.3f}")
val.add("s93-co-Efe", f"{E_fe:.2f}")
val.add("s93-co-afe-e", f"{round(math.log10(a_fe))}")
val.add("s93-co-pH", f"{pH_n}")
val.add("s93-co-tpo2", mag(t_po2, 1))
val.add("s93-co-tpH", f"{t_pH:.1f}")
val.add("s93-co-O2", f"{co_O2:.3f}")
val.add("s93-co-tfe", mag(t_fe, 1))
val.add("s93-co-Fe", f"{co_Fe:.2f}")
val.add("s93-co-drive", f"{co_drive:.2f}")
val.add("s93-co-drive-G", sig(2 * F * co_drive / 1000, 3))   # kJ per mol Fe
val.add("s93-E-zn", f"{E0('Zn2+ / Zn (c)'):.3f}")
val.add("s93-E-mg", f"{E0('Mg2+ / Mg (c)'):.3f}")
val.add("s93-E-al", f"{E0('Al3+ / Al (c)'):.3f}")
val.add("s93-E-sn", f"{E0('Sn2+ / Sn (c)'):.3f}")
val.add("s93-E-fe", f"{E_fe:.2f}")

# Intergranular-corrosion micrographs (D14, v2 images agent): aging temperature and the times of
# the two panels shown, (a) and (d) of Liu et al. 2019, Figure 5.
IGC = MAT["stainless_steel_crmnnincu_liu2019"]
igc_T = IGC["aging_temperature_fig5"]["value"]                  # degC
val.add("s93-igc-T", f"{igc_T}")                                # 750 degC
val.add("s93-igc-TK", f"{round(igc_T + TC0)}")                  # 1023 K, decimals of the input
val.add("s93-igc-t1", f"{IGC['aging_times_fig5']['value']['a']}")   # 10 min
val.add("s93-igc-t2", f"{IGC['aging_times_fig5']['value']['d']}")   # 120 min

# In practice: anode metal consumed per ampere of protection current for one year (365 days);
# the text counts per ampere (science flag S5), so the 1 A is exact, not a design figure.
pr_I = 1                                              # A, the unit of current
pr_days = 365
DAY_S = 24 * HOUR_S                                   # s per day (definition)
pr_Q = pr_I * pr_days * DAY_S                         # C
pr_Qm, pr_Qe = sci(pr_Q, 3)
val.add("s93-pr-I", f"{pr_I}")
val.add("s93-day-s", f"{DAY_S}")
val.add("s93-pr-days", f"{pr_days}")
val.add("s93-pr-Qm", pr_Qm)
val.add("s93-pr-Qe", pr_Qe)
pr_Qp = float(pr_Qm) * 10 ** int(pr_Qe)
for key, Mx, z in (("zn", M_ZN, 2), ("mg", M_MG, 2), ("al", M_AL, 3)):
    mass = pr_Qp * Mx / (z * F) / 1000                # kg
    val.add(f"s93-pr-{key}", sig(mass, 3))
    val.add(f"s93-M-{key}", f"{Mx}")
val.add("s93-pr-zn-mol", sig(pr_Qp / (2 * F), 3))

# ---------------------------------------------------------------------------------------------
# Concentration cells and the nerve membrane (310 K)
# ---------------------------------------------------------------------------------------------
t_body = mval("human_body", "temperature_normal")    # 37 degC
TB = round(t_body + TC0)                              # 310 K, decimals of the input
val.add("s93-tbody", f"{t_body}")
val.add("s93-TB", f"{TB}")
RT_F_B = 1000 * R * TB / F                            # mV
RT_F_Bp = rnd(RT_F_B, 2)                              # 26.71 mV, printed
val.add("s93-RTF", f"{RT_F_Bp:.2f}")
slopeB = RT_F_B * math.log(10)
val.add("s93-slopeB", f"{slopeB:.2f}")                # 61.51 mV per decade, as 9.2 prints it (C7)
val.add("s93-slopeB-half", f"{slopeB / 2:.2f}")
conc = {r["ion"]: r for r in mval("neuron", "ion_concentrations_openstax")}
ZI = {"K+": 1, "Na+": 1, "Cl-": -1}
EQ, LN = {}, {}
for ion in ("K+", "Na+", "Cl-"):
    co, ci = conc[ion]["outside"], conc[ion]["inside"]
    ln_p = rnd(math.log(co / ci), 3)
    LN[ion] = ln_p
    EQ[ion] = rnd(RT_F_Bp * ln_p / ZI[ion], 0)        # from the printed RT/F and ln
    assert abs(EQ[ion] - RT_F_B * math.log(co / ci) / ZI[ion]) < 0.6
    k = {"K+": "k", "Na+": "na", "Cl-": "cl"}[ion]
    val.add(f"s93-c-{k}-out", f"{co}")
    val.add(f"s93-c-{k}-in", f"{ci}")
    val.add(f"s93-ln-{k}", f"{ln_p:.3f}")
    val.add(f"s93-E{k}", f"{EQ[ion]:.0f}")
    val.add(f"s93-E{k}-m", f"{abs(EQ[ion]):.0f}")
E_rest = mval("neuron", "resting_potential_openstax")
E_peak = mval("neuron", "action_potential_peak_openstax")
E_thr = mval("neuron", "threshold_potential_openstax")
val.add("s93-rest", f"{E_rest}")
val.add("s93-rest-m", f"{abs(E_rest)}")
val.add("s93-peak", f"{E_peak}")
val.add("s93-thr", f"{E_thr}")
val.add("s93-d-rest", f"{E_rest - EQ['K+']:.0f}")     # rest lies this far above E_K
val.add("s93-d-peak", f"{EQ['Na+'] - E_peak:.0f}")    # peak lies this far below E_Na
val.add("s93-d-cl", f"{E_rest - EQ['Cl-']:.0f}")
val.add("s93-k-ratio", sig(conc["K+"]["inside"] / conc["K+"]["outside"], 2))
# text example of a concentration cell: tenfold activity ratio at 298.15 K, z = 1 and z = 2, from
# the printed Nernst slope, 59.16 mV, as Section 9.2 prints it and its half (chapter editor, C3)
SL298_PR = float(f"{slope298:.2f}")
assert f"{SL298_PR:.2f}" == "59.16"
val.add("s93-cc-1", f"{SL298_PR:.2f}")
val.add("s93-cc-2", f"{SL298_PR / 2:.2f}")            # 29.58
val.add("s93-cc-4", f"{SL298_PR / 4:.2f}")            # 14.79, oxygen couple, z = 4 (water drop)

# ---------------------------------------------------------------------------------------------
# Figure: the potentials of a nerve cell on one axis
# ---------------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
YLIM = (-120, 90)                                     # mV, axis range (also in the long description)
fig, ax = plt.subplots(figsize=(3.25, 2.7))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
# the chloride level is left out: it is the answer of the Worked example's Your turn (chapter
# editor, flag C14)
LV = [  # (label, value, kind, label offset in mV)
    ("$E_\\mathrm{Na^+}$, computed", EQ["Na+"], "c", 0),
    # PC-113 (v2, 2026-11-21): textbook values of a typical neuron, not paired measurements
    ("Action-potential peak, typical", E_peak, "m", 0),
    ("Resting potential, typical", E_rest, "m", 0),
    ("$E_\\mathrm{K^+}$, computed", EQ["K+"], "c", 0),
]
for lab, v, kind, off in LV:
    color, ls = (GARNET, "-") if kind == "c" else (BLUE, (0, (5, 2)))
    ax.plot([0.0, 1.0], [v, v], color=color, lw=1.6, ls=ls)
    num = f"{v:+.0f}".replace("-", "−")
    ax.text(1.12, v + off, f"{lab}, {num} mV", color=color, ha="left", va="center")
ax.set_xlim(0, 3.6)
ax.set_ylim(*YLIM)
ax.set_xticks([])
ax.set_ylabel("Membrane potential, $E_\\mathrm{mem}$/mV")
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch09_03_nerve." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch09_03_nerve.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Level", "How obtained", "Membrane potential/mV"])
    how = f"computed, Nernst equation, {TB} K"
    w.writerow(["Sodium ion equilibrium potential", how, f"{EQ['Na+']:.0f}"])
    w.writerow(["Action-potential peak", "typical value", f"{E_peak}"])
    w.writerow(["Resting potential", "typical value", f"{E_rest}"])
    w.writerow(["Potassium ion equilibrium potential", how, f"{EQ['K+']:.0f}"])


def mv(x):
    return words(f"{x:.0f}") + " millivolts"


val.add("s93-fig-alt", (
    "Diagram of a nerve cell's potentials on one axis: the resting potential lies near the potassium "
    "ion level, the impulse peak near the sodium ion level."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s93-fig-long", (
    "Four short horizontal bars on a vertical axis of membrane potential, inside relative to outside, "
    f"from {mv(YLIM[0])} to {mv(YLIM[1])}, with a dotted line at zero. Solid bars are equilibrium "
    f"potentials computed from the Nernst equation at {TB} kelvin: the sodium ion at {mv(EQ['Na+'])} "
    f"and the potassium ion at {mv(EQ['K+'])}. Dashed bars are "
    f"typical values: the resting potential at {mv(E_rest)}, {E_rest - EQ['K+']:.0f} millivolts above "
    f"the potassium ion level, and the peak of the action potential at {mv(E_peak)}, "
    f"{EQ['Na+'] - E_peak:.0f} millivolts below the sodium ion level."))

# ---------------------------------------------------------------------------------------------
# Worked example: E_K and E_Na at 310 K (values above). Your turn: E_Cl.
# ---------------------------------------------------------------------------------------------

# ---------------------------------------------------------------------------------------------
# Exercises
# ---------------------------------------------------------------------------------------------
# E1 lithium-ion cell from its label: capacity in coulombs, energy in kJ and W h, lithium moved
e1_Q = li_Q                                           # 8100 C
e1_E = li_E                                           # kJ
e1_n = e1_Q / F
e1_mli = e1_n * M_LI
val.add("s93-e1-Q", f"{e1_Q:.0f}")
val.add("s93-e1-E", sig(e1_E, 2))
val.add("s93-e1-Wh", sig(li_V * li_C / 1000, 2))
e1_nm, e1_ne = sci(e1_n, 3)
val.add("s93-e1-n", sig(e1_n, 3))
val.add("s93-e1-mli", sig(e1_mli, 2))
val.add("s93-M-li", f"{M_LI}")
# E2 fuel-cell stack at a chosen operating voltage
e2_V, e2_stack = 0.700, 48.0
e2_N = math.ceil(e2_stack / e2_V)
e2_w = rnd(2 * F * e2_V / 1000, 1)
e2_heat = rnd(-fc_H - e2_w, 1)
val.add("s93-e2-V", f"{e2_V:.3f}")
val.add("s93-e2-stack", f"{e2_stack:.1f}")
val.add("s93-e2-ratio", sig(e2_stack / e2_V, 3))
val.add("s93-e2-N", f"{e2_N}")
val.add("s93-e2-w", f"{e2_w:.1f}")
val.add("s93-e2-heat", f"{e2_heat:.1f}")
val.add("s93-e2-frac", sig(100 * e2_w / -fc_H, 3))
# E3 corrosion in rain of pH 4.5 (chosen)
e3_pH = 4.5
e3_tpH = slope298 * e3_pH
e3_O2u = E_o2 + (t_po2 - e3_tpH) / 1000
e3_O2 = rnd(e3_O2u, 3)
e3_drive = rnd(e3_O2u - co_Feu, 2)                    # rounded once, as co_drive
val.add("s93-e3-pH", f"{e3_pH}")
val.add("s93-e3-tpH", f"{e3_tpH:.1f}")
val.add("s93-e3-O2", f"{e3_O2:.3f}")
val.add("s93-e3-drive", f"{e3_drive:.2f}")
val.add("s93-e3-diff", f"{1000 * (e3_O2 - co_O2):.0f}")
# E4 galvanized steel and tin plate
e4_zn = rnd(E_fe - E0("Zn2+ / Zn (c)"), 2)
e4_sn = rnd(E0("Sn2+ / Sn (c)") - E_fe, 2)
val.add("s93-e4-zn", f"{e4_zn:.2f}")
val.add("s93-e4-sn", f"{e4_sn:.2f}")
# E5 copper concentration cell at 298.15 K, activities taken as molalities
e5_hi, e5_lo = 0.100, 0.00100
e5_E = rnd(slope298 / 2 * math.log10(e5_hi / e5_lo), 1)
val.add("s93-e5-hi", f"{e5_hi:.3f}")
val.add("s93-e5-lo", f"{e5_lo:.5f}")
val.add("s93-e5-ratio", f"{e5_hi / e5_lo:.0f}")
val.add("s93-e5-E", f"{e5_E:.1f}")
val.add("s93-e5-RT2F", f"{1000 * RT_F_298 / 2:.2f}")
val.add("s93-e5-ln", f"{math.log(e5_hi / e5_lo):.3f}")
# E6 hyperkalemia: K+ outside rises to a chosen 7.0 mmol/L
e6_out = 7.0
e6_ln = rnd(math.log(e6_out / conc["K+"]["inside"]), 3)
e6_E = rnd(RT_F_Bp * e6_ln, 0)
val.add("s93-e6-out", f"{e6_out:.1f}")
val.add("s93-e6-ln", f"{e6_ln:.3f}")
val.add("s93-e6-E", f"{e6_E:.0f}")
val.add("s93-e6-d", f"{e6_E - EQ['K+']:.0f}")
# E7 a lead-acid battery of three cells in series at unit activities (a count other than the text's
# six, pedagogy flag P12)
e7_n = 3                                              # chosen
val.add("s93-e7-n", f"{e7_n}")
val.add("s93-e7-V", sig(e7_n * la_E, 4))             # 5.775 V

# ---------------------------------------------------------------------------------------------
# Problems
# ---------------------------------------------------------------------------------------------
# P1 ions that charge the membrane to the resting potential; fraction of a cell's K+
Cm = mval("neuron", "specific_membrane_capacitance_gentet")   # uF cm-2
e = const("e")
p1_q = Cm * 1e-6 * abs(E_rest) / 1000                 # C cm-2
p1_qp = float(sig(p1_q, 1))
p1_ions = p1_qp / e                                   # per cm2, from the printed charge
p1_ionsp = float(sig(p1_ions, 1))
p1_r = 10.0                                           # um, chosen cell radius
p1_A = 4 * math.pi * (p1_r * 1e-4) ** 2               # cm2
p1_V = 4 / 3 * math.pi * (p1_r * 1e-5) ** 3           # dm3 = L  (1 um = 1e-5 dm)
p1_n_cross = p1_ionsp * p1_A
p1_K = conc["K+"]["inside"] * 1e-3 * p1_V * const("N_A")
p1_frac = p1_n_cross / p1_K
val.add("s93-p1-Cm", f"{Cm}")
val.add("s93-p1-q-m", sci(p1_qp, 1)[0])
val.add("s93-p1-q-e", sci(p1_qp, 1)[1])
val.add("s93-p1-ions-m", sci(p1_ionsp, 1)[0])
val.add("s93-p1-ions-e", sci(p1_ionsp, 1)[1])
val.add("s93-p1-e-m", f"{e * 1e19:.3f}")
val.add("s93-p1-r", f"{p1_r:.1f}")
p1_rcm = p1_r * 1e-4                                  # cm
p1_Vcm = 4 / 3 * math.pi * p1_rcm ** 3                # cm3
L_CM3 = 1000                                          # cm3 per L (definition)
assert abs(p1_Vcm / L_CM3 - p1_V) < 1e-20
val.add("s93-L-cm3", f"{L_CM3}")
# one impulse: the swing from rest to peak moves (swing/rest) times the charge of part (a), as Na+
p1_swing = E_peak - E_rest                            # mV, 110
p1_n_cross_p = float(sig(p1_n_cross, 1))              # printed 5e6
p1_nswing = p1_n_cross_p * p1_swing / abs(E_rest)
p1_nswing_p = float(sig(p1_nswing, 1))
p1_Na = conc["Na+"]["inside"] * 1e-3 * p1_V * const("N_A")
p1_Na_p = float(sig(p1_Na, 2))
p1_fna = p1_nswing_p / p1_Na_p
val.add("s93-p1-swing", f"{p1_swing}")
for key, x, n in (("A", p1_A, 3), ("V", p1_V, 3), ("ncross", p1_n_cross, 1), ("K", p1_K, 2),
                  ("frac", p1_frac, 1), ("rcm", p1_rcm, 3), ("Vcm", p1_Vcm, 3),
                  ("nswing", p1_nswing, 1), ("Na", p1_Na, 2), ("fna", p1_fna, 1)):
    m_, e_ = sci(x, n)
    val.add(f"s93-p1-{key}-m", m_)
    val.add(f"s93-p1-{key}-e", e_)
val.add("s93-NA-m", f"{const('N_A') / 1e23:.3f}")
# P2 the sodium-potassium pump: 3 Na+ out, 2 K+ in, at E_mem = resting potential, 310 K
RTB = R * TB / 1000                                   # kJ/mol
RTBp = rnd(RTB, 3)
# D24 / PC-031 (v2, 2026-11-21): every term carried at full precision and rounded once, for
# printing (v1 summed the printed two-decimal terms and fed the printed pump energy into (d))
FEu = F * abs(E_rest) / 1e6                           # kJ/mol, F x 0.070 V
FE = rnd(FEu, 2)
LNu = {ion: math.log(conc[ion]["outside"] / conc[ion]["inside"]) for ion in ("K+", "Na+")}
na_cu = RTB * LNu["Na+"]
k_cu = RTB * -LNu["K+"]                               # ln(c_in/c_out) for K+ moved inward
na_totu, k_totu = na_cu + FEu, k_cu - FEu
pumpu = 3 * na_totu + 2 * k_totu
# the terms shown in the solution are products and sums of the printed factors (display arithmetic,
# as in v1); the results (pump energy, the bound on ln Q' and Q') come from the unrounded terms
na_c = rnd(RTBp * LN["Na+"], 2)
k_c = rnd(RTBp * -LN["K+"], 2)
na_tot, k_tot = rnd(na_c + FE, 2), rnd(k_c - FE, 2)
pump = rnd(pumpu, 1)
assert abs(pump - (3 * na_tot + 2 * k_tot)) < 0.06
# ATP hydrolysis as Section 8.3 prints it (chapter editor, flag C9): dG'° at 298.15 K to 0.01
# kJ/mol from the four transformed formation values, and, for the comparison with the pump at
# 310 K, 8.3's value at 310 K from dH'° and dS'° = (dH'° - dG'°)/T, each step from the printed one
# before it (the rounding of ch08_03.py, recomputed here from the registry)
atp = rnd(species("ADP", "dGf_prime_298_aq") + species("Pi", "dGf_prime_298_aq")
          - species("ATP", "dGf_prime_298_aq") - species("H2O", "dGf_prime_298_l"), 2)    # -32.49
atp_dH = rnd(species("ADP", "dHf_prime_298_aq") + species("Pi", "dHf_prime_298_aq")
             - species("ATP", "dHf_prime_298_aq") - species("H2O", "dHf_prime_298_l"), 2)
atp_dS = rnd((atp_dH - atp) * 1000 / T0, 2)                                                # 5.40
atp310 = rnd(atp_dH - TB * atp_dS / 1000, 2)                                               # -32.55
# the same printed values as Section 8.3 (read from its output, which the build writes first)
_s83 = {}
with open(os.path.join(ROOT, "compute", "out", "ch08_03.tex"), encoding="utf-8") as fh:
    for line in fh:
        if line.startswith("\\opchemsetval{"):
            k_, v_ = line[len("\\opchemsetval{"):].rstrip().rstrip("}").split("}{", 1)
            _s83[k_] = v_
assert f"{-atp:.2f}" == _s83["s83-atp-dG"] and f"{-atp310:.2f}" == _s83["s83-mc-dG310std"], _s83
# RT ln Q' must be at most this (negative); atp310 is Section 8.3's printed value, an input here
needu = -pumpu - atp310
need = rnd(needu, 2)                                  # two decimals, so that need/RT shows ln Q'
Qmax = math.exp(needu / RTB)
val.add("s93-p2-RT", f"{RTBp:.3f}")
val.add("s93-p2-FE", f"{FE:.2f}")
val.add("s93-p2-na-c", f"{na_c:.2f}")
val.add("s93-p2-k-c", f"{k_c:.2f}")
val.add("s93-p2-k-lnin", f"{-LN['K+']:.3f}")
val.add("s93-p2-na", f"{na_tot:.2f}")
val.add("s93-p2-k", f"{k_tot:.2f}")
val.add("s93-p2-3na", fx(3 * na_tot, 2))              # 3 x the printed term (a display product)
val.add("s93-p2-2k", fx(2 * k_tot, 2))
val.add("s93-p2-pumpd", fx(pumpu, 2))                  # two decimals for the subtraction in (d)
val.add("s93-p2-pump", f"{pump:.1f}")
# the resting potential is "approximately" -70 mV: the result is good to two figures (numbers N6)
val.add("s93-p2-pump2", sig(pump, 2))
val.add("s93-p2-atp", mag(atp, 2))
val.add("s93-p2-atp310", mag(atp310, 2))
val.add("s93-p2-need", mag(need, 2))
q_m, q_e = sci(Qmax, 2)
val.add("s93-p2-Q-m", q_m)
val.add("s93-p2-Q-e", q_e)
q1_m, q1_e = sci(Qmax, 1)
val.add("s93-p2-Q1-m", q1_m)
val.add("s93-p2-Q1-e", q1_e)
val.add("s93-p2-lnQ", fx(needu / RTB, 2))
for k_ in ("ATP", "ADP", "Pi"):
    val.add(f"s93-p2-gf-{k_.lower()}", fx(species(k_, "dGf_prime_298_aq"), 2))
val.add("s93-p2-gf-h2o", fx(species("H2O", "dGf_prime_298_l"), 2))
assert len({k for k, _ in val.items}) == len(val.items), "duplicate value key"
# P3 theoretical specific energy of the lead-acid reaction against the Yuasa battery
M_PBO2 = M_PB + 2 * M_O
M_H2SO4 = 2 * M_H + M_S + 4 * M_O
p3_mass = M_PB + M_PBO2 + 2 * M_H2SO4                 # g per mole of reaction
p3_spec = -la_G / (p3_mass / 1000)                    # kJ/kg
val.add("s93-p3-MPb", f"{M_PB}")
val.add("s93-p3-MPbO2", f"{M_PBO2:.1f}")
val.add("s93-p3-MH2SO4", f"{M_H2SO4:.2f}")
val.add("s93-p3-mass", f"{p3_mass:.1f}")
val.add("s93-p3-mass-kg", f"{p3_mass / 1000:.4f}")
val.add("s93-p3-spec", sig(p3_spec, 3))
val.add("s93-rest-V", f"{abs(E_rest) / 1000:.3f}")    # 0.070 V
val.add("s93-c-k-in-M", f"{conc['K+']['inside'] / 1000:.3f}")   # 0.155 mol/L
val.add("s93-p3-Wh", sig(p3_spec / 3.6, 3))
val.add("s93-np-E", sig(np_E, 3))
val.add("s93-np-V", f"{np_V}")
val.add("s93-p3-frac", sig(100 * float(sig(np_spec, 2)) / float(sig(p3_spec, 3)), 2))

# ---------------------------------------------------------------------------------------------
for key, text in val.items:
    if key not in ("s93-fig-alt", "s93-fig-long"):
        assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
assert len({k for k, _ in val.items}) == len(val.items), "duplicate value key"
val.write()
print("fuel cell: dH %.1f dS %.1f TdS %.1f dG %.1f E %.3f; quick V %.3f N %d w %.1f heat %.1f"
      % (fc_H, fc_S, fc_TS, fc_G, fc_Ep, q_V, q_N, q_w, q_heat))
print("lead-acid: dH %.1f dS %.1f TdS %.1f dG %.1f E %.3f six %.2f" % (la_H, la_S, la_TS, la_G, la_E, la_six))
print("AA %.1f kJ, CR2032 %.2f kJ; Li-ion %.0f kJ/kg, lead-acid %.0f kJ/kg" % (aa_E, cr_E, li_spec, np_spec))
print("corrosion: O2 %.3f Fe %.2f drive %.2f; rain O2 %.3f drive %.2f" % (co_O2, co_Fe, co_drive, e3_O2, e3_drive))
print("nerve:", EQ, "RT/F", RT_F_Bp, "slope", slopeB)
print("P1 q %.2g ions %.2g A %.3g V %.3g cross %.3g K %.3g frac %.2g" % (p1_qp, p1_ionsp, p1_A, p1_V, p1_n_cross, p1_K, p1_frac))
print("P2 pump %.1f atp %.1f need %.1f Qmax %.3g" % (pump, atp, need, Qmax))
print("P3 mass %.1f spec %.0f kJ/kg; practical %.0f" % (p3_mass, p3_spec, np_spec))
