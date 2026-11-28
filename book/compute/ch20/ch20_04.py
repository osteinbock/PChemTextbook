"""Section 20.4 Beyond the mean field: correlation, density functionals and predictions.

Writes compute/out/ch20_04.tex (every number of the section, its practice items, challenges,
solutions, alt text and long description) and figures/ch20_04_cost.{pdf,svg,csv}.

Sources
- registry: species.H2O.energies_cccbdb, geometry_calc_cccbdb, vibrational_frequencies_calc_cccbdb,
  vibrational_frequencies_cccbdb, bond_length_OH_cccbdb, bond_angle_HOH_cccbdb, dHf_298_g;
  species.H.dHf_298_g, species.O.dHf_298_g (atomization enthalpy as Section 3.2 computes it);
  species.CH3OH.timings_cccbdb; history.kohn-sham-1965; constants E_h, N_A, k_B.
- compute/ch20/ch20_04_psi4.json, written by compute/ch20/ch20_04_psi4.py with Psi4 1.11 (the worked
  calculation, run from the listing printed in the section, and the atomization single points). This
  script never imports Psi4, so the book builds without it.

Registry numbers check (work/ch19/flags_registry.json), how this script handles the findings:
- N3 (scaled frequencies): every scaled value is recomputed here as scale factor x stored harmonic;
  the database's printed scaled numbers are never used or cited.
- N10 (formal cost exponents): not printed. Only the measured two-point slopes of the methanol timings,
  said to be measured on one old workstation.
- N1, N2, N4, N5, N7, N8, N9: concern other sections' values (O2+, N2+ ionization energies, H2 force
  constant, dipoles, electronegativity, the water photoelectron label, H2+); none is used here.
- N6 (history entries beyond their locator): the only history entry used, kohn-sham-1965, is supported
  by its title; the text attributes to Kohn and Sham only the self-consistent equations of 1965.

Chosen inputs (not registry data; written once here and printed through \\val): T = 298.15 K for the
enthalpies (the temperature of the registry's formation enthalpies and of Psi4's thermochemistry);
the time budget of one day in C1; the tolerance bands of prc-ch20-cor-run (1 pm, 1 degree, 2 percent).

Rounding: shared sig(); where a step prints its inputs, the printed result is computed from the printed
inputs and checked against the unrounded chain.
"""
import csv
import json
import math
import os
import re
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

SP = DATA["species"]
val = Values("ch20_04")


def put(key, text):
    return val.add(key, text)


def entry(sp, prop):
    return SP[sp][prop]


def f1(x):
    return f"{x:.1f}"


def f2(x):
    return f"{x:.2f}"


def signed(x, fmt):
    s = fmt(x)
    if s.lstrip("-").strip("0.") == "":      # rounds to zero: no sign
        return fmt(0.0)
    return s if s.startswith("-") else "+" + s


def words(s):
    return s.replace("-", "−")


# ---------------------------------------------------------------------------------------
# constants
# ---------------------------------------------------------------------------------------
EH = const("E_h")
NA = const("N_A")
KB = const("k_B")
R = KB * NA
EHKJ = EH * NA / 1000                       # kJ mol-1 per hartree
EHKJ_PR = float(sig(EHKJ, 5))               # 2625.5
put("s204-ehkj", sig(EHKJ, 5))
assert sig(EHKJ, 5) == "2625.5"

# ---------------------------------------------------------------------------------------
# water energies (CCCBDB), correlation energies within a basis
# ---------------------------------------------------------------------------------------
en = entry("H2O", "energies_cccbdb")
assert "frozen core" in en["conditions"]
E = {row["method"]: row for row in en["value"]}
BASES = ["STO-3G", "3-21G", "6-31G*", "cc-pVDZ", "cc-pVTZ", "cc-pVQZ", "aug-cc-pVQZ"]
METHODS = ["HF", "MP2", "CCSD", "CCSD(T)"]


def ecorr(m, b):
    return E[m][b] - E["HF"][b]                 # hartree, negative


# lead: the basis-limited correlation energy (aug-cc-pVQZ) against the atomization enthalpy
ec_aqz = ecorr("CCSD(T)", "aug-cc-pVQZ")
ec_aqz_pr = float(sig(-ec_aqz, 4))              # 0.2969 Eh
put("s204-lead-ec", sig(-ec_aqz, 4))
lead_kj = ec_aqz_pr * EHKJ_PR
put("s204-lead-eckj", sig(lead_kj, 3))          # 780
assert sig(lead_kj, 3) == sig(-ec_aqz * EHKJ, 3)
put("s204-lead-etot", f"{-E['CCSD(T)']['aug-cc-pVQZ']:.1f}")   # 76.4, "about" in the lead (D24)
lead_pct = ec_aqz_pr / float(f"{-E['CCSD(T)']['aug-cc-pVQZ']:.4f}") * 100
put("s204-lead-pct", sig(lead_pct, 2))          # 0.39

# atomization enthalpy at 298.15 K, as Section 3.2 computes it (each formation enthalpy rounded to 0.1)
def r1(x):
    return round(x + 0.0, 1)


dH_H = r1(SP["H"]["dHf_298_g"]["value"])
dH_O = r1(SP["O"]["dHf_298_g"]["value"])
dH_W = r1(SP["H2O"]["dHf_298_g"]["value"])
at_h2o = r1(dH_O + 2 * dH_H - dH_W)
put("s204-at-h2o", f1(at_h2o))                  # 927.0
put("s204-lead-ratio", sig(float(sig(lead_kj, 3)) / at_h2o * 100, 2))   # 84 percent

# water: ten electrons, thirty coordinates (DFT paragraph)
n_el = 8 + 1 + 1                                # atomic numbers of O, H, H
put("s204-nel", "ten" if n_el == 10 else str(n_el))
put("s204-ncoord", "thirty" if 3 * n_el == 30 else str(3 * n_el))

# Table 1: cc-pVTZ totals, correlation energies and shares, and aug-cc-pVQZ correlation energies
for m in METHODS:
    k = m.lower().replace("(t)", "t")
    put(f"s204-t1-{k}-e", f"{-E[m]['cc-pVTZ']:.4f}")   # 0.1 mEh is all the prose needs (D24)
    if m != "HF":
        put(f"s204-t1-{k}-ec", f1(-ecorr(m, "cc-pVTZ") * 1000))
        put(f"s204-t1-{k}-sh", f1(ecorr(m, "cc-pVTZ") / ecorr("CCSD(T)", "cc-pVTZ") * 100))
        put(f"s204-t1-{k}-ecq", f1(-ecorr(m, "aug-cc-pVQZ") * 1000))
        put(f"s204-t1-{k}-shq", f1(ecorr(m, "aug-cc-pVQZ") / ecorr("CCSD(T)", "aug-cc-pVQZ") * 100))
# text: triples' share, the basis growth of the correlation energy against the HF change
trip = (E["CCSD(T)"]["cc-pVTZ"] - E["CCSD"]["cc-pVTZ"]) * 1000
put("s204-trip-mEh", f1(-trip))                                  # 7.7
put("s204-trip-kj", sig(-trip / 1000 * EHKJ, 2))                 # 20
grow = (ecorr("CCSD(T)", "aug-cc-pVQZ") - ecorr("CCSD(T)", "cc-pVTZ")) * 1000
hfch = (E["HF"]["aug-cc-pVQZ"] - E["HF"]["cc-pVTZ"]) * 1000
put("s204-grow-mEh", f1(-grow))                                   # 22.5
put("s204-hfch-mEh", f1(-hfch))                                   # 8.9
put("s204-ec-tz", f1(-ecorr("CCSD(T)", "cc-pVTZ") * 1000))
put("s204-ec-aqz", f1(-ecorr("CCSD(T)", "aug-cc-pVQZ") * 1000))
# MP2 ranks below CCSD in every basis from 6-31G* up (check, as the text says "in every basis")
for b in BASES[2:]:
    assert abs(ecorr("MP2", b)) < abs(ecorr("CCSD", b)) < abs(ecorr("CCSD(T)", b)), b

# B3LYP total energy lies below CCSD(T) in every basis (the trap)
for b in BASES:
    assert E["B3LYP"][b] < E["CCSD(T)"][b], b
put("s204-b3-e", f"{-E['B3LYP']['cc-pVTZ']:.4f}")   # 76.4598; 0.1 mEh is all the prose needs (D24)
put("s204-b3-below", f1((E["CCSD(T)"]["cc-pVTZ"] - E["B3LYP"]["cc-pVTZ"]) * 1000))   # 127.6 mEh

# ---------------------------------------------------------------------------------------
# Psi4 results (JSON written by ch20_04_psi4.py)
# ---------------------------------------------------------------------------------------
with open(os.path.join(ROOT, "compute", "ch20", "ch20_04_psi4.json"), encoding="utf-8") as f:
    P = json.load(f)
L, A = P["listing_run"], P["atomization"]
assert L["psi4_version"] == "1.11" and A["psi4_version"] == "1.11"
put("s204-psi4-ver", L["psi4_version"])
# the listing in the text must be the input that was run, character for character
tex = open(os.path.join(ROOT, "src", "ch20_04.tex"), encoding="utf-8").read()
blocks = re.findall(r"\\begin\{verbatim\}\n(.*?)\\end\{verbatim\}", tex, re.S)
if "% PLACEHOLDER" not in tex:
    assert L["listing"] in blocks, "the verbatim listing in ch20_04.tex differs from the input that was run"
    assert L["command"] in tex.replace("\\_", "_"), "the printed run command differs from the one used"
    assert "\\texttt{" + L["command"].replace("_", "\\_") + "}" in tex

# atomization energies (electronic, from the bottom of the well) at the measured structure
AE = A["energies_hartree"]
De = {}
for m in ("HF", "MP2", "CCSD(T)", "B3LYP"):
    De[m] = (AE["O"][m] + 2 * AE["H"][m] - AE["H2O"][m]) * EHKJ      # kJ mol-1
    k = m.lower().replace("(t)", "t")
    put(f"s204-de-{k}", f1(De[m]))
de_hf_pr, de_cc_pr = float(f1(De["HF"])), float(f1(De["CCSD(T)"]))
put("s204-de-miss", f1(de_cc_pr - de_hf_pr))                       # 296.3
put("s204-de-misspct", sig((de_cc_pr - de_hf_pr) / de_cc_pr * 100, 2))
# most of the correlation energy is in the atoms too: water's and the O atom's CCSD(T) correlation
# energy within cc-pVTZ (the H atom has none, one electron); their difference is the 296 kJ/mol above
cor_w = -(AE["H2O"]["CCSD(T)"] - AE["H2O"]["HF"]) * EHKJ
cor_o = -(AE["O"]["CCSD(T)"] - AE["O"]["HF"]) * EHKJ
assert AE["H"]["CCSD(T)"] == AE["H"]["HF"]
put("s204-cor-w-kj", sig(cor_w, 3))                                # 722
put("s204-cor-o-kj", sig(cor_o, 3))                                # 426
assert int(sig(cor_w, 3)) - int(sig(cor_o, 3)) == round(de_cc_pr - de_hf_pr)
# Psi4 CCSD(T) energy at the measured structure against the database's at its own minimum
put("s204-psi-cc-e", f"{-AE['H2O']['CCSD(T)']:.6f}")
dcc = (AE["H2O"]["CCSD(T)"] - E["CCSD(T)"]["cc-pVTZ"]) * 1e6
put("s204-psi-cc-diff", sig(abs(dcc), 1))                          # microhartree
assert dcc > 0                                                     # the measured structure lies above the minimum

# enthalpy at 298.15 K: Delta_at H = H(O) + 2 H(H) - H(H2O). Water carries its zero-point energy
# E0 = (1/2) h c (nu1 + nu2 + nu3) per molecule (database B3LYP/cc-pVTZ harmonics of Table 3) plus
# 4RT (3/2 RT translation, 3/2 RT rotation, RT for pV); each free atom carries 5/2 RT.
T = L["thermo_T_K"]
assert T == 298.15
put("s204-T", f"{T:.2f}")
HC = const("h") * const("c") * NA * 100                            # J mol-1 per cm-1
put("s204-hcna", f"{HC:.3f}")                                      # 11.963
_vf_b3 = {row["level"]: row for row in entry("H2O", "vibrational_frequencies_calc_cccbdb")["value"]}["B3LYP/cc-pVTZ"]
zsum = _vf_b3["nu1_A1"] + _vf_b3["nu2_A1"] + _vf_b3["nu3_B2"]
put("s204-zpe-sum", str(zsum))                                     # 9341 cm-1
zpe = 0.5 * float(f"{HC:.3f}") * zsum / 1000                       # kJ mol-1, from the printed inputs
zpe_pr = f1(zpe)
put("s204-zpe", zpe_pr)                                            # 55.9
assert abs(zpe - L["zpve_kJ_mol"]) < 0.1                           # Psi4's own ZPE from its run
RT = R * T / 1000
put("s204-rt", f"{RT:.3f}")                                        # 2.479
rt4_pr = f1(4 * float(f"{RT:.3f}"))
put("s204-4rt", rt4_pr)                                            # 9.9
hcorr_pr = float(zpe_pr) + float(rt4_pr)
put("s204-hcorr", f1(hcorr_pr))                                    # 65.8
hcorr = L["thermal_enthalpy_correction_kJ_mol"]                    # Psi4: ZPE + 4RT + vibrational excitation
assert abs(hcorr - L["zpve_kJ_mol"] - 4 * RT) < 0.05               # the excitation is negligible at 298 K
assert abs(hcorr_pr - hcorr) < 0.1
atoms_term = 3 * 2.5 * RT
atoms_pr = float(f1(3 * 2.5 * float(f"{RT:.3f}")))
put("s204-atoms-rt", f1(atoms_pr))                                 # 18.6
assert f1(atoms_pr) == f1(atoms_term)
dHat = {}
for m in ("HF", "MP2", "CCSD(T)", "B3LYP"):
    k = m.lower().replace("(t)", "t")
    v = float(f1(De[m])) - hcorr_pr + atoms_pr                       # from the printed inputs
    dHat[m] = v
    put(f"s204-dhat-{k}", f1(v))
    assert abs(v - (De[m] - hcorr + atoms_term)) < 0.15
put("s204-dhat-cc-err", f1(at_h2o - dHat["CCSD(T)"]))               # 32.7
put("s204-dhat-cc-errpct", sig((at_h2o - dHat["CCSD(T)"]) / at_h2o * 100, 2))
put("s204-dhat-hf-pct", sig(dHat["HF"] / at_h2o * 100, 2))         # HF gives 65 percent
put("s204-de-b3-cc", f1(float(f1(De["B3LYP"])) - de_cc_pr))         # B3LYP minus CCSD(T), kJ/mol
put("s204-de-mp2-cc", f1(float(f1(De["MP2"])) - de_cc_pr))          # MP2 minus CCSD(T), kJ/mol
assert De["MP2"] > De["CCSD(T)"] and De["B3LYP"] > De["CCSD(T)"]

# worked calculation results (Table 4)
r_run = L["r_OH_angstrom"][0] * 100                                # pm
assert abs(L["r_OH_angstrom"][0] - L["r_OH_angstrom"][1]) < 1e-9
th_run = L["angle_HOH_degree"]
put("s204-run-r", f2(r_run))
put("s204-run-th", f2(th_run))
put("s204-run-e", f"{-L['energy_opt_final_hartree']:.6f}")
put("s204-run-nbf", str(L["n_basis_functions_orbital"]))
put("s204-run-steps", str(L["optimization_steps"]))
assert L["imaginary_frequencies"] == []
# map Psi4's modes onto the spectroscopists' numbering by symmetry: nu1 the A1 stretch, nu2 the A1 bend,
# nu3 the B2 stretch
pairs = sorted(zip([float(x) for x in L["frequency_tokens_as_printed"]], L["irreps_as_printed"]))
a1 = [f for f, s in pairs if s == "A1"]
b2 = [f for f, s in pairs if s == "B2"]
run_nu = {1: max(a1), 2: min(a1), 3: b2[0]}
for i in (1, 2, 3):
    put(f"s204-run-nu{i}", f"{run_nu[i]:.0f}")
VF0 = {row["level"]: row for row in entry("H2O", "vibrational_frequencies_calc_cccbdb")["value"]}["B3LYP/cc-pVTZ"]
put("s204-run-dnu-db", str(max(abs(int(f"{run_nu[i]:.0f}") - VF0[k]) for i, k in
                               ((1, "nu1_A1"), (2, "nu2_A1"), (3, "nu3_B2")))))
wall = L["wall_time_s_printed_by_psi4"]
put("s204-run-s", sig(wall, 1))                                    # seconds, printed by Psi4
# (chapter editor, flag C1: only the stored run's own time is printed; the earlier run times typed
# into the JSON by hand are gone)
# the optimized geometry as Psi4 prints it (angstrom) under "Final optimized geometry and variables"
put("s204-run-r-ang", L["optimized_zmatrix_as_printed"][0])        # 0.961301
put("s204-run-th-out", L["optimized_zmatrix_as_printed"][2])       # 104.583346
assert abs(float(L["optimized_zmatrix_as_printed"][0]) - L["r_OH_angstrom"][0]) < 1e-9
# the frequencies as Psi4 lists them, in increasing order (the bend first)
ftok = L["frequency_tokens_as_printed"]
assert [float(x) for x in ftok] == sorted(float(x) for x in ftok)
put("s204-run-f-first", ftok[0])                                   # 1638.8585
put("s204-at-min", sig(A["wall_time_s_measured_by_script"] / 60, 1))

# ---------------------------------------------------------------------------------------
# geometries (Table 2)
# ---------------------------------------------------------------------------------------
r_exp = SP["H2O"]["bond_length_OH_cccbdb"]["value"] * 100          # 95.8 pm
th_exp = SP["H2O"]["bond_angle_HOH_cccbdb"]["value"]               # 104.4776 degree
put("s204-exp-r", f1(r_exp))
put("s204-exp-th", f2(th_exp))        # to 0.01 degree beside the computed angles of Tables 2 and 4
put("s204-exp-th-1", f1(th_exp))      # the chapter's 0.1 degree for a rough check (flag C5)
G = {row["level"]: row for row in entry("H2O", "geometry_calc_cccbdb")["value"]}
T2 = ["HF/STO-3G", "HF/cc-pVQZ", "B3LYP/cc-pVTZ", "MP2/cc-pVTZ", "CCSD(T)/cc-pVTZ", "CCSD(T)/cc-pVQZ"]


def gkey(level):
    return level.lower().replace("(t)", "t").replace("/", "-").replace("*", "s")


for lv in T2 + ["HF/6-31G*", "B3LYP/6-31G*", "MP2/6-31G*", "HF/cc-pVTZ"]:
    g = G[lv]
    k = gkey(lv)
    r_pm = g["r_OH"] * 100
    put(f"s204-g-{k}-r", f1(r_pm))
    put(f"s204-g-{k}-th", f2(g["angle_HOH"]))
    put(f"s204-g-{k}-dr", signed(float(f1(r_pm)) - float(f1(r_exp)), f1))
    put(f"s204-g-{k}-dth", signed(float(f2(g["angle_HOH"])) - float(f2(th_exp)), f2))
# text: HF/cc-pVQZ too short and too wide; correlated levels within about a picometer and a degree
hfq = G["HF/cc-pVQZ"]
put("s204-hfq-short", f1(float(f1(r_exp)) - float(f1(hfq["r_OH"] * 100))))          # 1.8 pm
put("s204-hfq-wide", f2(float(f2(hfq["angle_HOH"])) - float(f2(th_exp))))            # 1.74 degree
for lv in ["B3LYP/cc-pVTZ", "MP2/cc-pVTZ", "CCSD(T)/cc-pVTZ", "CCSD(T)/cc-pVQZ"]:
    assert abs(G[lv]["r_OH"] * 100 - r_exp) < 1.0 and abs(G[lv]["angle_HOH"] - th_exp) < 1.0, lv
# the run against the database's B3LYP/cc-pVTZ row
put("s204-run-dr-db", f2(abs(r_run - G["B3LYP/cc-pVTZ"]["r_OH"] * 100)))
put("s204-run-dth-db", f2(abs(th_run - G["B3LYP/cc-pVTZ"]["angle_HOH"])))
put("s204-db-b3-r", f2(G["B3LYP/cc-pVTZ"]["r_OH"] * 100))
put("s204-db-b3-th", f2(G["B3LYP/cc-pVTZ"]["angle_HOH"]))
put("s204-db-b3-e", f"{-E['B3LYP']['cc-pVTZ']:.6f}")
put("s204-run-de-db", sig(abs(L["energy_opt_final_hartree"] - E["B3LYP"]["cc-pVTZ"]) * 1e6, 1))
# the measured bond length is given to 0.001 angstrom, 0.1 pm
r_txt = repr(SP["H2O"]["bond_length_OH_cccbdb"]["value"])
put("s204-exp-r-prec", f"{10 ** -(len(r_txt.split('.')[1])) * 100:.1f}")
# the starting structure of the listing, read from the listing itself
m_in = re.search(r"H 1 ([\d.]+) 2 ([\d.]+)", L["listing"])
put("s204-in-r", m_in.group(1))
put("s204-in-th", m_in.group(2))
put("s204-in-r-pm", f"{float(m_in.group(1)) * 100:.0f}")         # 96 pm
put("s204-in-mem", re.search(r"memory (\d+) gb", L["listing"]).group(1))

# ---------------------------------------------------------------------------------------
# frequencies (Table 3), flag N3: scaled values recomputed here
# ---------------------------------------------------------------------------------------
XF = {row["mode"]: row for row in entry("H2O", "vibrational_frequencies_cccbdb")["value"]}
assert XF[1]["description"].startswith("OH symmetric") and XF[2]["description"] == "bend"
VF = {row["level"]: row for row in entry("H2O", "vibrational_frequencies_calc_cccbdb")["value"]}
NU = {1: "nu1_A1", 2: "nu2_A1", 3: "nu3_B2"}
for i in (1, 2, 3):
    put(f"s204-x-fund{i}", str(XF[i]["fundamental"]))
    put(f"s204-x-harm{i}", str(XF[i]["harmonic"]))
gaps = [XF[i]["harmonic"] - XF[i]["fundamental"] for i in (1, 2, 3)]
put("s204-gap-min", str(min(gaps)))
put("s204-gap-max", str(max(gaps)))
T3 = ["HF/cc-pVTZ", "B3LYP/cc-pVTZ", "CCSD(T)/cc-pVTZ"]
for lv in T3 + ["MP2/cc-pVTZ", "HF/STO-3G", "HF/6-31G*", "B3LYP/6-31G*"]:
    k = gkey(lv)
    for i in (1, 2, 3):
        put(f"s204-f-{k}-{i}", str(VF[lv][NU[i]]))
    put(f"s204-f-{k}-sf", f"{VF[lv]['scale_factor']:.4f}")


def dev_pct(lv, i):
    return (VF[lv][NU[i]] - XF[i]["harmonic"]) / XF[i]["harmonic"] * 100


cc_dev = [VF["CCSD(T)/cc-pVTZ"][NU[i]] - XF[i]["harmonic"] for i in (1, 2, 3)]
put("s204-cc-maxdev", str(max(abs(d) for d in cc_dev)))           # 19 cm-1
put("s204-cc-maxpct", sig(max(abs(dev_pct("CCSD(T)/cc-pVTZ", i)) for i in (1, 2, 3)), 2))
b3_dev = [VF["B3LYP/cc-pVTZ"][NU[i]] - XF[i]["harmonic"] for i in (1, 2, 3)]
assert all(d < 0 for d in b3_dev)
put("s204-b3-maxdev", str(max(abs(d) for d in b3_dev)))           # 42 cm-1
put("s204-b3-maxpct", sig(max(abs(dev_pct("B3LYP/cc-pVTZ", i)) for i in (1, 2, 3)), 2))
hf_pct = [dev_pct("HF/cc-pVTZ", i) for i in (1, 2, 3)]
assert all(p > 0 for p in hf_pct)
put("s204-hf-minpct", sig(min(hf_pct), 2))
put("s204-hf-maxpct", sig(max(hf_pct), 2))
# scaled B3LYP/cc-pVTZ values against the fundamentals (recomputed, flag N3)
sf_b3 = VF["B3LYP/cc-pVTZ"]["scale_factor"]
sc_b3 = {i: sf_b3 * VF["B3LYP/cc-pVTZ"][NU[i]] for i in (1, 2, 3)}
for i in (1, 2, 3):
    put(f"s204-sc-b3-{i}", f"{sc_b3[i]:.0f}")
put("s204-sc-b3-maxdev", str(max(abs(int(f"{sc_b3[i]:.0f}") - XF[i]["fundamental"]) for i in (1, 2, 3))))

# ---------------------------------------------------------------------------------------
# cost: methanol timings (Figure 1, Math note, Worked example)
# ---------------------------------------------------------------------------------------
tm = entry("CH3OH", "timings_cccbdb")
assert "Gaussian 98" in tm["conditions"] and "RS6000" in tm["conditions"]
TM = {row["level"]: row for row in tm["value"]}
TB = ["6-31G*", "cc-pVDZ", "6-311+G**", "aug-cc-pVDZ", "cc-pVTZ", "aug-cc-pVTZ"]
NBF = {b: TM["basis functions"][b] for b in TB}
TB = sorted(TB, key=lambda b: NBF[b])
assert TB[-2:] == ["cc-pVTZ", "aug-cc-pVTZ"]
CM = ["HF", "B3LYP", "MP2FC", "CCSD", "CCSD(T)"]
n1, n2 = NBF["cc-pVTZ"], NBF["aug-cc-pVTZ"]
put("s204-n1", str(n1))
put("s204-n2", str(n2))
put("s204-nmin", str(NBF[TB[0]]))
SLOPE = {}
for m in CM:
    k = m.lower().replace("(t)", "t").replace("mp2fc", "mp2")
    s = math.log(TM[m]["aug-cc-pVTZ"] / TM[m]["cc-pVTZ"]) / math.log(n2 / n1)
    SLOPE[m] = float(sig(s, 2))
    put(f"s204-sl-{k}", sig(s, 2))
    put(f"s204-tm-{k}-small", str(TM[m][TB[0]]))
    put(f"s204-tm-{k}-t1", str(TM[m]["cc-pVTZ"]))
    put(f"s204-tm-{k}-t2", str(TM[m]["aug-cc-pVTZ"]))
put("s204-ratio-n", f"{n2 / n1:.3f}")
# the text: HF, B3LYP and MP2 slopes lie between B3LYP's and MP2's
assert min(SLOPE[m] for m in ("HF", "B3LYP", "MP2FC")) == SLOPE["B3LYP"]
assert max(SLOPE[m] for m in ("HF", "B3LYP", "MP2FC")) == SLOPE["MP2FC"]
# the two-point slope shown in the text for CCSD(T): ln(t2/t1)/ln(N2/N1), from the printed logarithms
cc_lt = float(f"{math.log(TM['CCSD(T)']['aug-cc-pVTZ'] / TM['CCSD(T)']['cc-pVTZ']):.3f}")
cc_ln = float(f"{math.log(n2 / n1):.3f}")
put("s204-sl-cc-lt", f"{cc_lt:.3f}")                               # 2.129
put("s204-sl-cc-ln", f"{cc_ln:.3f}")                               # 0.461
assert sig(cc_lt / cc_ln, 2) == sig(math.log(TM["CCSD(T)"]["aug-cc-pVTZ"] / TM["CCSD(T)"]["cc-pVTZ"])
                                     / math.log(n2 / n1), 2)
# the uneven rise: the largest jump of Hartree-Fock lies between aug-cc-pVDZ and cc-pVTZ
put("s204-n-adz", str(NBF["aug-cc-pVDZ"]))                        # 82
put("s204-tm-hf-adz", str(TM["HF"]["aug-cc-pVDZ"]))                # 26 s
steps = {(TB[i], TB[i + 1]): TM["HF"][TB[i + 1]] / TM["HF"][TB[i]] for i in range(len(TB) - 1)}
assert max(steps, key=steps.get) == ("aug-cc-pVDZ", "cc-pVTZ")
put("s204-hf-jump", sig(steps[("aug-cc-pVDZ", "cc-pVTZ")], 2))    # about 11 times
put("s204-cc-hf-x", sig(TM["CCSD(T)"]["aug-cc-pVTZ"] / TM["HF"]["aug-cc-pVTZ"], 2))   # 12
# all-six fit for HF and CCSD(T) (lower slopes: overhead)
def fit_slope(m):
    xs = [math.log(NBF[b]) for b in TB]
    ys = [math.log(TM[m][b]) for b in TB]
    xm, ym = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / sum((x - xm) ** 2 for x in xs)


put("s204-fit-hf", sig(fit_slope("HF"), 2))
put("s204-fit-cct", sig(fit_slope("CCSD(T)"), 2))
assert fit_slope("HF") < SLOPE["HF"] and fit_slope("CCSD(T)") < SLOPE["CCSD(T)"]
# Math note: doubling N multiplies t by 2^b; 2^3 = 8, 2^5 = 32
put("s204-mn-b3", "3")
put("s204-mn-b5", "5")
put("s204-mn-8", str(2 ** 3))
put("s204-mn-32", str(2 ** 5))

# Worked example: a molecule twice as large, CCSD(T) and B3LYP
f_cc = 2 ** SLOPE["CCSD(T)"]
f_b3 = 2 ** SLOPE["B3LYP"]
put("s204-ex-fcc", sig(f_cc, 2))                                  # 24
put("s204-ex-fb3", sig(f_b3, 2))                                  # 9.2
t_cc_h = TM["CCSD(T)"]["aug-cc-pVTZ"] / 3600
put("s204-ex-tcc-h", sig(t_cc_h, 2))                              # 4.5 h
t_cc2 = float(sig(t_cc_h, 2)) * float(sig(f_cc, 2))
put("s204-ex-tcc2-h", sig(t_cc2, 2))                              # 110 h
# days from the unrounded hours (16,073 s x 2^4.6 = 108 h), not from the rounded 110 h
put("s204-ex-tcc2-d", sig(t_cc_h * f_cc / 24, 2))                 # 4.5 days
assert sig(t_cc_h * f_cc / 24, 2) == sig(t_cc2 / 24, 2)
t_b3_min = TM["B3LYP"]["aug-cc-pVTZ"] / 60
put("s204-ex-tb3-min", sig(t_b3_min, 2))                          # 23 min
t_b32 = float(sig(t_b3_min, 2)) * float(sig(f_b3, 2)) / 60
put("s204-ex-tb32-h", sig(t_b32, 2))                              # 3.5 h
put("s204-ex-ln2", f"{math.log(2):.4f}")
put("s204-ex-cc-exp", f"{SLOPE['CCSD(T)'] * float(f'{math.log(2):.4f}'):.3f}")
# Your turn: three times as large, MP2
put("s204-yt-f", sig(3 ** SLOPE["MP2FC"], 2))                     # 47

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P1 correlation energies within cc-pVQZ in kJ/mol; share of MP2
q = "cc-pVQZ"
put("s204-p1-hf", f"{-E['HF'][q]:.6f}")
put("s204-p1-mp2", f"{-E['MP2'][q]:.6f}")
put("s204-p1-cct", f"{-E['CCSD(T)'][q]:.6f}")
ec_mp2_q = float(f"{(E['MP2'][q] - E['HF'][q]):.6f}")
ec_cc_q = float(f"{(E['CCSD(T)'][q] - E['HF'][q]):.6f}")
put("s204-p1-ec-mp2", f"{-ec_mp2_q:.6f}")
put("s204-p1-ec-cct", f"{-ec_cc_q:.6f}")
put("s204-p1-kj-mp2", sig(-ec_mp2_q * EHKJ_PR, 4))
put("s204-p1-kj-cct", sig(-ec_cc_q * EHKJ_PR, 4))
put("s204-p1-share", f1(ec_mp2_q / ec_cc_q * 100))
put("s204-p1-miss", f1(float(sig(-ec_cc_q * EHKJ_PR, 4)) - float(sig(-ec_mp2_q * EHKJ_PR, 4))))   # 31.9

# P2 errors of the 6-31G* geometries; which to trust
# (values written above as s204-g-hf-6-31gs-*, s204-g-b3lyp-6-31gs-*, s204-g-mp2-6-31gs-*)

# P3 (Math skill) slope of CCSD from cc-pVDZ to cc-pVTZ, and the factor for doubling
t_a, t_b = TM["CCSD"]["cc-pVDZ"], TM["CCSD"]["cc-pVTZ"]
na, nb = NBF["cc-pVDZ"], NBF["cc-pVTZ"]
put("s204-p3-na", str(na))
put("s204-p3-nb", str(nb))
put("s204-p3-ta", str(t_a))
put("s204-p3-tb", str(t_b))
lt = float(f"{math.log(t_b / t_a):.3f}")
ln_ = float(f"{math.log(nb / na):.3f}")
put("s204-p3-lt", f"{lt:.3f}")
put("s204-p3-ln", f"{ln_:.3f}")
p3s = lt / ln_
put("s204-p3-slope", sig(p3s, 2))
put("s204-p3-fac", sig(2 ** float(sig(p3s, 2)), 2))
put("s204-p3-tratio", f"{t_b / t_a:.1f}")
put("s204-p3-nratio", f"{nb / na:.3f}")
# compare with the two-point slope between the two largest bases
assert float(sig(p3s, 2)) < SLOPE["CCSD"]

# P4 scaling MP2/cc-pVTZ harmonics (flag N3: recomputed)
sf_mp2 = VF["MP2/cc-pVTZ"]["scale_factor"]
for i in (1, 2, 3):
    s = sf_mp2 * VF["MP2/cc-pVTZ"][NU[i]]
    put(f"s204-p4-sc{i}", f"{s:.0f}")
    put(f"s204-p4-d{i}", signed(float(f"{s:.0f}") - XF[i]["fundamental"], lambda x: f"{x:.0f}"))

# P5 B3LYP against CCSD(T) total energies in aug-cc-pVQZ
put("s204-p5-b3", f"{-E['B3LYP']['aug-cc-pVQZ']:.6f}")
put("s204-p5-cct", f"{-E['CCSD(T)']['aug-cc-pVQZ']:.6f}")
put("s204-p5-diff", f1((E["CCSD(T)"]["aug-cc-pVQZ"] - E["B3LYP"]["aug-cc-pVQZ"]) * 1000))
p5_eh = float(f"{-E['CCSD(T)']['aug-cc-pVQZ']:.6f}") - float(f"{-E['B3LYP']['aug-cc-pVQZ']:.6f}")
put("s204-p5-diff-eh", f"{-p5_eh:.6f}")                            # 0.108653 (from the printed totals)
assert f1(-p5_eh * 1000) == f1((E["CCSD(T)"]["aug-cc-pVQZ"] - E["B3LYP"]["aug-cc-pVQZ"]) * 1000)
put("s204-p5-diffkj", sig((E["CCSD(T)"]["aug-cc-pVQZ"] - E["B3LYP"]["aug-cc-pVQZ"]) * EHKJ, 3))

# P6 the run (prc-ch20-cor-run): tolerance bands (chosen) around the book's run
put("s204-p6-tol-r", "1")
put("s204-p6-tol-th", "1")
put("s204-p6-tol-nu", "2")
nu_tol = {i: run_nu[i] * 0.02 for i in (1, 2, 3)}
put("s204-p6-nu2-lo", f"{run_nu[2] - nu_tol[2]:.0f}")
put("s204-p6-nu2-hi", f"{run_nu[2] + nu_tol[2]:.0f}")
# scaled from the printed (rounded) run harmonics, 3801, 1639 and 3902 (numbers N2)
for i in (1, 2, 3):
    put(f"s204-p6-sc{i}", f"{sf_b3 * int(f'{run_nu[i]:.0f}'):.0f}")
put("s204-p6-sf", f"{sf_b3:.4f}")

# P7 MP2 atomization enthalpy from the Psi4 energies
for sp_, key in (("H2O", "w"), ("O", "o"), ("H", "h")):
    put(f"s204-p7-{key}", f"{-AE[sp_]['MP2']:.6f}")
sum_pr = float(f"{-AE['O']['MP2']:.6f}") + 2 * float(f"{-AE['H']['MP2']:.6f}")
put("s204-p7-sum", f"{sum_pr:.6f}")
dE_pr = float(f"{-AE['H2O']['MP2']:.6f}") - sum_pr
put("s204-p7-de-eh", f"{dE_pr:.6f}")
p7_de = dE_pr * EHKJ_PR
put("s204-p7-de-kj", f1(p7_de))
assert abs(p7_de - De["MP2"]) < 0.1, (p7_de, De["MP2"])
p7_h = float(f1(p7_de)) - hcorr_pr + atoms_pr
put("s204-p7-dh", f1(p7_h))
put("s204-p7-err", f1(at_h2o - p7_h))

# C1: largest basis under one day on the measured machine, from the two-point slopes
BUDGET = 86400.0                                                   # s, one day (chosen)
put("s204-c1-budget", f"{BUDGET:.0f}")
put("s204-c1-budget-h", "24")
for m in ("HF", "MP2FC", "CCSD(T)"):
    k = m.lower().replace("(t)", "t").replace("mp2fc", "mp2")
    t_big = TM[m]["aug-cc-pVTZ"]
    nmax = n2 * (BUDGET / t_big) ** (1 / SLOPE[m])                 # unrounded chain
    ratio_pr = float(f"{BUDGET / t_big:.1f}")
    root_pr = float(f"{ratio_pr ** (1 / SLOPE[m]):.2f}")
    put(f"s204-c1-{k}-ratio", f"{ratio_pr:.1f}")
    put(f"s204-c1-{k}-root", f"{root_pr:.2f}")
    put(f"s204-c1-{k}-nmax", sig(n2 * root_pr, 2))                 # from the printed inputs
    assert abs(float(sig(n2 * root_pr, 2)) / nmax - 1) < 0.05
# a computer 100 times faster: the same slope, N grows by 100^(1/b)
put("s204-c1-speed", "100")
put("s204-c1-fast-cct", f"{100 ** (1 / SLOPE['CCSD(T)']):.1f}")
put("s204-c1-fast-hf", f"{100 ** (1 / SLOPE['HF']):.1f}")

# C2: accuracy per cost for the geometry (B3LYP/cc-pVTZ against CCSD(T)/cc-pVTZ; methanol cc-pVTZ times)
put("s204-c2-tb3", str(TM["B3LYP"]["cc-pVTZ"]))
put("s204-c2-tcc", str(TM["CCSD(T)"]["cc-pVTZ"]))
put("s204-c2-tmp2", str(TM["MP2FC"]["cc-pVTZ"]))
put("s204-c2-tratio", sig(TM["CCSD(T)"]["cc-pVTZ"] / TM["B3LYP"]["cc-pVTZ"], 2))

# C3: correlation energy against the basis, geometric extrapolation
ecs = {b: -ecorr("CCSD(T)", b) * 1000 for b in ("cc-pVDZ", "cc-pVTZ", "cc-pVQZ")}
pr = {b: float(f1(v)) for b, v in ecs.items()}
for b, k in (("cc-pVDZ", "dz"), ("cc-pVTZ", "tz"), ("cc-pVQZ", "qz")):
    put(f"s204-c3-{k}", f1(ecs[b]))
d1 = pr["cc-pVTZ"] - pr["cc-pVDZ"]
d2 = pr["cc-pVQZ"] - pr["cc-pVTZ"]
put("s204-c3-d1", f1(d1))
put("s204-c3-d2", f1(d2))
# D24 / PC-031 (C20.11): the ratio 19.9/60.1 is carried unrounded (printed with a guard digit)
# and the tail is not rounded before it is added: 9.9 and 304.2, not 9.8 and 304.1
rr = d2 / d1
put("s204-c3-r", f"{rr:.4f}")
rest = d2 * rr / (1 - rr)
put("s204-c3-rest", f1(rest))
lim = pr["cc-pVQZ"] + rest
put("s204-c3-lim", f1(lim))
put("s204-c3-aqz", f1(-ecorr("CCSD(T)", "aug-cc-pVQZ") * 1000))
put("s204-c3-limkj", sig(lim / 1000 * EHKJ_PR, 3))

# history: the year of the Kohn-Sham paper, from the registry entry
ks = DATA["history"]["kohn-sham-1965"]
put("s204-ks-year", re.search(r"\((19\d\d)\)", ks["source"]).group(1))

# ---------------------------------------------------------------------------------------
# Figure 1: methanol timings on log-log axes
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
FIGM = [("HF", "HF", GARNET, "-", "o"), ("B3LYP", "B3LYP", BLUE, (0, (5, 2)), "s"),
        ("MP2FC", "MP2", DGOLD, (0, (6, 2, 1.5, 2)), "^"), ("CCSD(T)", "CCSD(T)", NAVY, (0, (1.2, 1.6)), "D")]
fig, ax = plt.subplots(figsize=(3.25, 2.7))
xs = [NBF[b] for b in TB]
for m, lab, col, ls, mk in FIGM:
    ys = [TM[m][b] for b in TB]
    ax.plot(xs, ys, color=col, ls=ls, lw=1.3, marker=mk, ms=3.8, mfc="white" if mk != "o" else col,
            mec=col, mew=1.0)
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(32, 400)
ax.set_ylim(8, 40000)
ax.set_xticks([40, 60, 100, 200, 400])
ax.set_xticklabels(["40", "60", "100", "200", "400"])
ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
ax.set_yticks([10, 100, 1000, 10000])
ax.set_yticklabels(["10", "100", "1000", "10,000"])
# direct labels at the right end, with the two-point slope; stacked to avoid overlaps
lab_y = {"CCSD(T)": 16073, "MP2FC": 2900, "B3LYP": 1250, "HF": 540}
for m, lab, col, ls, mk in FIGM:
    ax.text(212, lab_y[m], f"{lab}, slope {SLOPE[m]:.1f}", color=col, ha="left", va="center")
ax.set_xlabel("Number of basis functions, $N$")
ax.set_ylabel("Wall-clock time, $t$/s")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch20_04_cost." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch20_04_cost.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    # only the four plotted methods (CCSD is not drawn; build flag B9)
    w.writerow(["Basis set", "Basis functions N"] + [f"t/s {lab}" for lab in ("HF", "B3LYP", "MP2 (frozen core)",
                                                                             "CCSD(T)")])
    for b in TB:
        w.writerow([b, NBF[b]] + [TM[m][b] for m, *_ in FIGM])


def ts(x):
    """A time as the text prints it through siunitx: a thousands comma only from five digits."""
    return f"{x:,}" if x >= 10000 else str(x)

put("s204-fig-alt", (
    "Log–log graph of time against basis size for methanol: HF, B3LYP, MP2, and CCSD(T) "
    "rise as lines, CCSD(T) highest and steepest at the largest bases."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
put("s204-fig-long", (
    f"Both axes are logarithmic. The horizontal axis is the number of basis functions, from {NBF[TB[0]]} to "
    f"{n2}, for six basis sets of methanol; the vertical axis is the measured wall-clock time of one "
    "single-point energy in seconds, from 10 to 10,000 and beyond. "
    f"Hartree–Fock (solid line, circles) rises from {ts(TM['HF'][TB[0]])} s to {ts(TM['HF']['aug-cc-pVTZ'])} s, "
    f"B3LYP (dashed, squares) from {ts(TM['B3LYP'][TB[0]])} s to {ts(TM['B3LYP']['aug-cc-pVTZ'])} s, and MP2 "
    f"(dash-dot, triangles) from {ts(TM['MP2FC'][TB[0]])} s to {ts(TM['MP2FC']['aug-cc-pVTZ'])} s; these three "
    "lines lie close together. CCSD(T) (dotted, diamonds) rises from "
    f"{ts(TM['CCSD(T)'][TB[0]])} s to {ts(TM['CCSD(T)']['aug-cc-pVTZ'])} s, about ten times higher than the "
    "others at the largest basis. The Hartree–Fock, B3LYP, and MP2 lines are bent: they rise gently across the four smallest "
    f"bases and most steeply between {NBF['aug-cc-pVDZ']} and {n1} functions. Between the two largest bases, "
    f"{n1} and {n2} functions, the slopes are {SLOPE['HF']:.1f} for Hartree–Fock, {SLOPE['B3LYP']:.1f} for "
    f"B3LYP, {SLOPE['MP2FC']:.1f} for MP2, and {SLOPE['CCSD(T)']:.1f} for CCSD(T)."))
assert TM["CCSD(T)"]["aug-cc-pVTZ"] / TM["MP2FC"]["aug-cc-pVTZ"] > 9

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
keys = [k for k, _ in val.items]
assert len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1]
val.write()
print("Ecorr aug-QZ %.4f Eh = %.1f kJ/mol; at %.1f; De" % (-ec_aqz, -ec_aqz * EHKJ, at_h2o), De)
print("dHat", dHat, "slopes", SLOPE, "fit", fit_slope("HF"), fit_slope("CCSD(T)"))
print("run", r_run, th_run, run_nu)
