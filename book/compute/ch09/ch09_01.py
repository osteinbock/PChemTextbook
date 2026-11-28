"""Section 9.1 Electrochemical cells: every number of the text, the boxes, the exercises and the
solutions.

Writes compute/out/ch09_01.tex (\\opchemsetval lines). The section's one figure, the Daniell-cell
schematic, is TikZ (figures/src/ch09_01_daniell.tex) and carries no numbers.

Registry values used (registry/data.json):
  constants.e, constants.N_A (exact; F = e N_A, no F key, work/ch09/registry_values.md);
  constants.k_B (R = k_B N_A); standards.T_conventional, T_celsius_zero;
  species dHf_298_aq and S_298_aq of Zn^2+, Cu^2+, Ag+, Cl-, OH- (CODATA Key Values, with the
  hydrogen-ion convention of Section 8.3); S_298_s of Zn, Cu, Ag, AgCl and dHf_298_s of AgCl;
  H2O(l), H2(g), Cl2(g); molar masses of Zn, Cu, Al (NIST WebBook);
  materials.standard_electrode_potentials.bratsch_table (Bratsch 1989; the measured standard cell
  potentials are differences of two tabulated electrode potentials, printed as the table gives
  them, three decimals);
  species.Al2O3.janaf_gibbs_table and species.CO2.janaf_gibbs_table (NIST-JANAF) and
  materials.aluminum_smelting (DOE 2007 report) for the In practice box;
  materials.human_body.temperature_normal for E6.

Chosen inputs (not registry values; the text presents them as chosen conditions): the 1 V of the
unit illustration; E3's current, time and cell voltage (1.50 A, 2.00 h, 0.300 V); P2's supposed
cell voltage (3.100 V, four figures because the energy balance needs them).

Chapter rules (packet 9.1, section 2): drG at 298.15 K from dHf and S of every species in the
balanced reaction, drG = drH - T drS, printed to 0.1 kJ/mol; E computed from the printed drG with
the printed F, printed to 0.001 V; measured potentials as the table gives them; differences in
mV. F printed to five significant figures (96,485). Reaction enthalpies and entropies are
rounded to 0.1 (kJ/mol, J/(K mol)), as in Section 5.1, and every later step uses the printed
values, so a student working from the printed numbers gets the book's results.

Registry check (work/ch09/flags_registry.json): N2 (AgCl/Ag is not in Bratsch) concerns P3, whose
silver chloride electrode enters only through CODATA formation values computed here, never as a
tabulated potential, and the solution does not compare it with a table; N1 (Sn) and N3-N7 do not
touch this section; N8 (Zn molar mass and smelter data missing) was met by adding
species.Zn.molar_mass, species.Al.molar_mass, species.Al2O3.janaf_gibbs_table and
materials.aluminum_smelting to the sandbox registry (writer note).
"""
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, Values, const, gas_constant, sig, species  # noqa: E402

val = Values("ch09_01")
R = gas_constant()
T0 = DATA["standards"]["T_conventional"]["value"]          # 298.15 K
T_C0 = DATA["standards"]["T_celsius_zero"]["value"]        # 273.15 K


def rd(x, places=1):
    """x rounded half-up to the given decimal places (float), from its decimal repr."""
    q = Decimal(1).scaleb(-places)
    return float(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def f(x, places=1):
    """x with the given decimals, signed (a true minus sign is set by siunitx)."""
    return f"{rd(x, places):.{places}f}"


def m(x, places=1):
    """|x| with the given decimals."""
    return f"{abs(rd(x, places)):.{places}f}"


def reg(x):
    """A registry number as the source prints it (no float noise; -98 stays -98)."""
    s = repr(float(x))
    return s[:-2] if s.endswith(".0") else s


def dsum(terms):
    """Exact decimal sum of (coefficient, registry value) pairs, as float."""
    return float(sum(Decimal(str(c)) * Decimal(repr(float(v))) for c, v in terms))


# ---------------------------------------------------------------------------------------
# Constants: F = e N_A, printed to five significant figures
# ---------------------------------------------------------------------------------------
E_CH, N_A = const("e"), const("N_A")
F_full = E_CH * N_A
F = float(sig(F_full, 5))                                  # 96485, used in every printed step
assert F == 96485.0
val.add("s91-F", sig(F_full, 5))
for key, x in (("e", E_CH), ("NA", N_A)):                 # exact constants, as the registry stores them
    man, ex = repr(float(x)).lower().split("e")
    val.add(f"s91-{key}-man", man)
    val.add(f"s91-{key}-exp", str(int(ex)))
val.add("s91-T", f"{T0:.2f}")
# a potential of 1 V with z = 1 per mole of reaction, and RT/F at 298.15 K
V1 = 1                                                     # V, chosen: the illustrative potential
val.add("s91-V1", f"{V1:d}")
val.add("s91-G1V", sig(F * V1 / 1000, 3))                  # kJ/mol
val.add("s91-p", f"{DATA['standards']['p_standard']['value'] / 1e5:.0f}")   # standard pressure, bar
RTF = R * T0 / F_full * 1000                               # mV
# one printed form of RT/F at 298.15 K for the whole chapter, 25.693 mV (chapter editor, flag C4;
# 9.2 writes the same value as 0.025693 V inside its calculations, 9.3 as 25.693 mV)
RTF_PR = f"{RTF:.3f}"
assert RTF_PR == "25.693"
val.add("s91-RTF", RTF_PR)

# ---------------------------------------------------------------------------------------
# Bratsch potentials (measured, three decimals) for the measured standard cell potentials
# ---------------------------------------------------------------------------------------
BR = {r["couple"]: r for r in DATA["materials"]["standard_electrode_potentials"]["bratsch_table"]["value"]}
E_Zn = BR["Zn2+ / Zn (c)"]["E0"]
E_Cu = BR["Cu2+ / Cu (c)"]["E0"]
E_Ag = BR["Ag+ / Ag (c)"]["E0"]
E_Ni = BR["Ni2+ / Ni (c)"]["E0"]


def meas(right, left):
    """Measured standard cell potential, right minus left, to three decimals (the coarser input)."""
    return rd(dsum([(1, right), (-1, left)]), 3)


# ---------------------------------------------------------------------------------------
# Thermochemistry of a cell reaction from dHf and S of every species (chapter rule)
# ---------------------------------------------------------------------------------------
def cell(dH_terms, S_terms, z, s_places=1):
    """Printed drH (0.1), drS (0.1, or the decimals of its least precise term: s_places = 0 when
    S(Cu2+) = -98, given to the units place, enters), T drS (0.1), drG (0.1) and E (0.001 V),
    each from the printed values."""
    dH = rd(dsum(dH_terms), 1)
    dS = rd(dsum(S_terms), s_places)
    TS = rd(T0 * dS / 1000, 1)
    dG = rd(dH - TS, 1)
    E = -dG * 1000 / (z * F)
    return dH, dS, TS, dG, E


def Esig(E):
    """E printed to 0.001 V."""
    return f"{rd(E, 3):.3f}"


sp = DATA["species"]
H_Zn2, S_Zn2 = species("Zn^2+", "dHf_298_aq"), species("Zn^2+", "S_298_aq")
H_Cu2, S_Cu2 = species("Cu^2+", "dHf_298_aq"), species("Cu^2+", "S_298_aq")
H_Ag1, S_Ag1 = species("Ag+", "dHf_298_aq"), species("Ag+", "S_298_aq")
S_Zn, S_Cu, S_Ag = species("Zn", "S_298_s"), species("Cu", "S_298_s"), species("Ag", "S_298_s")
M_Zn, M_Cu, M_Al = species("Zn", "molar_mass"), species("Cu", "molar_mass"), species("Al", "molar_mass")

# ---------------------------------------------------------------------------------------
# Worked example: the Daniell cell, Zn(s) + Cu2+(aq) -> Zn2+(aq) + Cu(s), z = 2
# ---------------------------------------------------------------------------------------
dn_H, dn_S, dn_TS, dn_G, dn_E = cell([(1, H_Zn2), (-1, H_Cu2)],
                                     [(1, S_Zn2), (1, S_Cu), (-1, S_Zn), (-1, S_Cu2)], 2, s_places=0)
assert (dn_H, dn_S, dn_TS, dn_G) == (-218.3, -20.0, -6.0, -212.3), (dn_H, dn_S, dn_TS, dn_G)
for k, v in (("HZn2", H_Zn2), ("HCu2", H_Cu2), ("SZn2", S_Zn2), ("SCu2", S_Cu2), ("SZn", S_Zn),
             ("SCu", S_Cu), ("SAg", S_Ag), ("HAg1", H_Ag1), ("SAg1", S_Ag1)):
    val.add(f"s91-{k}", reg(v))
val.add("s91-dn-H", m(dn_H))                 # magnitudes; the signs are written in the TeX source
val.add("s91-dn-S", m(dn_S, 0))
val.add("s91-dn-TS", m(dn_TS))
val.add("s91-dn-G", m(dn_G))
val.add("s91-dn-E", Esig(dn_E))
dn_meas = meas(E_Cu, E_Zn)
val.add("s91-dn-Emeas", f"{dn_meas:.3f}")
dn_diff = abs(rd(dn_E, 3) - dn_meas) * 1000
val.add("s91-dn-dmV", f"{dn_diff:.0f}")
# the most electrical work and the charge per gram of zinc, from the printed drG, F and M
val.add("s91-MZn", reg(M_Zn))
dn_wg = -dn_G / M_Zn                                       # kJ per g
val.add("s91-dn-wg", sig(dn_wg, 4))
dn_qg = 2 * F / M_Zn                                       # C per g
val.add("s91-dn-qg", sig(dn_qg, 4))
val.add("s91-dn-2F", sig(2 * F, 6))                        # 192970 C/mol, the charge per mole of Zn
assert sig(2 * F, 6) == "192970"

# Your turn: copper-silver cell, Cu(s) + 2 Ag+(aq) -> Cu2+(aq) + 2 Ag(s), z = 2
yt_H, yt_S, yt_TS, yt_G, yt_E = cell([(1, H_Cu2), (-2, H_Ag1)],
                                     [(1, S_Cu2), (2, S_Ag), (-1, S_Cu), (-2, S_Ag1)], 2, s_places=0)
val.add("s91-yt-H", m(yt_H))
val.add("s91-yt-S", m(yt_S, 0))
val.add("s91-yt-TS", m(yt_TS))
val.add("s91-yt-G", m(yt_G))
val.add("s91-yt-Ghalf", m(yt_G / 2, 1) if rd(yt_G / 2, 1) * 2 == yt_G else m(yt_G / 2, 2))
val.add("s91-yt-E", Esig(yt_E))
yt_meas = meas(E_Ag, E_Cu)
val.add("s91-yt-Emeas", f"{yt_meas:.3f}")
val.add("s91-yt-dmV", f"{abs(rd(yt_E, 3) - yt_meas) * 1000:.0f}")

# ---------------------------------------------------------------------------------------
# In practice: aluminum smelting, 2 Al2O3(s) + 3 C(graphite) -> 4 Al(l) + 3 CO2(g), z = 12
# ---------------------------------------------------------------------------------------
SM = DATA["materials"]["aluminum_smelting"]
al_Tc = SM["cell_temperature_doe"]["value"]                # 960 C
al_T = al_Tc + T_C0                                        # 1233.15 -> 1233 K (decimals of the input)
al_Tp = round(al_T)
val.add("s91-al-Tc", f"{al_Tc:.0f}")
val.add("s91-al-T", f"{al_Tp:d}")


def janaf_dGf(name, T, col="dGf"):
    """dfG (or dfH, col="dHf") at T by linear interpolation between the two bracketing JANAF rows."""
    rows = sp[name]["janaf_gibbs_table"]["value"]
    lo = max((r for r in rows if r["T"] <= T), key=lambda r: r["T"])
    hi = min((r for r in rows if r["T"] >= T), key=lambda r: r["T"])
    if hi["T"] == lo["T"]:
        return lo[col]
    return lo[col] + (T - lo["T"]) / (hi["T"] - lo["T"]) * (hi[col] - lo[col])


al_z = 12
al_G = rd(3 * janaf_dGf("CO2", al_Tp) - 2 * janaf_dGf("Al2O3", al_Tp), 1)   # kJ/mol
al_H = rd(3 * janaf_dGf("CO2", al_Tp, "dHf") - 2 * janaf_dGf("Al2O3", al_Tp, "dHf"), 1)
# at 298.15 K the JANAF reference state of aluminum is the solid (the text says so)
al_G298 = rd(3 * janaf_dGf("CO2", T0) - 2 * janaf_dGf("Al2O3", T0), 1)
al_Emin = al_G * 1000 / (al_z * F)
al_E298 = al_G298 * 1000 / (al_z * F)
val.add("s91-al-G", f"{al_G:.1f}")
val.add("s91-al-Emin", Esig(al_Emin))
val.add("s91-al-E298", Esig(al_E298))
val.add("s91-al-H", f"{al_H:.1f}")
val.add("s91-al-Edoe", f"{SM['cell_reaction_voltage_doe']['value']:.1f}")   # DOE's computed minimum
assert abs(al_Emin - SM["cell_reaction_voltage_doe"]["value"]) < 0.05
al_V = SM["cell_voltage_doe"]["value"]                     # 4.60 V (stored as 4.6)
al_ce = SM["current_efficiency_doe"]["value"]              # 95 percent, two figures
val.add("s91-al-V", f"{al_V:.2f}")
val.add("s91-al-ce", f"{al_ce:d}")
val.add("s91-al-cef", f"{al_ce / 100:.2f}")                # 0.95, the efficiency as a fraction
# electrical work per mole of Al: 3F of charge at the cell voltage, divided by the efficiency;
# two significant figures, set by the 95 percent
al_wmol = 3 * F * al_V / (al_ce / 100) / 1e6               # MJ per mol Al
al_wmol_p = float(sig(al_wmol, 2))                          # 1.4
al_wkg = al_wmol_p / (M_Al / 1000)                         # MJ per kg, from the printed 1.4
al_wkg_p = float(sig(al_wkg, 2))                            # 52
KWH = 3.6                                                  # MJ per kW h, exact by definition
val.add("s91-kwh", f"{KWH}")
val.add("s91-kwh1", "1")
val.add("s91-MAl", f"{M_Al:.2f}")                          # 26.98 g/mol, as printed in the box
val.add("s91-al-wmol", sig(al_wmol, 2))
val.add("s91-al-wkg", sig(al_wkg, 2))
val.add("s91-al-kwh", sig(al_wkg_p / KWH, 2))
# the same cell (4.60 V, 95 percent), worked out in the DOE report (Table M.1): the direct check
val.add("s91-al-doe-cell", f"{SM['energy_modern_cell_doe']['value']:.2f}")
# per kg of Al, from the printed drG and drH per mole of reaction (4 mol Al) and the printed M
M_Al_p = float(f"{M_Al:.2f}")
al_gkg = al_G / (4 * M_Al_p)                               # kJ/g = MJ/kg, Gibbs energy stored
al_hkg = al_H / (4 * M_Al_p)                               # MJ/kg, enthalpy stored
al_gkg_p, al_hkg_p = float(sig(al_gkg, 3)), float(sig(al_hkg, 3))
val.add("s91-al-gkg", sig(al_gkg, 3))
val.add("s91-al-hkg", sig(al_hkg, 3))
val.add("s91-al-tskg", f"{rd(al_hkg_p - al_gkg_p, 1):.1f}")   # T drS, taken up as heat
val.add("s91-al-share", sig(100 * al_gkg_p / al_wkg_p, 2))
val.add("s91-al-heat", sig(al_wkg_p - al_hkg_p, 2))          # heat released to the bath, W - drH
assert al_H > al_G > 0

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E2 nickel-silver cell, Ni(s) + 2 Ag+ -> Ni2+ + 2 Ag(s), measured E = E(Ag+/Ag) - E(Ni2+/Ni)
e2_E = meas(E_Ag, E_Ni)
e2_G2 = -2 * F * e2_E / 1000
e2_G1 = -1 * F * e2_E / 1000
val.add("s91-e2-E", f"{e2_E:.3f}")
val.add("s91-e2-G2", m(e2_G2, 1))                         # both to 0.1 kJ/mol, the chapter rule
val.add("s91-e2-G1", m(e2_G1, 1))
assert abs(2 * rd(e2_G1, 1) - rd(e2_G2, 1)) <= 0.1 + 1e-9
# E3 copper refining: Cu2+ + 2e- -> Cu
e3_I, e3_h, e3_V = 1.50, 2.00, 0.300                       # A, h, V: chosen exercise conditions
e3_t = e3_h * 3600                                         # 7.20e3 s
e3_q = e3_I * e3_t                                         # 1.08e4 C
e3_q_p = float(sig(e3_q, 3))
e3_xi = e3_q_p / (2 * F)
e3_xi_p = float(sig(e3_xi, 3))
e3_mass = e3_xi_p * M_Cu
e3_w = e3_q_p * e3_V / 1000                                # kJ
val.add("s91-e3-I", f"{e3_I:.2f}")
val.add("s91-e3-h", f"{e3_h:.2f}")
val.add("s91-e3-V", f"{e3_V:.3f}")
val.add("s91-e3-t", sig(e3_t / 1e3, 3))                    # mantissa of 7.20e3 s
val.add("s91-e3-q", sig(e3_q / 1e4, 3))                    # mantissa of 1.08e4 C
assert 1 <= e3_q / 1e4 < 10 and 1 <= e3_t / 1e3 < 10
val.add("s91-e3-xi", sig(e3_xi, 3))
val.add("s91-MCu", f"{M_Cu}")
val.add("s91-e3-m", sig(e3_mass, 3))
val.add("s91-e3-w", sig(e3_w, 3))
# E4 chlor-alkali electrolysis, 2 Cl- + 2 H2O(l) -> Cl2(g) + H2(g) + 2 OH-, z = 2
H_Cl, S_Cl = species("Cl-", "dHf_298_aq"), species("Cl-", "S_298_aq")
H_OH, S_OH = species("OH-", "dHf_298_aq"), species("OH-", "S_298_aq")
H_W, S_W = species("H2O", "dHf_298_l"), species("H2O", "S_298_l")
S_Cl2, S_H2 = species("Cl2", "S_298_g"), species("H2", "S_298_g")
e4_H, e4_S, e4_TS, e4_G, e4_E = cell([(2, H_OH), (-2, H_Cl), (-2, H_W)],
                                     [(1, S_Cl2), (1, S_H2), (2, S_OH), (-2, S_Cl), (-2, S_W)], 2)
for k, v in (("HCl1", H_Cl), ("HOH", H_OH), ("HW", H_W), ("SW", S_W), ("SCl2", S_Cl2)):
    val.add(f"s91-{k}", reg(v))
# CODATA prints these two entropies to two decimals (56.60 +- 0.20, -10.90 +- 0.20); JSON drops the
# trailing zero (chapter editor, flag C8)
val.add("s91-SCl1", f"{S_Cl:.2f}")
val.add("s91-SOH", f"{S_OH:.2f}")
assert DATA["species"]["Cl-"]["S_298_aq"]["uncertainty"].endswith("0.20")
assert DATA["species"]["OH-"]["S_298_aq"]["uncertainty"].endswith("0.20")
val.add("s91-SH2", f"{S_H2:.3f}")                          # 130.680, as Section 5.1 prints it (± 0.003)
val.add("s91-e4-H", m(e4_H))
val.add("s91-e4-S", m(e4_S))
val.add("s91-e4-TS", m(e4_TS))
val.add("s91-e4-G", m(e4_G))
val.add("s91-e4-E", Esig(-e4_E))                           # the minimum voltage, a magnitude
assert e4_E < 0
# E6 RT/F at the smelter temperature of the In practice box, 1233 K (chapter editor, flag C15:
# 9.3 already evaluates RT/F at body temperature); R printed as Sections 8.3 and 9.3 print it
R_PR = f"{R:.4f}"                                          # 8.3145 (flag C7)
val.add("s91-e6-T", f"{al_Tp:d}")
val.add("s91-R", R_PR)
e6_RTF = float(R_PR) * al_Tp / F * 1000                    # mV, from the printed R, T and F
val.add("s91-e6-RTF", sig(e6_RTF, 4))                      # four figures, as T = 1233 K has
val.add("s91-e6-fac", sig(float(sig(e6_RTF, 4)) / float(RTF_PR), 2))
# the Daniell E in units of RT/F, from the printed 1.100 V and 25.693 mV
val.add("s91-e6-ratio", sig(rd(dn_E, 3) / (float(RTF_PR) / 1000), 3))
# P1 Daniell reaction in a beaker and in a reversible cell (values of the Worked example)
# share of -drH that a reversible cell releases as heat; D24 / PC-031 (v2, 2026-11-21): from the
# unrounded T drS and drH of the Example's formation values, rounded once (v1: 2.7 from the printed
# 6.0 and 218.3; the full value is 2.77)
p1_H = dsum([(1, H_Zn2), (-1, H_Cu2)])
p1_TS = T0 * dsum([(1, S_Zn2), (1, S_Cu), (-1, S_Zn), (-1, S_Cu2)]) / 1000
val.add("s91-p1-pct", sig(100 * p1_TS / p1_H, 2))
# P2 chlor-alkali cell at a supposed 3.100 V with every electron used for the reaction
p2_V = 3.100                                               # V, chosen; four figures for the balance
p2_W = rd(2 * F * p2_V / 1000, 1)                          # kJ per mol of Cl2
val.add("s91-p2-V", f"{p2_V:.3f}")
val.add("s91-p2-W", f"{p2_W:.1f}")
val.add("s91-p2-diss", f"{rd(p2_W - e4_G, 1):.1f}")       # W - drG (e4_G is drG, positive)
assert e4_G > 0
val.add("s91-p2-q", f"{rd(p2_W - e4_H, 1):.1f}")          # heat released, W - drH
val.add("s91-p2-share", sig(100 * e4_G / p2_W, 3))
# P3 zinc - silver chloride cell, Zn(s) + 2 AgCl(s) -> Zn2+ + 2 Ag(s) + 2 Cl-, z = 2 (CODATA only)
H_AgCl, S_AgCl = species("AgCl", "dHf_298_s"), species("AgCl", "S_298_s")
p3_H, p3_S, p3_TS, p3_G, p3_E = cell([(1, H_Zn2), (2, H_Cl), (-2, H_AgCl)],
                                     [(1, S_Zn2), (2, S_Ag), (2, S_Cl), (-1, S_Zn), (-2, S_AgCl)], 2)
val.add("s91-HAgCl", reg(H_AgCl))
val.add("s91-SAgCl", reg(S_AgCl))
val.add("s91-p3-H", m(p3_H))
val.add("s91-p3-S", m(p3_S))
val.add("s91-p3-TS", m(p3_TS))
val.add("s91-p3-G", m(p3_G))
val.add("s91-p3-E", Esig(p3_E))
assert p3_H < 0 and p3_S < 0 and p3_G < 0

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("F", F_full, "RT/F mV", RTF)
print("Daniell", dn_H, dn_S, dn_TS, dn_G, dn_E, "meas", dn_meas, "w/g", dn_wg, "q/g", dn_qg)
print("Cu-Ag", yt_H, yt_S, yt_TS, yt_G, yt_E, "meas", yt_meas)
print("Al: T", al_Tp, "G", al_G, "Emin", al_Emin, "G298", al_G298, "E298", al_E298,
      "w/mol", al_wmol, "w/kg", al_wkg, "kWh", al_wkg_p / KWH, "gibbs/kg", al_gkg)
print("E2", e2_E, e2_G2, e2_G1, "E3", e3_xi, e3_mass, e3_w, "E4", e4_H, e4_S, e4_TS, e4_G, e4_E)
print("P2", p2_W, p2_W - e4_G, p2_W - e4_H, "P3", p3_H, p3_S, p3_TS, p3_G, p3_E)
for k, v in val.items:
    print(k, "=", v)
