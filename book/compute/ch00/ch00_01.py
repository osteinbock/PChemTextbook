"""Section 0.1 Units, constants and the size of things: every number, the figure, the practice
items, the challenge and their solutions.

Writes compute/out/ch00_01.tex (values for the text, the two tables, the boxes, alt text and long
description, practice items and solutions) and figures/ch00_01_energies.{pdf,svg,csv}.

Registry values used (registry/data.json): the seven SI defining constants (constants.*; exact,
printed with all their digits, never rounded with sig()); the SI prefixes (standards.si_prefixes);
1 kcal = 4.184 kJ (standards.cal_th, exact); 298.15 K (standards.T_conventional); 1 bar
(standards.p_standard); the 2019 SI history (history.si-2019-defining-constants,
kilogram-prototype-1889, kilogram-prototype-drift, kilogram-h-continuity-2019,
mole-1971-definition, meter-1983-definition); the C-C and C-H bond lengths of ethane (CCCBDB,
verified on an archived page, registry flag status line; stored in angstrom, converted here);
the visible range (NASA); femtochemistry statements (Nobel 1999 press release); food energies
(USDA FDC, 21 CFR 101.9); the water-dimer D0; Delta_f H of H(g), O(g), H2O(g); the measured
combustion enthalpy of methane; the molar mass of glucose.

Registry flags (work/ch00/flags_registry.json): N5-N7 concern British spellings in registry text,
which is never copied here; the bond lengths of H2, H2O and benzene are not source-checked and are
not used (only ethane, which is). Years and dates are taken from the registry entries (asserted to
appear in the stored statements), never typed into the text.

Rounding: exact constants and exact conversions keep their digits; measured inputs keep their
stated precision; every printed result is computed from the rounded values printed before it.
Version 2 (D24, formatting.md 7): the sites PC-031 names (the Quick example ratio, P0.3, C0.2(c))
are computed from unrounded values and rounded once, with a guard digit printed where a step needs
it; the rest is unchanged. New in v2: the deci exponent (OS [154]) and the amount concentration
of pure water (OS [156]).
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FixedLocator, NullFormatter, LogLocator  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"

val = Values("ch00_01")
MAT, HIST, STD = DATA["materials"], DATA["history"], DATA["standards"]


def exact(x):
    """An exact constant with all its digits, in siunitx e-notation when it has an exponent."""
    s = repr(x) if isinstance(x, float) else str(x)
    if "e" in s:
        m, e = s.split("e")
        return f"{m}e{int(e)}"
    return s


def mant_exp(x):
    """Mantissa string and exponent of an exact float, all digits kept (6.02214076, 23)."""
    m, e = exact(x).split("e")
    return m, int(e)


def sci(x, n):
    """x to n significant figures as (mantissa string, exponent)."""
    e = math.floor(math.log10(abs(x)))
    m = sig(x / 10 ** e, n)
    if float(m) >= 10:                                  # 9.996 -> 10.0: carry into the exponent
        e += 1
        m = sig(x / 10 ** e, n)
    return m, e


def commas(s):
    """Thousands commas for a plain integer string printed outside siunitx (86400 -> 86,400)."""
    return f"{int(s):,}"


WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
         9: "nine", 10: "ten"}                         # numbers spelled out in prose (style_guide 7)


def word(n):
    """A small whole number as the word the prose prints (style_guide.md section 7)."""
    return WORDS[abs(int(n))]


def stated(entry, text):
    """Assert that a year or date written in the text appears in the registry entry."""
    blob = " ".join(str(entry.get(k, "")) for k in ("statement", "exact_wording", "source", "year"))
    assert text in blob, (text, blob[:200])
    return text


# ---------------------------------------------------------------------------------------
# Constants and standard values
# ---------------------------------------------------------------------------------------
C, H, E, KB, NA = const("c"), const("h"), const("e"), const("k_B"), const("N_A")
DNU, KCD = const("Delta_nu_Cs"), const("K_cd")
R = gas_constant()                                     # J K-1 mol-1, exact (k_B N_A)
T0 = STD["T_conventional"]["value"]                    # 298.15 K
KCAL = STD["cal_th"]["value"]                          # 4.184 (J per cal = kJ per kcal), exact
P_STD = STD["p_standard"]["value"]                     # 1e5 Pa

# Table of the seven defining constants: exact values, all digits (packet section 5)
val.add("s01-c-h", exact(H))
val.add("s01-c-e", exact(E))
val.add("s01-c-kB", exact(KB))
val.add("s01-c-NA", exact(NA))
val.add("s01-c-Kcd", exact(KCD))
val.add("s01-c-dnu-c", f"{DNU:,}")                    # 9,192,631,770 for prose and the table
val.add("s01-c-c-c", f"{C:,}")                        # 299,792,458 (outside siunitx)
na_m, na_e = mant_exp(NA)
val.add("s01-NA-mant", na_m)
val.add("s01-NA-exp", str(na_e))
e_m, e_e = mant_exp(E)
val.add("s01-e-mant", e_m)
val.add("s01-e-exp", str(e_e))

# ---------------------------------------------------------------------------------------
# Powers of ten and the SI prefixes
# ---------------------------------------------------------------------------------------
PFX = {p["name"]: p for p in STD["si_prefixes"]["value"]}
for name in ("tera", "giga", "mega", "kilo", "hecto", "deca", "deci", "centi", "milli", "micro",
             "nano", "pico", "femto"):                 # hecto to deci for the table note (v2, OS [154])
    val.add(f"s01-pfx-{name}", str(PFX[name]["factor_exp"]))
exps = [p["factor_exp"] for p in PFX.values()]
val.add("s01-pfx-min", str(min(exps)))                 # quecto
val.add("s01-pfx-max", str(max(exps)))                 # quetta
assert PFX["quecto"]["factor_exp"] == min(exps) and PFX["quetta"]["factor_exp"] == max(exps)
val.add("s01-pfx-n", str(len(exps)))
step = PFX["giga"]["factor_exp"] - PFX["mega"]["factor_exp"]  # 3
# the caption's claim: from kilo upward and from milli downward neighbors differ by the same step
for side in ([e for e in exps if e >= 3], [e for e in exps if e <= -3]):
    s = sorted(side)
    assert all(b - a == step for a, b in zip(s, s[1:])), s
assert min(e for e in exps if e >= 3) == PFX["kilo"]["factor_exp"]
assert max(e for e in exps if e <= -3) == PFX["milli"]["factor_exp"]
val.add("s01-pfx-step-word", word(step))               # three

# C-C bond of ethane: 1.536 angstrom (1 angstrom = 1e-10 m) -> pm, 4 significant figures
CC = species("C2H6", "bond_length_CC_cccbdb")          # angstrom
CH = species("C2H6", "bond_length_CH_cccbdb")
assert DATA["species"]["C2H6"]["bond_length_CC_cccbdb"]["unit"].startswith("angstrom")
cc_pm = f"{CC * 100:.1f}"                              # 153.6
val.add("s01-cc-pm", cc_pm)
val.add("s01-cc-mant", f"{CC:.3f}")                    # 1.536
val.add("s01-cc-exp", "-10")                           # 1 angstrom = 1e-10 m (definition)
assert abs(float(cc_pm) * 1e-12 - CC * 1e-10) < 1e-16
# the same length written out in full: 0.0000000001536 m (decimal point ten places to the left)
from decimal import Decimal  # noqa: E402
cc_long = f"{Decimal(f'{CC:.3f}').scaleb(-10):f}"
assert abs(float(cc_long) - CC * 1e-10) < 1e-16 and cc_long.startswith("0.000"), cc_long
val.add("s01-cc-long", cc_long)
val.add("s01-cc-exp-word", word(-10))                  # ten
# the shift of the decimal point from 153.6e-12 to 1.536e-10: exponents -12 and +2
val.add("s01-cc-shift-word", word(-10 - PFX["pico"]["factor_exp"]))   # two

VIS = MAT["visible_light"]["wavelength_range_nasa"]["value"]   # [380, 700] nm
val.add("s01-vis-lo", str(VIS[0]))
val.add("s01-vis-hi", str(VIS[1]))
FEM = MAT["femtochemistry"]
VIB = FEM["molecular_vibration_period_nobel1999"]["value"]     # [10, 100] fs
val.add("s01-vib-lo", str(VIB[0]))
val.add("s01-vib-hi", str(VIB[1]))
ICN = FEM["icn_dissociation_time_nobel1999"]["value"]          # 200 fs
val.add("s01-icn-fs", str(ICN))
# distance light travels in 100 fs (the release rounds it to 0.03 mm); c exact, 100 fs: 3 figures
lp_t = 100e-15
lp = C * lp_t                                          # m
val.add("s01-lp-fs", "100")
assert VIB[1] == 100
val.add("s01-lp-um", sig(lp * 1e6, 3))                 # 30.0 um

# Cesium frequency in GHz (exact), the 540 THz of K_cd
val.add("s01-dnu-ghz", f"{DNU / 1e9:.9f}")             # 9.192631770
F_KCD = DATA["constants"]["K_cd"]["frequency_Hz"]      # 540e12 Hz
val.add("s01-kcd-thz", f"{F_KCD / 1e12:.0f}")          # 540
val.add("s01-kcd-exp", "12")
assert PFX["tera"]["factor_exp"] == 12

# Quick example: wavelength of 540 THz light and the number of C-C bond lengths in it
qe_lam = C / F_KCD                                     # m
qe_lam_m, qe_lam_e = sci(qe_lam, 4)                    # 5.552, -7
qe_lam_nm = sig(qe_lam * 1e9, 4)                       # 555.2
val.add("s01-qe-lam-mant", qe_lam_m)
val.add("s01-qe-lam-exp", str(qe_lam_e))
val.add("s01-qe-lam-nm", qe_lam_nm)
# the division shown step by step: mantissas 2.998/540 = 0.005552, exponents 8 - 12 = -4, then
# the decimal point moves three places to the right and the exponent drops by three
c4q = sig(C * 1e-8, 4)                                 # 2.998 (the printed c)
qe_mdiv = float(c4q) / float(f"{F_KCD / 1e12:.0f}")
qe_mdiv_s = sig(qe_mdiv, 4)                            # 0.005552
qe_ediff = math.floor(math.log10(C)) - PFX["tera"]["factor_exp"]   # -4, derived
val.add("s01-qe-mdiv", qe_mdiv_s)
val.add("s01-qe-ediff", str(qe_ediff))
qe_shift = qe_lam_e - qe_ediff                         # -3: three places, exponent drops by three
assert sci(float(qe_mdiv_s) * 10 ** qe_ediff, 4) == (qe_lam_m, qe_lam_e)
val.add("s01-qe-shift-word", word(qe_shift))           # three
# v2 (D24, PC-031): the ratio from the unrounded wavelength and bond length, rounded once; three
# figures, as prose prints (3.61e3; v1 printed 3.615 from the rounded 555.2 nm), and the count in
# words to two figures
qe_ratio = qe_lam * 1e9 / (CC * 100)                   # 555.185.../153.6
assert sig(qe_ratio, 3) == sig(float(qe_lam_nm) / float(cc_pm), 3)   # the printed chain agrees
val.add("s01-qe-ratio-raw", sig(qe_ratio, 3))          # 3.61
val.add("s01-qe-ratio-int", sig(qe_ratio * 1e3, 2))    # 3600
val.add("s01-qe-dexp", str(PFX["nano"]["factor_exp"] - PFX["pico"]["factor_exp"]))   # 3

# Prefix raised with its unit: 1 nm^3 and 1 cm^3
val.add("s01-nm3-exp", str(3 * PFX["nano"]["factor_exp"]))      # -27
val.add("s01-cm3-exp", str(3 * PFX["centi"]["factor_exp"]))      # -6
val.add("s01-L-exp", str(3 * PFX["deci"]["factor_exp"]))         # -3: a liter is a cubic decimeter
assert 3 * PFX["centi"]["factor_exp"] == 3 * PFX["deci"]["factor_exp"] + PFX["milli"]["factor_exp"]

# ---------------------------------------------------------------------------------------
# The 2019 SI: dates and numbers from the history entries
# ---------------------------------------------------------------------------------------
h_si = HIST["si-2019-defining-constants"]
h_kg = HIST["kilogram-prototype-1889"]
h_dr = HIST["kilogram-prototype-drift"]
h_ct = HIST["kilogram-h-continuity-2019"]
h_mo = HIST["mole-1971-definition"]
h_me = HIST["meter-1983-definition"]
val.add("s01-yr-cgpm", stated(h_si, "2018"))
val.add("s01-cgpm-n", stated(h_si, "26"))
val.add("s01-yr-si", stated(h_si, "2019"))
val.add("s01-day-si", stated(h_si, "20"))              # May 20, 2019 ("20 May 2019" in the source)
assert "20 May 2019" in h_si["statement"]
val.add("s01-yr-kg", stated(h_kg, "1889"))
val.add("s01-yr-ver1", stated(h_dr, "1989"))
val.add("s01-yr-ver2", stated(h_dr, "1991"))
val.add("s01-drift-ug", f"{h_dr['value']}")            # 25 (about, median)
val.add("s01-yr-m", stated(h_me, "1983"))
val.add("s01-yr-kr", stated(h_me, "1960"))
val.add("s01-yr-mol", stated(h_mo, "1971"))
ct = h_ct["value"]                                     # 1e-8
val.add("s01-ct-exp", str(round(math.log10(ct))))
assert ct == 10 ** round(math.log10(ct))
mo_rel = h_mo["value"]                                 # 4.5e-10
mo_m, mo_e = sci(mo_rel, 2)
val.add("s01-mol-rel-mant", mo_m)
val.add("s01-mol-rel-exp", str(mo_e))
val.add("s01-mol-kg", stated(h_mo, "0.012"))
val.add("s01-mol-g", "12")                             # 0.012 kg = 12 g
assert abs(0.012 * 1000 - 12) < 1e-12

# ---------------------------------------------------------------------------------------
# Converting units: kcal, a photon per molecule and per mole, the electronvolt
# ---------------------------------------------------------------------------------------
val.add("s01-kcal", f"{KCAL}")                         # 4.184, exact
val.add("s01-k", str(10 ** PFX["kilo"]["factor_exp"]))         # 1000
val.add("s01-k-exp", str(PFX["kilo"]["factor_exp"]))           # 3
# red photon, 700 nm (three figures: trailing zeros count, formatting.md section 7)
lam_red = VIS[1] * 1e-9
e_red = H * C / lam_red                                # J per photon
er_m, er_e = sci(e_red, 3)                             # 2.84, -19
val.add("s01-red-E-mant", er_m)
val.add("s01-red-E-exp", str(er_e))
na4 = sig(float(na_m), 4)                              # 6.022 (four figures for worked steps)
val.add("s01-NA4", na4)
red_mol = float(er_m) * 10 ** er_e * float(na4) * 10 ** na_e   # J/mol, from printed values
rm_m, rm_e = sci(red_mol, 3)                           # 1.71, 5
val.add("s01-red-Em-mant", rm_m)
val.add("s01-red-Em-exp", str(rm_e))
red_kj = sig(red_mol / 1000, 3)                        # 171
val.add("s01-red-kJ", red_kj)
assert red_kj == sig(NA * H * C / lam_red / 1000, 3)   # the same as from the exact constants
# electronvolt: 1 eV = e x 1 V exactly; per mole e N_A (exact) -> 96.485 kJ/mol (5 figures)
ev_kj = E * NA / 1000
val.add("s01-ev-kJ", sig(ev_kj, 5))

# v2 (OS [156]): the amount of substance in a liter of pure water at 298.15 K and 1 bar, the
# route of compute/ch07/ch07_02.py (s72-cw), so that Chapter 0 and Section 7.2 print one number
W_RHO = [r for r in species("H2O", "liquid_density_isotherm_298K") if r["p"] == 1.0][0]["rho"]
W_M = species("H2O", "molar_mass")                     # 18.0153 g/mol
w_cw7 = [r for r in species("H2O", "liquid_states_1bar") if abs(r["T"] - T0) < 1e-9][0]["rho"]
w_rho_mass = W_RHO * W_M / 1000                        # g per mL, 0.99705
w_mL = 1000                                            # mL in one liter (definition)
w_m = w_rho_mass * w_mL                                # g in one liter
w_n = w_m / W_M                                        # mol, equals W_RHO
val.add("s01-w-T", f"{T0:.0f}")                        # 298 K (formatting.md 7: room temperature)
# three figures in prose (formatting.md 7; style flag S4); the molar mass, an input, keeps four, so
# that the printed 997/18.02 gives the printed 55.3
val.add("s01-w-rho", sig(w_rho_mass, 3))               # 0.997 g/mL
val.add("s01-w-mL", f"{w_mL}")
val.add("s01-w-m", sig(w_m, 3))                        # 997 g
val.add("s01-w-M", sig(W_M, 4))                        # 18.02 g/mol
val.add("s01-w-n", sig(w_n, 3))                        # 55.3 mol
val.add("s01-w-c", sig(w_n, 2))                        # about 55 mol/L
assert sig(w_n, 4) == sig(w_cw7, 4)                    # the 55.34 mol/L of Section 7.2 (s72-cw)
assert sig(w_n, 3) == sig(float(sig(w_m, 3)) / float(sig(W_M, 4)), 3)

# In practice: food labels
ban_e = MAT["food_energy"]["banana_raw_energy"]["value"]          # 371 kJ per 100 g
ban_m = MAT["food_energy"]["banana_medium_mass"]["value"]         # 118 g
cb_e = MAT["food_energy"]["cheeseburger_energy"]["value"]         # 296 kcal per 100 g
cb_m = MAT["food_energy"]["cheeseburger_mass"]["value"]           # 165 g
rdi = MAT["food_energy"]["reference_daily_intake_fda"]["value"]   # 2000 kcal per day
val.add("s01-ban-e", f"{ban_e}")
val.add("s01-per-g", "100")                            # the registry unit: per 100 g
assert "100 g" in MAT["food_energy"]["banana_raw_energy"]["unit"]
val.add("s01-ban-m", f"{ban_m}")
ban_kj = sig(ban_e / 100 * ban_m, 3)                   # 438
val.add("s01-ban-kJ", ban_kj)
val.add("s01-ban-MJ", sig(float(ban_kj) / 1000, 3))    # 0.438
val.add("s01-ban-kcal", sig(float(ban_kj) / KCAL, 3))  # 105
val.add("s01-cb-e", f"{cb_e}")
val.add("s01-cb-m", f"{cb_m}")
cb_kcal = sig(cb_e / 100 * cb_m, 3)                    # 488
val.add("s01-cb-kcal", cb_kcal)
cb_kj = float(cb_kcal) * KCAL                          # from the printed 488 kcal
val.add("s01-cb-MJ", sig(cb_kj / 1000, 3))             # 2.04 (488 kcal x 4.184 kJ/kcal x 1 MJ/1e3 kJ)
val.add("s01-rdi", f"{rdi}")
rdi_mj = rdi * KCAL / 1000                             # 8.368 MJ per day (2000 and 4.184 exact)
val.add("s01-rdi-MJ", f"{rdi_mj:.3f}")
day_s = 24 * 60 * 60
val.add("s01-day-s-c", commas(str(day_s)))             # 86,400 in prose
val.add("s01-rdi-W", sig(float(f"{rdi_mj:.3f}") * 1e6 / day_s, 4))   # 96.85 W
val.add("s01-rdi-MJ-exp", str(PFX["mega"]["factor_exp"]))     # 6

# ---------------------------------------------------------------------------------------
# Units in tables and graphs; the misconception
# ---------------------------------------------------------------------------------------
val.add("s01-T0", f"{T0:.2f}")
inv = 1000 / T0
val.add("s01-inv-T", sig(inv, 4))                      # 3.354
p_mc = 2.00                                            # bar, chosen
val.add("s01-mc-p", f"{p_mc:.2f}")
val.add("s01-mc-ln-bar", sig(math.log(p_mc), 3))       # 0.693
val.add("s01-mc-pa-mant", f"{p_mc:.2f}")
pa_exp = round(math.log10(P_STD))                      # 1 bar = 1e5 Pa (exact)
assert P_STD == 10 ** pa_exp
val.add("s01-mc-pa-exp", str(pa_exp))
val.add("s01-mc-ln-pa", sig(math.log(p_mc * P_STD), 3))   # 12.2
val.add("s01-pstd", f"{P_STD / 1e5:.0f}")              # 1 (bar)

# ---------------------------------------------------------------------------------------
# Checking units and energy on the scale of RT
# ---------------------------------------------------------------------------------------
RT = R * T0                                            # J/mol
val.add("s01-R4", sig(R, 4))                           # 8.314
rt_j = sig(float(sig(R, 4)) * T0, 4)                   # 2479, from the printed R and T
assert rt_j == sig(RT, 4)
val.add("s01-RT-J", rt_j)
rt_kj = sig(float(rt_j) / 1000, 4)                     # 2.479
val.add("s01-RT", rt_kj)
RTp = float(rt_kj)                                     # printed RT, used for every ratio
val.add("s01-red-RT", sig(float(red_kj) / RTp, 3))     # 69.0
# RT at a higher temperature, 1000 K (chosen, four figures as an exact round value)
T_HOT = 1000.0
rt_hot = sig(R * T_HOT / 1000, 4)                      # 8.314 kJ/mol
val.add("s01-hot-T", f"{T_HOT:.0f}")
val.add("s01-hot-RT", rt_hot)
val.add("s01-hot-D0-RT", sig(MAT["water_dimer"]["dissociation_energy_D0"]["value"]
                             / float(rt_hot), 3))     # 1.59
val.add("s01-hot-DHH-RT", sig(round(2 * species("H", "dHf_298_g"), 1) / float(rt_hot), 3))  # 52.4
# significant figures shown by scientific notation: one pressure written three ways
val.add("s01-sf-pa-c", commas(f"{p_mc * P_STD:.0f}"))  # 200,000 in prose (outside siunitx)
val.add("s01-sf-m1", f"{p_mc:.0f}")                    # 2
val.add("s01-sf-T", "300")                             # a value with trailing zeros (formatting.md 7)
wrong = float(red_kj) / (float(sig(R, 4)) * T0)
val.add("s01-red-RT-wrong", sig(wrong, 3))             # 0.0690

# Energies for the figure (kJ/mol), each printed as its inputs justify
D0 = MAT["water_dimer"]["dissociation_energy_D0"]["value"]        # 13.2
HfH = species("H", "dHf_298_g")                        # 217.998
HfO = species("O", "dHf_298_g")                        # 249.18
HfW = species("H2O", "dHf_298_g")                      # -241.826
D_HH = round(2 * HfH, 1)                               # 436.0 (to 0.1 kJ/mol, packet section 5)
D_OH = round((2 * HfH + HfO - HfW) / 2, 1)             # 463.5
CH4c = species("CH4", "dHc_298_g_measured")            # -890.7
lam_vio = VIS[0] * 1e-9
vio_kj = sig(NA * H * C / lam_vio / 1000, 3)           # 315
ENERGIES = [                                           # (label for the plot, CSV name, value)
    ("Hydrogen bond, water dimer", "hydrogen bond of the water dimer (D0)", D0),
    (f"Red light, {VIS[1]} nm", f"a mole of photons of red light, {VIS[1]} nm", float(red_kj)),
    (f"Violet light, {VIS[0]} nm", f"a mole of photons of violet light, {VIS[0]} nm", float(vio_kj)),
    ("H–H bond", "H-H bond enthalpy of H2", D_HH),
    ("O–H bond, water (mean)", "mean O-H bond enthalpy of H2O", D_OH),
    ("Combustion of methane", "enthalpy of combustion of methane (magnitude)", -CH4c),
]
assert ENERGIES[1][0].endswith(f"{VIS[1]} nm") and ENERGIES[2][0].endswith(f"{VIS[0]} nm")
val.add("s01-D0", f"{D0}")
val.add("s01-D0-RT", sig(D0 / RTp, 3))                 # 5.32
val.add("s01-vio-kJ", vio_kj)
val.add("s01-vio-RT", sig(float(vio_kj) / RTp, 3))     # 127
val.add("s01-HfH", f"{round(HfH, 1):.1f}")              # 218.0: formation enthalpies print to 0.1 (formatting.md 7)
assert f"{2 * round(HfH, 1):.1f}" == f"{D_HH:.1f}"
val.add("s01-DHH", f"{D_HH:.1f}")
val.add("s01-DHH-RT", sig(D_HH / RTp, 3))              # 176
val.add("s01-DOH", f"{D_OH:.1f}")

# ---------------------------------------------------------------------------------------
# Worked example: violet light and the H-H bond; Your turn: the O-H bond of water
# ---------------------------------------------------------------------------------------
h4 = sig(H * 1e34, 4)                                  # 6.626
c4 = sig(C * 1e-8, 4)                                  # 2.998
val.add("s01-h4", h4)
val.add("s01-c4", c4)
h_e = math.floor(math.log10(H))                        # -34
c_e = math.floor(math.log10(C))                        # 8
val.add("s01-h-exp", str(h_e))
val.add("s01-c-exp", str(c_e))
assert sig(H / 10 ** h_e, 4) == h4 and sig(C / 10 ** c_e, 4) == c4
nahc_prod = sig(float(na4) * float(h4) * float(c4), 4)  # 119.6: mantissas multiplied
nahc_pexp = na_e + h_e + c_e                            # -3: exponents added
val.add("s01-nahc-prod", nahc_prod)
val.add("s01-nahc-pexp", str(nahc_pexp))
nahc = float(na4) * float(h4) * float(c4) * 10 ** nahc_pexp   # J m mol-1, from the printed constants
nahc_p = sig(nahc, 4)                                  # 0.1196
assert nahc_p == sig(float(nahc_prod) * 10 ** nahc_pexp, 4)
val.add("s01-nahc", nahc_p)
assert abs(NA * H * C - nahc) / (NA * H * C) < 1e-3
ex_E = float(nahc_p) / lam_vio                         # J/mol
exE_m, exE_e = sci(ex_E, 3)                            # 3.15, 5
val.add("s01-ex-E-mant", exE_m)
val.add("s01-ex-E-exp", str(exE_e))
ex_kj = sig(ex_E / 1000, 3)                            # 315
assert ex_kj == vio_kj
val.add("s01-ex-nm-exp", str(PFX["nano"]["factor_exp"]))
val.add("s01-ex-frac", sig(100 * float(ex_kj) / D_HH, 3))     # 72.2 (%)
ex_lmax = float(nahc_p) / (D_HH * 1000)                # m
exl_m, exl_e = sci(ex_lmax, 3)                         # 2.74, -7
val.add("s01-ex-lmax-mant", exl_m)
val.add("s01-ex-lmax-exp", str(exl_e))
val.add("s01-ex-lmax-nm", sig(ex_lmax * 1e9, 3))       # 274
val.add("s01-yt-lmax-nm", sig(float(nahc_p) / (D_OH * 1000) * 1e9, 3))   # 258
assert float(sig(ex_lmax * 1e9, 3)) < VIS[0]

# ---------------------------------------------------------------------------------------
# Figure: energies per mole on a logarithmic axis, with RT at 298.15 K
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
XMIN, XMAX = 1, 2000
fig, ax = plt.subplots(figsize=(3.25, 2.35))
ys = list(range(len(ENERGIES)))
ax.axvline(RTp, color=SLATEB, lw=0.8, ls=(0, (1.2, 1.6)), zorder=1)
ax.plot([e[2] for e in ENERGIES], ys, ls="none", marker="o", ms=5, color=GARNET, zorder=3)
for y, (_, _, v) in zip(ys, ENERGIES):
    ax.text(v * 1.18, y, f"{sig(v / RTp, 3)} $RT$",
            color=GARNET, ha="left", va="center", fontsize=7)
ax.text(RTp * 1.12, len(ENERGIES) - 0.45, f"$RT$ at {T0:.2f} K", color=SLATE, ha="left",
        va="center", fontsize=7)
ax.set_xscale("log")
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(-0.6, len(ENERGIES) - 0.2)
ax.xaxis.set_major_locator(FixedLocator([1, 10, 100, 1000]))
ax.set_xticklabels(["1", "10", "100", "1000"])
ax.xaxis.set_minor_locator(LogLocator(base=10, subs=range(2, 10)))
ax.xaxis.set_minor_formatter(NullFormatter())
ax.set_yticks(ys)
ax.set_yticklabels([e[0] for e in ENERGIES])
ax.tick_params(axis="y", length=0)
ax.set_xlabel("Energy per mole, $E$/(kJ mol$^{-1}$)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch00_01_energies." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch00_01_energies.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Process", "Energy per mole/(kJ mol-1)", "Multiple of RT at 298.15 K"])
    PRINTED = [f"{D0}", red_kj, vio_kj, f"{D_HH:.1f}", f"{D_OH:.1f}", f"{-CH4c:.1f}"]
    for (_, name, v), txt in zip(ENERGIES, PRINTED):
        w.writerow([name, txt, sig(v / RTp, 3)])
val.add("s01-fig-alt", (
    "Energies per mole on a logarithmic axis: RT at room temperature lies below a hydrogen bond, "
    "visible photons, covalent bonds, and a combustion."))
assert len(val.items[-1][1]) <= 150, len(val.items[-1][1])
val.add("s01-fig-long", (
    "Six energies, one per row, are marked as dots on a horizontal logarithmic axis of energy per "
    f"mole from {XMIN} to {XMAX} kJ per mole, with labeled ticks at 1, 10, 100, and 1000. A dotted "
    f"vertical line marks RT at {T0:.2f} kelvin, {rt_kj} kJ per mole. Each dot is labeled with its "
    "energy as a multiple of RT. From the bottom row to the top: the hydrogen bond of the water "
    f"dimer, {D0} kJ per mole ({sig(D0 / RTp, 3)} RT); a mole of photons of red light at "
    f"{VIS[1]} nm, {red_kj} kJ per mole ({sig(float(red_kj) / RTp, 3)} RT); a mole of photons of "
    f"violet light at {VIS[0]} nm, {vio_kj} kJ per mole ({sig(float(vio_kj) / RTp, 3)} RT); the "
    f"H–H bond enthalpy, {D_HH:.1f} kJ per mole ({sig(D_HH / RTp, 3)} RT); the mean O–H bond "
    f"enthalpy of water, {D_OH:.1f} kJ per mole ({sig(D_OH / RTp, 3)} RT); and the energy "
    f"released by the combustion of methane, {-CH4c:.1f} kJ per mole ({sig(-CH4c / RTp, 3)} RT)."))

# ---------------------------------------------------------------------------------------
# Practice items and challenge
# ---------------------------------------------------------------------------------------
# P1 scientific notation in SI base units: C-H bond of ethane, ICN breakup, light path in it
p1_pm = f"{CH * 100:.1f}"                              # 109.1
val.add("s01-p1-pm", p1_pm)
val.add("s01-p1-mant", f"{CH:.3f}")                    # 1.091 (x 1e-10 m)
val.add("s01-p1-fs", f"{ICN}")                         # 200
t_icn = ICN * 1e-15
ti_m, ti_e = sci(t_icn, 3)                             # 2.00, -13
val.add("s01-p1-t-mant", ti_m)
val.add("s01-p1-t-exp", str(ti_e))
d_icn = C * float(ti_m) * 10 ** ti_e                   # m
di_m, di_e = sci(d_icn, 3)                             # 6.00, -5  (5.996e-5)
val.add("s01-p1-d-mant", di_m)
val.add("s01-p1-d-exp", str(di_e))
val.add("s01-p1-d-um", sig(d_icn * 1e6, 3))            # 60.0
val.add("s01-p1-c-mant", sig(C / 1e8, 4))              # 2.998 for the solution's step
# P1(d) a prefixed unit raised to a power: a cubic nanocrystal of chosen edge length
p1_edge = 5.00                                         # nm, chosen (three figures)
val.add("s01-p1-edge", f"{p1_edge:.2f}")
p1_v_nm3 = sig(p1_edge ** 3, 3)                        # 125 nm^3
val.add("s01-p1-v-nm3", p1_v_nm3)
nm3_e = 3 * PFX["nano"]["factor_exp"]                  # -27
p1v_m, p1v_e = sci(float(p1_v_nm3) * 10.0 ** nm3_e, 3)  # 1.25, -25
val.add("s01-p1-v-m3-mant", p1v_m)
val.add("s01-p1-v-m3-exp", str(p1v_e))
cm3_e = 3 * PFX["centi"]["factor_exp"]                 # -6
p1c_m, p1c_e = sci(float(p1v_m) * 10.0 ** (p1v_e - cm3_e), 3)   # 1.25, -19
val.add("s01-p1-v-cm3-mant", p1c_m)
val.add("s01-p1-v-cm3-exp", str(p1c_e))
# P2 molecules in a glucose tablet
p2_m = 4.00                                            # g, chosen
M_GLC = species("C6H12O6", "molar_mass")               # 180.1559 g/mol
val.add("s01-p2-m", f"{p2_m:.2f}")
val.add("s01-p2-M", f"{M_GLC}")
p2_n = p2_m / M_GLC
p2n_m, p2n_e = sci(p2_n, 3)                            # 2.22, -2
val.add("s01-p2-n-mant", p2n_m)
val.add("s01-p2-n-exp", str(p2n_e))
p2_N = float(p2n_m) * 10 ** p2n_e * NA
p2N_m, p2N_e = sci(p2_N, 3)                            # 1.34, 22
val.add("s01-p2-N-mant", p2N_m)
val.add("s01-p2-N-exp", str(p2N_e))
val.add("s01-p2-prod", sig(float(p2n_m) * float(na_m), 4))      # 13.37 (mantissa product)
val.add("s01-p2-sumexp", str(p2n_e + na_e))                     # 21
assert sci(p2_n * NA, 3) == (p2N_m, p2N_e)
# P3 a mole of photons of green light, 532 nm, in kJ/mol, multiples of RT and eV
p3_nm = 532                                            # nm, chosen (three figures)
p3_E = float(nahc_p) / (p3_nm * 1e-9)                  # J/mol, from the printed N_A h c
p3_kj = sig(p3_E / 1000, 3)                            # 225
val.add("s01-p3-nm", f"{p3_nm}")
val.add("s01-p3-kJ", p3_kj)
p3e_m, p3e_e = sci(p3_E, 3)
val.add("s01-p3-E-mant", p3e_m)
val.add("s01-p3-E-exp", str(p3e_e))
# v2 (D24, PC-031): ratio and electronvolts from the unrounded energy and RT, rounded once
# (v1 printed 90.8 from the rounded 225 kJ/mol); the solution shows the energy with a fourth figure
p3_E_full = NA * H * C / (p3_nm * 1e-9)                # J/mol
val.add("s01-p3-kJ4", sig(p3_E_full / 1000, 4))        # 224.9
val.add("s01-p3-RT", sig(p3_E_full / RT, 3))           # 90.7
assert sig(p3_E_full / RT, 3) == sig(float(sig(p3_E_full / 1000, 4)) / RTp, 3)
val.add("s01-p3-eV", sig(p3_E_full / 1000 / ev_kj, 3))   # 2.33
assert sig(p3_E_full / 1000 / ev_kj, 3) == sig(float(p3_kj) / float(sig(ev_kj, 5)), 3)
# P4 units in logarithms, a table heading and E/RT
p4_inv = "3.000"                                       # entry in a column headed 1000 K/T
val.add("s01-p4-inv", p4_inv)
val.add("s01-p4-T", sig(1000 / float(p4_inv), 4))      # 333.3 K
p4_E = 25.0                                            # kJ/mol, chosen
val.add("s01-p4-E", f"{p4_E:.1f}")
val.add("s01-p4-wrong", sig(p4_E / (float(sig(R, 4)) * T0), 3))   # 0.0101
val.add("s01-p4-right", sig(p4_E / RTp, 3))            # 10.1
pe_m, pe_e = sci(p4_E * 1000, 3)                       # 2.50e4 J/mol
val.add("s01-p4-EJ-mant", pe_m)
val.add("s01-p4-EJ-exp", str(pe_e))
val.add("s01-p4-RTJ", sig(float(sig(R, 4)) * T0, 4))   # 2479 J/mol from the printed R
# P5 how long the food energy of one medium banana lasts a jogger at a chosen mean power
p5_P = 700.0                                           # W, chosen (three figures)
p5_t = float(ban_kj) * 1000 / p5_P                     # s, from the printed 438 kJ
val.add("s01-p5-P", f"{p5_P:.0f}")
val.add("s01-p5-t", sig(p5_t, 3))                      # 626 s
val.add("s01-p5-min", sig(float(sig(p5_t, 3)) / 60, 3))  # 10.4 min
val.add("s01-min-s", "60")                             # 1 min = 60 s (definition)
p5m, p5e = sci(float(ban_kj) * 1000, 3)
val.add("s01-p5-J-mant", p5m)                          # 4.38
val.add("s01-p5-J-exp", str(p5e))                      # 5
# C2 a day of resting heat output against the reference intake and glucose
c2_P = 80.0                                            # W, chosen
c2_E = c2_P * day_s                                    # J
c2_MJ = sig(c2_E / 1e6, 3)                             # 6.91
val.add("s01-c2-P", f"{c2_P:.1f}")
c2m, c2e = sci(c2_E, 3)
val.add("s01-c2-J-mant", c2m)                          # 6.91
val.add("s01-c2-J-exp", str(c2e))                      # 6
val.add("s01-c2-MJ", c2_MJ)
val.add("s01-c2-kcal-mant", sci(float(c2_MJ) * 1000 / KCAL, 3)[0])   # 1.65 (x 10^3 kcal)
val.add("s01-c2-kcal-exp", str(sci(float(c2_MJ) * 1000 / KCAL, 3)[1]))
val.add("s01-c2-frac", sig(float(c2_MJ) / rdi_mj, 3))  # 0.826
val.add("s01-c2-pct", sig(100 * float(c2_MJ) / rdi_mj, 3))           # 82.6
GLC_C = species("C6H12O6", "dHc_298_s")                # -2805.0 kJ/mol
val.add("s01-c2-dHc", f"{-GLC_C:.1f}")
c2_n = float(c2_MJ) * 1000 / -GLC_C
val.add("s01-c2-n", sig(c2_n, 3))                      # 2.46 mol
c2k_m, c2k_e = sci(float(c2_MJ) * 1000, 3)             # 6.91 x 10^3 kJ (three figures shown)
val.add("s01-c2-kJ-mant", c2k_m)
val.add("s01-c2-kJ-exp", str(c2k_e))
# v2 (D24, PC-031): the mass from the unrounded amount (v1 printed 443 g from the rounded
# 2.46 mol); part (c) shows the energy and the amount with a fourth figure
c2_n_full = c2_E / 1000 / -GLC_C                       # mol
val.add("s01-c2-kJ4-mant", sci(c2_E / 1000, 4)[0])     # 6.912 (x 10^3 kJ)
val.add("s01-c2-n4", sig(c2_n_full, 4))                # 2.464 mol
val.add("s01-c2-m", sig(c2_n_full * M_GLC, 3))         # 444 g
assert sig(c2_n_full * M_GLC, 3) == sig(float(sig(c2_n_full, 4)) * M_GLC, 3)
# C1 the drift of the kilogram copies against the 2019 changeover and a balance
c1_drift = h_dr["value"] * 1e-9                        # kg (25 ug = 25e-9 kg)
c1_rel = c1_drift / 1.0
c1r_m, c1r_e = sci(c1_rel, 2)                          # 2.5, -8
val.add("s01-c1-rel-mant", c1r_m)
val.add("s01-c1-rel-exp", str(c1r_e))
val.add("s01-c1-kg-exp", str(-PFX["kilo"]["factor_exp"]))       # -3 (1 g = 1e-3 kg)
val.add("s01-c1-ratio", sig(c1_rel / ct, 2))           # 2.5
c1_read = 0.1                                          # mg, chosen balance reading
c1_load = 100.0                                        # g, chosen load
val.add("s01-c1-read", f"{c1_read:.1f}")
val.add("s01-c1-load", f"{c1_load:.1f}")
c1_res = c1_read * 1e-3 / c1_load                      # relative resolution
c1res_m, c1res_e = sci(c1_res, 1)
val.add("s01-c1-res-exp", str(c1res_e))                # -6
cg_m, cg_e = sci(c1_read * 1e-3, 1)                    # 0.1 mg = 1e-4 g
assert cg_m == "1"
val.add("s01-c1-g-exp", str(cg_e))                     # -4
val.add("s01-c1-load-exp", str(round(math.log10(c1_load))))     # 2 (100.0 g = 1.000e2 g)
cs_m, cs_e = sci(c1_rel * c1_load, 2)                  # 2.5e-6 g
val.add("s01-c1-shift-g-mant", cs_m)
val.add("s01-c1-shift-g-exp", str(cs_e))
assert c1res_m == "1"
c1_shift = c1_rel * c1_load * 1e6                      # ug on the 100 g load
val.add("s01-c1-shift-ug", sig(c1_shift, 2))           # 2.5
val.add("s01-c1-read-ug", f"{c1_read * 1000:.0f}")     # 100 ug
val.add("s01-c1-factor", sig(c1_read * 1000 / c1_shift, 2))     # 40

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
for key, text in val.items:
    if not key.startswith("s01-fig-"):
        print(key, text)
