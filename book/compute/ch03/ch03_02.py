"""Section 3.2 Standard enthalpies of formation: every number, the figure, the table and the
values drawn into the enthalpy diagram.

Writes compute/out/ch03_02.tex (values for the text, table, boxes, exercises, solutions, alt
text and long descriptions), figures/ch03_02_fuels.{pdf,svg,csv} and
figures/src/ch03_02_values.tex (level positions for the TikZ enthalpy diagram).

Registry values used (registry/data.json): standard enthalpies of formation at 298.15 K
(species.*.dHf_298_g/_l/_s), standard enthalpies of combustion where the source measured those
(ethanol, glucose, sucrose, tristearin), the enthalpy of vaporization of methanol at 298.15 K
(species.CH3OH.saturation_enthalpies), molar masses, the standard pressure and the
thermochemical calorie.

**One precision for the whole section.** The table prints every standard enthalpy of formation
rounded to 0.1 kJ/mol, which no source uncertainty in it undercuts. Every later calculation in
the section (reaction enthalpies, energy per gram, bond enthalpies, exercises) uses these
printed values, so that a student who works from the table gets the book's numbers exactly.
Sums and differences keep one decimal; products and quotients keep the significant figures of
the least precise factor (four for most, three where the text says so).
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
from registry import DATA, ROOT, Values, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, SLATE, SLATEB = "#782F40", "#2C2A29", "#565554"

T_STD = DATA["standards"]["T_conventional"]["value"]  # K, 298.15, the conventional temperature (Section 3.1)
P_STD = DATA["standards"]["p_standard"]["value"]     # Pa, exact
CAL = DATA["standards"]["cal_th"]["value"]           # J, exact


def r1(x):
    """x rounded half-up to one decimal (as a float)."""
    return float(Decimal(repr(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def d1(x):
    """x with one decimal, signed (siunitx prints a true minus sign)."""
    return f"{r1(x):.1f}"


def m1(x):
    """|x| with one decimal (sign written in the TeX source)."""
    return f"{abs(r1(x)):.1f}"


def sig(x, n=3):
    """|x| rounded to n significant figures, plain decimal string."""
    x = abs(x)
    if x == 0:
        return "0"
    d = max(n - 1 - int(math.floor(math.log10(x))), 0)
    return f"{round(x, d):.{d}f}"


def ssig(x, n=3):
    """x rounded to n significant figures, signed."""
    return ("-" if x < 0 else "") + sig(x, n)


def mm(f):
    return species(f, "molar_mass")


val = Values("ch03_02")
val.add("s32-T", f"{T_STD:.2f}")
val.add("s32-p", f"{P_STD / 1e5:.0f}")

# ---------------------------------------------------------------------------------------
# The table: standard enthalpies of formation at 298.15 K, rounded to 0.1 kJ/mol
# ---------------------------------------------------------------------------------------
H2O_L, H2O_G = species("H2O", "dHf_298_l"), species("H2O", "dHf_298_g")
CO2 = species("CO2", "dHf_298_g")
full = {
    "h2ol": H2O_L, "h2og": H2O_G, "co2": CO2, "co": species("CO", "dHf_298_g"),
    "ch4": species("CH4", "dHf_298_g"), "c2h6": species("C2H6", "dHf_298_g"),
    "c3h8": species("C3H8", "dHf_298_g"), "c4h10": species("C4H10", "dHf_298_g"),
    "c8h18": species("C8H18", "dHf_298_l"),
    "c2h4": species("C2H4", "dHf_298_g"), "c2h2": species("C2H2", "dHf_298_g"),
    "c6h6l": species("C6H6", "dHf_298_l"), "c6h6g": species("C6H6", "dHf_298_g"),
    "c6h10": species("C6H10", "dHf_298_g"), "c6h12": species("C6H12", "dHf_298_g"),
    "meohl": species("CH3OH", "dHf_298_l"),
    "nh3": species("NH3", "dHf_298_g"), "no": species("NO", "dHf_298_g"),
    "no2": species("NO2", "dHf_298_g"), "hcl": species("HCl", "dHf_298_g"),
    "H": species("H", "dHf_298_g"), "C": species("C", "dHf_298_g"),
    "N": species("N", "dHf_298_g"), "O": species("O", "dHf_298_g"),
    "Cl": species("Cl", "dHf_298_g"), "OH": species("OH", "dHf_298_g"),
}
# methanol vapor: liquid plus the enthalpy of vaporization at 298.15 K (saturation enthalpies)
row = [r for r in species("CH3OH", "saturation_enthalpies") if abs(r["T"] - T_STD) < 1e-6][0]
dvap_meoh = row["h_vapor"] - row["h_liquid"]
full["meohg"] = full["meohl"] + dvap_meoh
# measured combustion enthalpies -> formation enthalpies (products CO2(g) and H2O(l))
#   CxHyOz + ... -> x CO2 + (y/2) H2O(l):  dHf = x dHf(CO2) + (y/2) dHf(H2O,l) - dcH
full["etoh"] = 2 * CO2 + 3 * H2O_L - species("C2H5OH", "dHc_298_l")
full["gluc"] = 6 * CO2 + 6 * H2O_L - species("C6H12O6", "dHc_298_s")
full["tris"] = 57 * CO2 + 55 * H2O_L - species("C57H110O6", "dHc_298_s")
assert abs(full["etoh"] + 276.91) < 0.01 and abs(full["gluc"] + 1271.04) < 0.01
assert abs(full["tris"] + 2344.02) < 0.01 and abs(full["meohg"] + 202.04) < 0.01

F = {k: r1(v) for k, v in full.items()}             # the printed table: every later number uses it
for k, v in F.items():
    val.add(f"s32-tab-{k}", d1(v))
    val.add(f"s32-f-{k}", m1(v))                      # magnitude, for sums written in the text

# ---------------------------------------------------------------------------------------
# Lead: energy per gram of three fuels (liquid water as product)
# ---------------------------------------------------------------------------------------
# combustion CxHyOz + (x + y/4 - z/2) O2 -> x CO2 + (y/2) H2O
FUELS = [  # key, formula for molar mass, x, y, z, name, label formula (mathtext)
    ("h2", "H2", 0, 2, 0, "hydrogen", "H$_2$"),
    ("ch4", "CH4", 1, 4, 0, "methane", "CH$_4$"),
    ("c3h8", "C3H8", 3, 8, 0, "propane", "C$_3$H$_8$"),
    ("c8h18", "C8H18", 8, 18, 0, "octane", "C$_8$H$_{18}$"),
    ("tris", "C57H110O6", 57, 110, 6, "tristearin (a fat)", "C$_{57}$H$_{110}$O$_6$"),
    ("etoh", "C2H5OH", 2, 6, 1, "ethanol", "C$_2$H$_5$OH"),
    ("meohl", "CH3OH", 1, 4, 1, "methanol", "CH$_3$OH"),
    ("gluc", "C6H12O6", 6, 12, 6, "glucose", "C$_6$H$_{12}$O$_6$"),
]
M_O = mm("O2") / 2


def dcH(key, x, y, water="l"):
    """Standard enthalpy of combustion (kJ/mol) from the printed table, one decimal."""
    fh = F["h2ol"] if water == "l" else F["h2og"]
    return r1(x * F["co2"] + (y / 2) * fh - (F[key] if key != "h2" else 0.0))


# ethanol, glucose and tristearin: their table entries were derived from measured combustion
# enthalpies, so the figure uses those measured values (recomputing from the rounded table moves
# tristearin by 2.2 kJ/mol, outside the measured uncertainty; numbers flag M1)
MEASURED_C = {"etoh": species("C2H5OH", "dHc_298_l"), "gluc": species("C6H12O6", "dHc_298_s"),
              "tris": species("C57H110O6", "dHc_298_s")}
fuel = {}
for key, f, x, y, z, name, lab in FUELS:
    c = MEASURED_C[key] if key in MEASURED_C else dcH(key, x, y)
    fuel[key] = dict(name=name, lab=lab, dcH=c, M=mm(f), perg=-c / mm(f),
                     oxy=100 * z * M_O / mm(f))
    val.add(f"s32-dcH-{key}", d1(c))
    val.add(f"s32-dcHm-{key}", m1(c))
    val.add(f"s32-perg-{key}", sig(-c / mm(f), 3))
    val.add(f"s32-oxy-{key}", f"{100 * z * M_O / mm(f):.0f}")
    val.add(f"s32-M-{key}", f"{mm(f)}")
# the prose mass of a mole of hydrogen, three figures (D24, formatting.md section 7; version 2)
val.add("s32-M-h2-prose", sig(fuel["h2"]["M"], 3))
# the order of the bars must follow the oxygen content among the oxygen-bearing fuels
ox = sorted((v for v in fuel.values() if v["oxy"] > 0), key=lambda v: v["oxy"])
assert all(a["perg"] > b["perg"] for a, b in zip(ox, ox[1:]))
# heat per mole of O2 consumed, carbon fuels of the figure: x + y/4 - z/2 mol O2 per mol fuel
per_o2 = {}
for key, f, x, y, z, name, lab in FUELS:
    if x > 0:
        per_o2[key] = -fuel[key]["dcH"] / (x + y / 4 - z / 2)
for key in ("ch4", "c8h18", "tris", "gluc"):
    val.add(f"s32-o2-{key}", sig(per_o2[key], 3))
val.add("s32-o2-min", sig(min(per_o2.values()), 3))
val.add("s32-o2-max", sig(max(per_o2.values()), 3))
val.add("s32-o2-n", f"{len(per_o2)}")
# acetylene and ethane per mole of O2 (not in the figure; liquid water as product)
for key, x, y in (("c2h2", 2, 2), ("c2h6", 2, 6)):
    c = r1(x * F["co2"] + (y / 2) * F["h2ol"] - F[key])
    val.add(f"s32-o2-{key}", sig(-c / (x + y / 4), 3))
M_O2 = mm("O2")
g_o2 = {k: (x + y / 4 - z / 2) * M_O2 / mm(f) for k, f, x, y, z, n_, l_ in FUELS}
val.add("s32-o2g-gluc", sig(g_o2["gluc"], 3))
val.add("s32-o2g-c8h18", sig(g_o2["c8h18"], 3))
# kilocalories per gram for the food examples
val.add("s32-kcal-gluc", sig(fuel["gluc"]["perg"] * 1000 / CAL / 1000, 3))
val.add("s32-kcal-tris", sig(fuel["tris"]["perg"] * 1000 / CAL / 1000, 3))
val.add("s32-cal", f"{CAL}")
val.add("s32-fat-sugar", f"{fuel['tris']['perg'] / fuel['gluc']['perg']:.1f}")
# lower values (water leaves as vapor): octane and hydrogen
oct_v = dcH("c8h18", 8, 18, "g")
h2_v = dcH("h2", 0, 2, "g")
val.add("s32-dcH-c8h18-v", d1(oct_v))
val.add("s32-perg-c8h18-v", sig(-oct_v / mm("C8H18"), 3))
val.add("s32-perg-h2-v", sig(-h2_v / mm("H2"), 3))
val.add("s32-h2-v-pct", f"{100 * (1 - h2_v / fuel['h2']['dcH']):.0f}")
val.add("s32-oct-v-pct", f"{100 * (1 - oct_v / fuel['c8h18']['dcH']):.0f}")
val.add("s32-dvap-h2o", m1(F["h2og"] - F["h2ol"]))
val.add("s32-oct-nwater", "9")

# ---------------------------------------------------------------------------------------
# Methane combustion: the sum rule, the enthalpy diagram, comparison with measurement
# ---------------------------------------------------------------------------------------
prod_l = r1(F["co2"] + 2 * F["h2ol"])                # CO2(g) + 2 H2O(l) relative to the elements
ch4_c = r1(prod_l - F["ch4"])
assert ch4_c == fuel["ch4"]["dcH"]
meas = species("CH4", "dHc_298_g_measured")
val.add("s32-ch4-prod", d1(prod_l))
val.add("s32-ch4-prod-mag", m1(prod_l))
val.add("s32-ch4-2h2o", m1(2 * F["h2ol"]))
val.add("s32-ch4-meas", d1(meas))
val.add("s32-ch4-diff", m1(ch4_c - meas))
val.add("s32-ch4-diff-pct", sig(100 * abs(ch4_c - meas) / abs(meas), 1))
# (the value from the unrounded registry data was dropped from the text: chapter flag C2)

# TikZ level positions (cm below the elements level), drawn to scale
SCALE = 5.4 / abs(prod_l)                             # cm per kJ/mol: the product level 5.4 cm down
with open(os.path.join(ROOT, "figures", "src", "ch03_02_values.tex"), "w", encoding="utf-8") as fh:
    fh.write("% Generated by compute/ch03/ch03_02.py; do not edit.\n")
    fh.write("\\def\\frmYreac{%.3f}\n" % (F["ch4"] * SCALE))
    fh.write("\\def\\frmYprod{%.3f}\n" % (prod_l * SCALE))
    fh.write("\\def\\frmHreac{%s}\n" % m1(F["ch4"]))
    fh.write("\\def\\frmHprod{%s}\n" % m1(prod_l))
    fh.write("\\def\\frmHc{%s}\n" % m1(ch4_c))
val.add("s32-fig-diag-alt",
        "Enthalpy diagram: burning methane directly and going by way of the elements give the same "
        "enthalpy change.")
val.add("s32-fig-diag-long", (
    "Schematic with the levels drawn to scale on a vertical enthalpy axis. The top level, at zero, "
    "holds the elements in their reference states, graphite, two moles of hydrogen and two moles "
    f"of oxygen. On the left, {m1(F['ch4'])} kJ below it, lies the level of methane gas with two "
    "moles of oxygen. On the right, "
    f"{m1(prod_l)} kJ below the elements, lies the level of carbon dioxide gas with two moles of "
    "liquid water. A short dashed arrow rises from the methane level to the elements, labeled "
    f"plus {m1(F['ch4'])} kJ per mole. A dashed arrow falls from the "
    "elements to the products, labeled with the enthalpy of formation of carbon dioxide plus "
    f"twice that of liquid water, minus {m1(prod_l)} kJ per mole. A solid arrow leads directly from the "
    f"methane level down to the products, labeled with the combustion enthalpy, minus {m1(ch4_c)} kJ "
    "per mole."))

# ---------------------------------------------------------------------------------------
# Worked example: methanol from synthesis gas, CO + 2 H2 -> CH3OH(g), heat per metric ton
# ---------------------------------------------------------------------------------------
ex_dH = r1(F["meohg"] - F["co"])
ex_n = 1e6 / mm("CH3OH")                              # mol in one metric ton (10^6 g)
ex_q = ex_dH * ex_n                                   # kJ per metric ton (negative: released)
val.add("s32-ex-dvap", f"{dvap_meoh:.1f}")
val.add("s32-ex-dH", d1(ex_dH))
val.add("s32-ex-dHmag", m1(ex_dH))
val.add("s32-ton", "1e6")                             # g in one metric ton (exact)
val.add("s32-round", "0.1")                           # kJ/mol, the rounding of the table
val.add("s32-ex-n", sig(ex_n / 1e4, 4) + "e4")        # mol, siunitx prints 3.121 x 10^4
val.add("s32-ex-q", sig(ex_q / 1e6, 3))               # GJ, magnitude
val.add("s32-ex-perg", sig(-ex_dH / mm("CH3OH"), 3))  # kJ per gram
plant_t_per_day = 1000
day_s = 86400
plant_q = abs(ex_q) * plant_t_per_day / 1e6           # GJ per day
plant_P = plant_q * 1e9 / day_s / 1e6                 # MW
val.add("s32-ex-plant", f"{plant_t_per_day}")         # 1000, ungrouped below 10,000 (D25)
val.add("s32-ex-day", f"{day_s}")
val.add("s32-ex-qday", sig(plant_q / 1e3, 3) + "e3")  # GJ per day
val.add("s32-ex-P", sig(plant_P, 3))
# unit steps shown in the text (pedagogy flag P9): kJ per metric ton, J per day, J per second
val.add("s32-ex-qkJ", sig(ex_q / 1e6, 4) + "e6")      # kJ, magnitude
val.add("s32-ex-qdayJ", sig(plant_q / 1e3, 3) + "e12")  # J per day
val.add("s32-ex-Pw", sig(plant_P / 10, 3) + "e7")     # J s-1
assert 1 <= plant_P / 10 < 10
# Your turn: CO2 + 3 H2 -> CH3OH(g) + H2O(g)
yt_dH = r1(F["meohg"] + F["h2og"] - F["co2"])
val.add("s32-yt-dH", d1(yt_dH))
val.add("s32-yt-q", sig(yt_dH * ex_n / 1e6, 3))

# ---------------------------------------------------------------------------------------
# Bond enthalpies from atomization enthalpies (all from the printed table)
# ---------------------------------------------------------------------------------------
H, C, N, O, Cl, OHr = F["H"], F["C"], F["N"], F["O"], F["Cl"], F["OH"]
b_HH, b_OO, b_ClCl = r1(2 * H), r1(2 * O), r1(2 * Cl)
oh1 = r1(OHr + H - F["h2og"])                         # H2O -> OH + H
oh2 = r1(O + H - OHr)                                 # OH -> O + H
at = {
    "h2o": r1(O + 2 * H - F["h2og"]), "ch4": r1(C + 4 * H - F["ch4"]),
    "c2h6": r1(2 * C + 6 * H - F["c2h6"]), "c3h8": r1(3 * C + 8 * H - F["c3h8"]),
    "c4h10": r1(4 * C + 10 * H - F["c4h10"]), "c2h4": r1(2 * C + 4 * H - F["c2h4"]),
    "co2": r1(C + 2 * O - F["co2"]), "nh3": r1(N + 3 * H - F["nh3"]),
    "hcl": r1(H + Cl - F["hcl"]), "c6h6": r1(6 * C + 6 * H - F["c6h6g"]),
    "o2": b_OO,
}
assert abs(oh1 + oh2 - at["h2o"]) < 0.051
b_OH = at["h2o"] / 2
b_CH_me = at["ch4"] / 4
inc = r1(at["c3h8"] - at["c2h6"])                     # CH2 increment: 2 C-H + 1 C-C
inc2 = r1(at["c4h10"] - at["c3h8"])
assert abs(inc - inc2) < 0.15, (inc, inc2)
b_CH = (at["c2h6"] - inc) / 4                         # ethane 6 C-H + C-C minus the increment
b_CC = inc - 2 * b_CH
b_CdC = at["c2h4"] - 4 * b_CH
b_CdO = at["co2"] / 2
b_NH = at["nh3"] / 3
for k, v in (("HH", b_HH), ("OO", b_OO), ("ClCl", b_ClCl), ("oh1", oh1), ("oh2", oh2),
             ("OH", b_OH), ("CHme", b_CH_me), ("CH", b_CH), ("CC", b_CC), ("CdC", b_CdC),
             ("CdO", b_CdO), ("NH", b_NH)):
    val.add(f"s32-b-{k}", m1(v))
for k, v in at.items():
    val.add(f"s32-at-{k}", m1(v))
val.add("s32-inc", m1(inc))
val.add("s32-inc2", m1(inc2))
val.add("s32-4CH", m1(at["c2h6"] - inc))
val.add("s32-2CH", m1(2 * r1(b_CH)))
val.add("s32-2CC", m1(2 * r1(b_CC)))
val.add("s32-pi", m1(r1(b_CdC) - r1(b_CC)))
val.add("s32-oh-split", m1(oh1 - oh2))
val.add("s32-ch-spread", m1(b_CH_me - b_CH))
# butane from the alkane bond enthalpies (10 C-H + 3 C-C) against its atomization enthalpy
bu_est = r1(10 * b_CH + 3 * b_CC)
assert abs(bu_est - at["c4h10"]) < 0.051, (bu_est, at["c4h10"])   # equal at the printed digit
val.add("s32-bu-est", m1(bu_est))

# Misconception: methane burned to water vapor, all bonds broken, then all formed
broken = r1(at["ch4"] + 2 * at["o2"])
formed = r1(at["co2"] + 2 * at["h2o"])
net_v = r1(broken - formed)
table_v = r1(F["co2"] + 2 * F["h2og"] - F["ch4"])
assert abs(net_v - table_v) < 0.051, (net_v, table_v)
val.add("s32-mc-broken", m1(broken))
val.add("s32-mc-formed", m1(formed))
val.add("s32-mc-net", m1(table_v))
val.add("s32-mc-2o2", m1(2 * at["o2"]))
val.add("s32-mc-2h2o", m1(2 * at["h2o"]))

# Quick example: cyclohexene + H2 -> cyclohexane (gas), bond estimate against the table
qe_est = r1(r1(b_CdC) + b_HH - r1(b_CC) - 2 * r1(b_CH))
qe_tab = r1(F["c6h12"] - F["c6h10"])
qe_err = qe_est - qe_tab
val.add("s32-qe-est", d1(qe_est))
val.add("s32-qe-tab", d1(qe_tab))
val.add("s32-qe-diff", m1(qe_err))
val.add("s32-qe-pct", f"{100 * abs(qe_err / qe_tab):.0f}")

# Benzene: hydrogenation compared with three isolated double bonds
bz_h = r1(F["c6h12"] - F["c6h6g"])
bz_3 = r1(3 * qe_tab)
val.add("s32-bz-h", d1(bz_h))
val.add("s32-bz-3", d1(bz_3))
val.add("s32-bz-diff", m1(bz_h - bz_3))
# liquid correction for the methane estimate: 2 H2O condense
val.add("s32-liq-2", m1(2 * (F["h2og"] - F["h2ol"])))
# methane burned to liquid water, estimated with the transferable (alkane) C-H value
liq_gas = r1(4 * r1(b_CH) + 2 * b_OO - 2 * r1(b_CdO) - 4 * r1(b_OH))
liq_est = r1(liq_gas - 2 * (F["h2og"] - F["h2ol"]))
val.add("s32-liq-gas", d1(liq_gas))
val.add("s32-liq-est", d1(liq_est))
val.add("s32-liq-err", m1(liq_est - fuel["ch4"]["dcH"]))
val.add("s32-liq-pct", sig(100 * abs((liq_est - fuel["ch4"]["dcH"]) / fuel["ch4"]["dcH"]), 2))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 nitric oxide: N2 + O2 -> 2 NO
val.add("s32-e1-dH", m1(2 * F["no"]))
# E2 2 NO + O2 -> 2 NO2
e2 = r1(2 * F["no2"] - 2 * F["no"])
val.add("s32-e2-dH", d1(e2))
val.add("s32-e2-2no2", m1(2 * F["no2"]))
val.add("s32-e2-2no", m1(2 * F["no"]))
# E3 sucrose: dfH from the measured combustion enthalpy (C12H22O11 + 12 O2 -> 12 CO2 + 11 H2O(l))
suc_c = species("C12H22O11", "dHc_298_s")
e3_12 = r1(12 * F["co2"])
e3_11 = r1(11 * F["h2ol"])
e3 = r1(e3_12 + e3_11 - suc_c)
val.add("s32-e3-dcH", d1(suc_c))
val.add("s32-e3-dcHm", m1(suc_c))
val.add("s32-e3-12co2", m1(e3_12))
val.add("s32-e3-11h2o", m1(e3_11))
val.add("s32-e3-dfH", d1(e3))
# E4 sucrose per gram
suc_M = mm("C12H22O11")
val.add("s32-e4-M", f"{suc_M}")
val.add("s32-e4-perg", sig(-suc_c / suc_M, 4))
val.add("s32-e4-kcal", sig(-suc_c / suc_M / (CAL), 3))
# E5 chlorine and hydrogen chloride
e5_est = r1(b_HH + b_ClCl - 2 * at["hcl"])
assert abs(e5_est - 2 * F["hcl"]) < 0.051
val.add("s32-e5-HCl", m1(at["hcl"]))
val.add("s32-e5-2HCl", m1(2 * at["hcl"]))
val.add("s32-e5-est", d1(e5_est))
val.add("s32-e5-tab", d1(2 * F["hcl"]))
# E6 mean N-H bond enthalpy of ammonia
val.add("s32-e6-3H", m1(3 * H))
# E7 propane grill, 1.00 kg burned, water leaves as vapor
e7_c = dcH("c3h8", 3, 8, "g")
e7_kg = 1.00
e7_n = e7_kg * 1000.0 / mm("C3H8")
val.add("s32-e7-kg", f"{e7_kg:.2f}")
val.add("s32-e7-dcH", d1(e7_c))
val.add("s32-e7-3co2", m1(3 * F["co2"]))
val.add("s32-e7-4h2o", m1(4 * F["h2og"]))
val.add("s32-e7-n", sig(e7_n, 4))
val.add("s32-e7-q", sig(-e7_c * e7_n / 1e3, 3))    # MJ
val.add("s32-e7-qkJ", sig(-e7_c * e7_n / 1e4, 3) + "e4")   # kJ, the unit step to MJ
assert 1 <= -e7_c * e7_n / 1e4 < 10
# E8 ammonia burned to nitric oxide (first step of nitric acid manufacture), heat per metric ton
#   4 NH3(g) + 5 O2(g) -> 4 NO(g) + 6 H2O(g)
e8 = r1(4 * F["no"] + 6 * F["h2og"] - 4 * F["nh3"])
e8_n = 1e6 / mm("NH3")                                # mol NH3 in one metric ton
e8_q = -e8 / 4 * e8_n                                 # kJ released (one mole of reaction burns 4 NH3)
val.add("s32-e8-4no", m1(4 * F["no"]))
val.add("s32-e8-6h2o", m1(6 * F["h2og"]))
val.add("s32-e8-4nh3", m1(4 * F["nh3"]))
val.add("s32-e8-dH", d1(e8))
val.add("s32-e8-per", m1(e8 / 4))                    # kJ per mole of NH3
val.add("s32-e8-M", f"{mm('NH3')}")
val.add("s32-e8-n", sig(e8_n / 1e4, 4) + "e4")
val.add("s32-e8-qkJ", sig(e8_q / 1e7, 3) + "e7")
assert 1 <= e8_q / 1e7 < 10
val.add("s32-e8-q", sig(e8_q / 1e6, 3))               # GJ
# P1 carbon dioxide released per megajoule
M_CO2 = mm("CO2")
val.add("s32-p1-MCO2", f"{M_CO2}")
for key, ncarb in (("ch4", 1), ("c8h18", 8), ("meohl", 1)):
    gpmj = ncarb * M_CO2 / (-fuel[key]["dcH"]) * 1e3       # g CO2 per MJ
    val.add(f"s32-p1-{key}", sig(gpmj, 3))
    val.add(f"s32-p1-n-{key}", str(ncarb))
val.add("s32-p1-8co2", m1(8 * F["co2"]))
val.add("s32-p1-9h2o", m1(9 * F["h2ol"]))
val.add("s32-p1-2h2o", m1(2 * F["h2ol"]))
val.add("s32-p1-ratio", f"{(8 * M_CO2 / -fuel['c8h18']['dcH']) / (M_CO2 / -fuel['ch4']['dcH']):.2f}")
# P2 benzene: Kekule bond estimate of the atomization enthalpy against the table
kek = 3 * r1(b_CC) + 3 * r1(b_CdC) + 6 * r1(b_CH)
val.add("s32-p2-3CC", m1(3 * r1(b_CC)))
val.add("s32-p2-3CdC", m1(3 * r1(b_CdC)))
val.add("s32-p2-6CH", m1(6 * r1(b_CH)))
val.add("s32-p2-kek", m1(kek))
val.add("s32-p2-6C", m1(6 * C))
val.add("s32-p2-6H", m1(6 * H))
val.add("s32-p2-diff", m1(at["c6h6"] - kek))
val.add("s32-p2-est-dfH", d1(6 * C + 6 * H - kek))
val.add("s32-p2-6C6H", m1(6 * C + 6 * H))
val.add("s32-p2-gap", m1((at["c6h6"] - kek) - abs(bz_h - bz_3)))   # atomization route minus hydrogenation route
val.add("s32-p2-3qe", m1(3 * qe_err))                               # three times the quick-example error
val.add("s32-e7-g", "1.00e3")
val.add("s32-f-e7", m1(e7_c))
for key in ("ch4", "c8h18", "meohl"):
    val.add(f"s32-p1-mj-{key}", f"{-fuel[key]['dcH'] / 1000:.4f}")   # MJ per mole
val.add("s32-p1-dcH-meoh", d1(fuel["meohl"]["dcH"]))

# ---------------------------------------------------------------------------------------
# Figure: energy released per gram, fuels and foods (liquid water as product)
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
order = sorted(fuel, key=lambda k: fuel[k]["perg"])          # smallest at the bottom
XMAX = 160
fig, ax = plt.subplots(figsize=(3.25, 2.55))
ys = range(len(order))
ax.barh(list(ys), [fuel[k]["perg"] for k in order], height=0.62, color=GARNET)
labels = []
for y, k in zip(ys, order):
    v = fuel[k]
    ax.text(v["perg"] + 2, y, sig(v["perg"], 3), va="center", ha="left", fontsize=8)
    labels.append(f"{v['name']}, {v['oxy']:.0f}% O")
ax.set_yticks(list(ys))
ax.set_yticklabels(labels)
ax.tick_params(axis="y", length=0)
ax.set_xlim(0, XMAX)
# the standard-state mark as a literal degree sign in Arial (mathtext's \circ falls back to cmsy10
# and reads as a plus-minus sign; build flag B1); minus and Delta as Unicode text in Arial
ax.set_xlabel("Energy released per gram, (−Δ$_\\mathrm{c}$$H$°/$M$)/(kJ g$^{-1}$)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch03_02_fuels." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch03_02_fuels.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Fuel or food", "Oxygen mass fraction/percent",
                "Standard enthalpy of combustion/(kJ mol-1)", "Molar mass/(g mol-1)",
                "Energy released per gram/(kJ g-1)"])
    for k in reversed(order):
        v = fuel[k]
        w.writerow([v["name"], f"{v['oxy']:.0f}", f"{v['dcH']:.1f}", f"{v['M']}",
                    sig(v["perg"], 3)])
top = [fuel[k] for k in reversed(order)]
val.add("s32-fig-fuels-alt", (
    "Bar chart of energy released per gram on burning: hydrogen leads by far, and fuels that "
    "already contain more oxygen release less."))
val.add("s32-fig-fuels-long", (
    f"Horizontal bars, one per substance, on an axis of energy released per gram from 0 to {XMAX} "
    "kJ per gram, sorted from largest at the top to smallest at the bottom. Each label gives the "
    "mass fraction of oxygen in the substance. " + " ".join(
        f"{v['name'].capitalize()}, {v['oxy']:.0f} percent oxygen, {sig(v['perg'], 3)}."
        for v in top) + " The four substances without oxygen release the most per gram, and among "
    "the others the energy per gram falls as the oxygen fraction rises."))

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("table:", {k: F[k] for k in ("meohg", "etoh", "gluc", "tris")})
print("fuels kJ/g:", {k: round(v["perg"], 2) for k, v in fuel.items()},
      "O%:", {k: round(v["oxy"], 1) for k, v in fuel.items()})
print("CH4 comb %.1f meas %.1f; methanol dH %.1f, q %.3e kJ/t, plant %.1f MW; yt %.1f"
      % (ch4_c, meas, ex_dH, ex_q, plant_P, yt_dH))
print("bonds HH %.1f OO %.1f OH1 %.1f OH2 %.1f OH %.2f CHme %.2f CH %.2f CC %.2f C=C %.2f C=O %.2f NH %.2f"
      % (b_HH, b_OO, oh1, oh2, b_OH, b_CH_me, b_CH, b_CC, b_CdC, b_CdO, b_NH))
print("inc %.1f %.1f; misconception %.1f %.1f %.1f; quick est %.1f tab %.1f; benzene %.1f vs %.1f"
      % (inc, inc2, broken, formed, table_v, qe_est, qe_tab, bz_h, bz_3))
print("E3 %.1f E7 %.1f P2 kek %.1f at %.1f" % (e3, e7_c, kek, at["c6h6"]))
