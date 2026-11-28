"""Section 5.1 Helmholtz and Gibbs energies: every number, the table, the figure and the
exercises.

Writes compute/out/ch05_01.tex (values for the text, tables, boxes, exercises, solutions, alt
text and long description) and figures/ch05_01_lime.{pdf,svg,csv}.

Registry values used (registry/data.json): standard enthalpies of formation (dHf_298_<phase>)
and standard molar entropies (S_298_<phase>) at 298.15 K of the compounds and of the elements in
their reference states (CODATA Key Values, NIST-JANAF, USGS Bulletin 2131 for calcite, lime,
diamond and the oxides), the measured enthalpy of combustion and the entropy of alpha-D-glucose,
the saturation row of water at 1 atm (normal boiling point), molar masses, the standard pressure,
the conventional temperature, g_n and the gas constant (k_B N_A).

**Standard Gibbs energies of formation are not stored in the registry** (registry convention,
work/ch05/registry_values.md): they are derived here as
    dfG = dfH - T [S(compound) - sum of nu S(elements)],   T = 298.15 K,
and checked against the JANAF values quoted in the registry notes (asserts below).

**One precision for the whole section, as in Section 3.2.** Table 5.1 prints every dfH and
dfG rounded to 0.1 kJ/mol (registry flag N3: a derived dfG keeps the decimals of its dfH input;
no input here has fewer than one decimal). Every later calculation uses the printed values, so
a student working from the table gets the book's numbers exactly. Reaction entropies are sums
of registry entropies, rounded to 0.1 J/(K mol). Products and quotients keep four significant
figures unless noted.
Input conditions (amounts, temperatures, masses) are chosen here, once, and reach the text
through \\val like every computed result.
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
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, SLATE, SLATEB = "#782F40", "#2E6DA4", "#946A00", "#2C2A29", "#565554"

R = gas_constant()                                    # J K-1 mol-1
T0 = DATA["standards"]["T_conventional"]["value"]     # 298.15 K
P_STD = DATA["standards"]["p_standard"]["value"]      # Pa
G_N = DATA["standards"]["g_n"]["value"]               # m s-2
ATM = DATA["standards"]["atm"]["value"]               # Pa


def r1(x):
    """x rounded half-up to one decimal (float)."""
    return float(Decimal(repr(float(x))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def d1(x):
    """x with one decimal, signed."""
    return f"{r1(x):.1f}"


def m1(x):
    """|x| with one decimal (sign written in the TeX source)."""
    return f"{abs(r1(x)):.1f}"


def mag(s):
    """Strip a leading minus sign from a formatted number."""
    return s.lstrip("-")


def words(s):
    """A formatted number for literal text (alt text, long description): 'minus' for a sign."""
    return "minus " + s[1:] if s.startswith("-") else s


def sci(x, n):
    """x to n significant figures in siunitx e-notation (1.790e5), so trailing zeros are honest."""
    e = math.floor(math.log10(abs(x)))
    return f"{sig(x / 10 ** e, n)}e{e}"


def sdec(name, prop):
    """A registry entropy with the source's decimals: JSON drops trailing zeros (28.30 -> 28.3),
    so the decimals of the stated uncertainty restore them (numbers flag N6). Fe2O3 has no
    uncertainty in the registry; the JANAF table prints three decimals."""
    e = species_entry(name, prop)
    v = e["value"]
    dv = len(repr(float(v)).split(".")[1].rstrip("0")) if "." in repr(float(v)) else 0
    u = e.get("uncertainty", "")
    du = len(u.split(".")[1].strip()) if "." in u else 0
    if name == "Fe2O3" and not u:
        du = 3                                        # JANAF table entry, printed to 0.001
    return f"{v:.{max(dv, du)}f}"


def species_entry(name, prop):
    """The whole registry entry (value, unit, uncertainty)."""
    return DATA["species"][name][prop]


val = Values("ch05_01")
val.add("s51-T", f"{T0:.2f}")
val.add("s51-p", f"{P_STD / 1e5:.0f}")
val.add("s51-round", "0.1")

# ---------------------------------------------------------------------------------------
# Standard Gibbs energies of formation, derived from dfH and S (registry convention)
# ---------------------------------------------------------------------------------------
S_EL = {"C": species("C", "S_298_s"), "H2": species("H2", "S_298_g"),
        "O2": species("O2", "S_298_g"), "N2": species("N2", "S_298_g"),
        "Ca": species("Ca", "S_298_s"), "Fe": species("Fe", "S_298_s"),
        "Al": species("Al", "S_298_s")}
# key: (registry name, dfH property, S property, elements {element: nu}, table label)
COMP = {
    "h2ol": ("H2O", "dHf_298_l", "S_298_l", {"H2": 1, "O2": 0.5}),
    "h2og": ("H2O", "dHf_298_g", "S_298_g", {"H2": 1, "O2": 0.5}),
    "co2": ("CO2", "dHf_298_g", "S_298_g", {"C": 1, "O2": 1}),
    "co": ("CO", "dHf_298_g", "S_298_g", {"C": 1, "O2": 0.5}),
    "ch4": ("CH4", "dHf_298_g", "S_298_g", {"C": 1, "H2": 2}),
    "nh3": ("NH3", "dHf_298_g", "S_298_g", {"N2": 0.5, "H2": 1.5}),
    "no": ("NO", "dHf_298_g", "S_298_g", {"N2": 0.5, "O2": 0.5}),
    "c2h2": ("C2H2", "dHf_298_g", "S_298_g", {"C": 2, "H2": 1}),
    "c6h6": ("C6H6", "dHf_298_l", "S_298_l", {"C": 6, "H2": 3}),
    "dia": ("C", "dHf_298_s_diamond", "S_298_s_diamond", {"C": 1}),
    "meoh": ("CH3OH", "dHf_298_l", "S_298_l", {"C": 1, "H2": 2, "O2": 0.5}),
    "caco3": ("CaCO3", "dHf_298_s", "S_298_s", {"Ca": 1, "C": 1, "O2": 1.5}),
    "cao": ("CaO", "dHf_298_s", "S_298_s", {"Ca": 1, "O2": 0.5}),
    "h2o2": ("H2O2", "dHf_298_g", "S_298_g", {"H2": 1, "O2": 1}),
    "o3": ("O3", "dHf_298_g", "S_298_g", {"O2": 1.5}),
    "no2": ("NO2", "dHf_298_g", "S_298_g", {"N2": 0.5, "O2": 1}),
    "n2o4": ("N2O4", "dHf_298_g", "S_298_g", {"N2": 1, "O2": 2}),
    "fe2o3": ("Fe2O3", "dHf_298_s", "S_298_s", {"Fe": 2, "O2": 1.5}),
    "al2o3": ("Al2O3", "dHf_298_s", "S_298_s", {"Al": 2, "O2": 1.5}),
}
Hf, Sm, Gf_full = {}, {}, {}
for k, (name, ph, ps, el) in COMP.items():
    Hf[k] = species(name, ph)
    Sm[k] = species(name, ps)
    dS = Sm[k] - sum(nu * S_EL[e] for e, nu in el.items())
    Gf_full[k] = Hf[k] - T0 * dS / 1000.0
# checks against JANAF's tabulated dfG at 298.15 K (work/ch05/registry_values.md; NO, O3, H2O2,
# NO2 and N2O4 from JANAF tables N-005, O-056, H-070, N-007, N-032, numbers flag N7). Calcite, CaO,
# benzene(l) and methanol(l) are derived only: the registry holds no tabulated dfG for them.
for k, janaf in (("h2ol", -237.141), ("h2og", -228.582), ("co2", -394.389), ("co", -137.163),
                 ("ch4", -50.768), ("c2h2", 209.200), ("no", 86.600), ("o3", 163.184),
                 ("h2o2", -105.445), ("no2", 51.258), ("n2o4", 97.787)):
    assert abs(Gf_full[k] - janaf) < 0.05, (k, Gf_full[k], janaf)
assert abs(Gf_full["nh3"] + 16.367) < 0.05            # CODATA dfH vs JANAF: 0.040 apart
assert abs(Gf_full["dia"] - 2.9) < 0.05               # USGS tabulates 2.9 +- 0.1 (flag N4)

H = {k: r1(v) for k, v in Hf.items()}                 # printed dfH, 0.1 kJ/mol
G = {k: r1(v) for k, v in Gf_full.items()}            # printed dfG, 0.1 kJ/mol
TABLE = ("h2ol", "h2og", "co2", "co", "ch4", "nh3", "caco3", "cao", "no", "o3", "c2h2", "c6h6",
         "dia")
for k in COMP:
    val.add(f"s51-tab-{k}-H", d1(H[k]))
    val.add(f"s51-tab-{k}-G", d1(G[k]))
    val.add(f"s51-f-{k}-H", m1(H[k]))
    val.add(f"s51-f-{k}-G", m1(G[k]))
for k, (name, ph, ps, el) in COMP.items():
    val.add(f"s51-S-{k}", sdec(name, ps))
EL_PROP = {"C": ("C", "S_298_s"), "H2": ("H2", "S_298_g"), "O2": ("O2", "S_298_g"),
           "N2": ("N2", "S_298_g"), "Ca": ("Ca", "S_298_s"), "Fe": ("Fe", "S_298_s"),
           "Al": ("Al", "S_298_s")}
for e, (name, ps) in EL_PROP.items():
    val.add(f"s51-S-{e}", sdec(name, ps))
val.add("s51-tab-n", str(len(TABLE)))
n_pos = sum(1 for k in TABLE if G[k] > 0)
val.add("s51-tab-npos", str(n_pos))


def rxn(nu):
    """Reaction quantities from the printed table: dH, dG (kJ/mol), dS (J/K/mol, 0.1)."""
    dH = r1(sum(n * H.get(k, 0.0) for k, n in nu.items() if k not in S_EL))
    dG = r1(sum(n * G.get(k, 0.0) for k, n in nu.items() if k not in S_EL))
    dS = r1(sum(n * (Sm[k] if k in Sm else S_EL[k]) for k, n in nu.items()))
    return dH, dG, dS


# ---------------------------------------------------------------------------------------
# Lead and In practice: the hydrogen fuel cell, H2 + 1/2 O2 -> H2O(l)
# ---------------------------------------------------------------------------------------
fc_H, fc_G, fc_S = rxn({"H2": -1, "O2": -0.5, "h2ol": 1})
assert fc_H == H["h2ol"] and fc_G == G["h2ol"]
fc_heat = r1(fc_H - fc_G)                             # -T dS, the heat that must leave
fc_eff = 100 * fc_G / fc_H
val.add("s51-fc-H", m1(fc_H))
val.add("s51-fc-G", m1(fc_G))
val.add("s51-fc-heat", m1(fc_heat))
val.add("s51-fc-S", m1(fc_S))                          # magnitude, the sign is in the text
val.add("s51-fc-TS", m1(T0 * fc_S / 1000))
val.add("s51-fc-eff", sig(fc_eff, 3))
# Carnot limit of the coal-fired steam plant of Section 4.3 (numbers flag N2): the same registry
# inputs and the same printed temperatures as compute/ch04/ch04_03.py, 866 K and 311.5 K, 64.0%
PL = DATA["materials"]["steam_power_plant_sc_pc"]
T_HOT = round(PL["main_steam_temperature"]["value"]
              + DATA["standards"]["T_celsius_zero"]["value"])     # 866 K, steam given to the degree
T_COLD = round(PL["condenser_saturation_T"]["value"], 1)          # 311.5 K
carnot = 100 * (1 - T_COLD / T_HOT)
val.add("s51-carnot-hot", f"{T_HOT:.0f}")
val.add("s51-carnot-cold", f"{T_COLD:.1f}")
val.add("s51-carnot", f"{carnot:.1f}")
assert f"{carnot:.1f}" == "64.0"                      # Section 4.3 prints s43-pl-etaC-pct = 64.0
val.add("s51-fc-ratio-carnot", sig(fc_eff / carnot, 2))
# work per gram of hydrogen
M_H2 = species("H2", "molar_mass")
val.add("s51-fc-perg", sig(-fc_G / M_H2, 3))

# ---------------------------------------------------------------------------------------
# Glucose: combustion Gibbs energy from the measured combustion enthalpy and the entropies
#   C6H12O6(s) + 6 O2 -> 6 CO2(g) + 6 H2O(l)
# ---------------------------------------------------------------------------------------
gl_H = species("C6H12O6", "dHc_298_s")
gl_Sc = r1(6 * Sm["co2"] + 6 * Sm["h2ol"] - species("C6H12O6", "S_298_s") - 6 * S_EL["O2"])
gl_TS = r1(T0 * gl_Sc / 1000)
gl_G = r1(gl_H - gl_TS)
assert abs(gl_G + 2883.2) < 0.06
M_GL = species("C6H12O6", "molar_mass")
val.add("s51-gl-H", m1(gl_H))
val.add("s51-gl-S", m1(gl_Sc))
val.add("s51-gl-S-glc", f"{species('C6H12O6', 'S_298_s')}")
val.add("s51-gl-TS", m1(gl_TS))
val.add("s51-gl-G", m1(gl_G))
val.add("s51-gl-pct", sig(100 * gl_TS / -gl_H, 2))
val.add("s51-gl-M", f"{M_GL}")
val.add("s51-gl-perg", sig(-gl_G / M_GL, 3))

# ---------------------------------------------------------------------------------------
# Helmholtz energy: reversible isothermal doubling of the volume of an ideal gas
# ---------------------------------------------------------------------------------------
ig_n, ig_T, ig_ratio = 1.00, 298.0, 2                 # mol, K (three figures), Vf/Vi exact
ig_A = -ig_n * R * ig_T * math.log(ig_ratio)          # J
val.add("s51-ig-n", f"{ig_n:.2f}")
val.add("s51-ig-T", f"{ig_T:.0f}")
val.add("s51-ig-A", sig(-ig_A / 1000, 3))             # kJ, magnitude
val.add("s51-ig-S", sig(ig_n * R * math.log(ig_ratio), 3))   # J/K

# ---------------------------------------------------------------------------------------
# Table of sign cases: ozone and limestone
# ---------------------------------------------------------------------------------------
oz_H, oz_G, oz_S = rxn({"o3": -2, "O2": 3})           # 2 O3 -> 3 O2
lm_H, lm_G, lm_S = rxn({"caco3": -1, "cao": 1, "co2": 1})   # CaCO3 -> CaO + CO2
lm_T = lm_H * 1000 / lm_S                             # K, crossover with constant dH, dS
for k, v in (("oz-H", oz_H), ("lm-H", lm_H)):
    val.add(f"s51-{k}", d1(v))
    val.add(f"s51-{k}-m", m1(v))
for k, v in (("oz-S", oz_S), ("lm-S", lm_S)):
    val.add(f"s51-{k}", d1(v))
    val.add(f"s51-{k}-m", m1(v))
for k, v in (("ozr-H", -oz_H), ("ozr-S", -oz_S), ("lmr-H", -lm_H), ("lmr-S", -lm_S)):
    val.add(f"s51-{k}", d1(v))                        # the reverse reactions of Table 5.2
val.add("s51-oz-G", d1(oz_G))
val.add("s51-oz-G-m", m1(oz_G))
val.add("s51-lm-T", sig(lm_T, 4))
assert oz_H < 0 < oz_S and lm_H > 0 and lm_S > 0

# ---------------------------------------------------------------------------------------
# Worked example: decomposition of calcite in a lime kiln, two ways, and the crossover
# ---------------------------------------------------------------------------------------
lm_G_sum = r1(G["cao"] + G["co2"] - G["caco3"])
lm_TS = r1(T0 * lm_S / 1000)
lm_G_hs = r1(lm_H - lm_TS)
assert lm_G_sum == lm_G and abs(lm_G_sum - lm_G_hs) <= 0.1001, (lm_G_sum, lm_G_hs)
val.add("s51-ex-G", d1(lm_G_sum))
val.add("s51-ex-TS", m1(lm_TS))
val.add("s51-ex-Ghs", d1(lm_G_hs))
val.add("s51-ex-Hk", sci(lm_H * 1000, 4))             # J/mol, 1.790e5 (numbers flag N1)
lm_Tc = lm_T - DATA["standards"]["T_celsius_zero"]["value"]
val.add("s51-ex-Tc", f"{lm_Tc:.0f}")
# Your turn: water-gas reaction C(graphite) + H2O(g) -> CO(g) + H2(g)
wg_H, wg_G, wg_S = rxn({"C": -1, "h2og": -1, "co": 1, "H2": 1})
wg_T = wg_H * 1000 / wg_S
assert abs(r1(wg_H - T0 * wg_S / 1000) - wg_G) <= 0.1001
val.add("s51-yt-G", d1(wg_G))
val.add("s51-yt-T", sig(wg_T, 3))

val.add("s51-yt-H", d1(wg_H))
val.add("s51-yt-S", d1(wg_S))

# ---------------------------------------------------------------------------------------
# Formation of CO2 worked in the text: entropy of formation and the T dS term
# ---------------------------------------------------------------------------------------
co2_dS = Sm["co2"] - S_EL["C"] - S_EL["O2"]           # 3 decimals: every input has them or more
co2_TS = T0 * co2_dS / 1000
assert r1(H["co2"] - r1(co2_TS)) == G["co2"]
val.add("s51-co2-dS", f"{co2_dS:.2f}")
val.add("s51-co2-TS", m1(co2_TS))
# RT at 298.15 K, the size of Delta(pV) per mole of gas formed
val.add("s51-RT3", sig(R * T0 / 1000, 3))
# Methanol fuel cell: CH3OH(l) + 3/2 O2 -> CO2(g) + 2 H2O(l)
mo_H, mo_G, mo_S = rxn({"meoh": -1, "O2": -1.5, "co2": 1, "h2ol": 2})
val.add("s51-mo-H", d1(mo_H))
val.add("s51-mo-G", d1(mo_G))
val.add("s51-mo-S", d1(mo_S))
val.add("s51-mo-eff", sig(100 * mo_G / mo_H, 3))
mo_TS = r1(T0 * mo_S / 1000)                          # T dS, the heat that must leave
assert r1(mo_H - mo_TS) == mo_G
val.add("s51-mo-TS", m1(mo_TS))

# ---------------------------------------------------------------------------------------
# Misconception: diamond -> graphite; nitric oxide -> elements
# ---------------------------------------------------------------------------------------
val.add("s51-mc-dia", m1(G["dia"]))
val.add("s51-mc-no2", m1(2 * G["no"]))

# ---------------------------------------------------------------------------------------
# Figure: dH, T dS and dG of CaCO3 -> CaO + CO2 against T (constant dH and dS)
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
TMIN, TMAX, TSTEP = 300, 1500, 50
Ts = list(range(TMIN, TMAX + 1, TSTEP))
fH = [lm_H for _ in Ts]
fTS = [t * lm_S / 1000 for t in Ts]
fG = [lm_H - t * lm_S / 1000 for t in Ts]
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.axvline(lm_T, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot(Ts, fH, color=GARNET, lw=1.4, ls="-")
ax.plot(Ts, fTS, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.plot(Ts, fG, color=DGOLD, lw=1.4, ls=(0, (6, 2, 1.5, 2)))
ax.text(420, lm_H + 8, "Δ$_\\mathrm{r}$$H$°", color=GARNET, ha="left", va="bottom")
ax.text(760, 760 * lm_S / 1000 + 10, "$T$Δ$_\\mathrm{r}$$S$°", color=BLUE, ha="right",
        va="bottom")
ax.text(740, lm_H - 740 * lm_S / 1000 - 14, "Δ$_\\mathrm{r}$$G$°", color=DGOLD, ha="right",
        va="top")
ax.text(lm_T + 25, -70, f"{sig(lm_T, 4)} K", color=SLATE, ha="left", va="bottom")
ax.set_xlim(TMIN, TMAX)
ax.set_ylim(-80, 260)
ax.set_xlabel("Temperature, $T$/K")
ax.set_ylabel("Energy/(kJ mol$^{-1}$)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch05_01_lime." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch05_01_lime.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Standard reaction enthalpy/(kJ mol-1)",
                "T times standard reaction entropy/(kJ mol-1)",
                "Standard reaction Gibbs energy/(kJ mol-1)"])
    for t, a, b, c in zip(Ts, fH, fTS, fG):
        w.writerow([t, f"{a:.1f}", f"{b:.1f}", f"{c:.1f}"])
val.add("s51-fig-T0", f"{TMIN}")
val.add("s51-fig-T1", f"{TMAX}")
val.add("s51-fig-alt", (
    "Graph against temperature for calcium carbonate decomposition: the reaction Gibbs "
    f"energy, enthalpy minus T times entropy, crosses zero at {sig(lm_T, 4)} K."))
assert len(val.items[-1][1]) <= 150
val.add("s51-fig-long", (
    f"Three straight lines on a temperature axis from {TMIN} to {TMAX} K and an energy axis from "
    "minus 80 to 260 kJ per mole. The standard reaction enthalpy, a solid line, stays flat at "
    f"{words(d1(lm_H))} kJ per mole. The product of temperature and standard reaction entropy, a "
    f"dashed line, rises from {words(f'{fTS[0]:.1f}')} kJ per mole at {TMIN} K to "
    f"{words(f'{fTS[-1]:.1f}')} kJ per mole at {TMAX} K. The standard reaction Gibbs energy, a "
    f"dash-dot line, is their difference; it falls from {words(f'{fG[0]:.1f}')} kJ per mole at "
    f"{TMIN} K, crosses zero at {sig(lm_T, 4)} K, where a dotted vertical line marks the crossing, "
    f"and reaches {words(f'{fG[-1]:.1f}')} kJ per mole at {TMAX} K. "
    "Below the crossing the enthalpy line lies above the entropy line; above it the entropy line "
    "lies higher."))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 hydrogen peroxide vapor: dfG from dfH and S; stability against the elements and against
#    H2O(g) + 1/2 O2
e1_dS = float(Decimal(repr(Sm["h2o2"] - S_EL["H2"] - S_EL["O2"])).quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP))         # every input has at least two decimals
e1_TS = r1(T0 * e1_dS / 1000)
e1_G = r1(H["h2o2"] - e1_TS)
assert e1_G == G["h2o2"], (e1_G, G["h2o2"])
e1_dec = r1(G["h2og"] - G["h2o2"])
val.add("s51-e1-dS", f"{e1_dS:.2f}")
val.add("s51-e1-TS", d1(e1_TS))
val.add("s51-e1-dTS", m1(e1_TS))
val.add("s51-e1-G", d1(e1_G))
val.add("s51-e1-dec", d1(e1_dec))
# E2 dinitrogen tetroxide: N2O4(g) -> 2 NO2(g)
e2_H, e2_G, e2_S = rxn({"n2o4": -1, "no2": 2})
e2_TS = r1(T0 * e2_S / 1000)
e2_G2 = r1(e2_H - e2_TS)
e2_T = e2_H * 1000 / e2_S
val.add("s51-e2-H", d1(e2_H))
val.add("s51-e2-S", d1(e2_S))
val.add("s51-e2-TS", d1(e2_TS))
val.add("s51-e2-G", d1(e2_G2))
val.add("s51-e2-T", sig(e2_T, 3))
val.add("s51-e2-2no2-H", d1(2 * H["no2"]))
val.add("s51-e2-2no2-S", f"{2 * Sm['no2']:.3f}")
# E2(c) the same result as a total entropy change (pedagogy flag P10): dS_sur = -dH/T,
# dS_tot = dS + dS_sur, and -T dS_tot = dG (Eq. eq-ch05-gib-gtot)
e2_Ssur = r1(-e2_H * 1000 / T0)                       # J/(K mol), 0.1 like the reaction entropy
e2_Stot = r1(e2_S + e2_Ssur)
e2_mTS = r1(-T0 * e2_Stot / 1000)
assert e2_mTS == e2_G2, (e2_mTS, e2_G2)
val.add("s51-e2-Ssur", d1(e2_Ssur))
val.add("s51-e2-Ssur-m", m1(e2_Ssur))
val.add("s51-e2-Stot", d1(e2_Stot))
val.add("s51-e2-Stot-m", m1(e2_Stot))
# E3 vaporization of water at 1 bar: crossover against the normal boiling point. The entropies
# are printed to 0.1, as in Table 4.x of Section 4.4, so the entropy of vaporization is the same
# 118.8 J/(K mol) that Section 4.4 prints (s44-water-vap-diff; numbers flag N4)
e3_Sl, e3_Sg = r1(Sm["h2ol"]), r1(Sm["h2og"])
e3_H = r1(H["h2og"] - H["h2ol"])
e3_S = r1(e3_Sg - e3_Sl)
assert d1(e3_S) == "118.8"
val.add("s51-e3-Sl", d1(e3_Sl))
val.add("s51-e3-Sg", d1(e3_Sg))
e3_T = e3_H * 1000 / e3_S
sat = [r for r in species("H2O", "saturation_enthalpies") if abs(r["p"] - ATM / 1e5) < 1e-6]
assert len(sat) == 1
Tb = sat[0]["T"]
val.add("s51-e3-H", d1(e3_H))
val.add("s51-e3-S", d1(e3_S))
val.add("s51-e3-T", sig(e3_T, 3))
val.add("s51-e3-Tb", f"{Tb:.2f}")
val.add("s51-e3-diff", sig(Tb - e3_T, 1))
val.add("s51-e3-Hk", sci(e3_H * 1000, 3))             # J/mol, 4.40e4 (numbers flag N1)
# E4 reversible isothermal expansion of argon: dA = w_rev; dG = dA for an ideal gas
e4_n, e4_T, e4_Vi, e4_Vf = 1.50, 300.0, 5.00, 15.0   # mol, K, L, L
e4_A = -e4_n * R * e4_T * math.log(e4_Vf / e4_Vi)    # J
e4_S = e4_n * R * math.log(e4_Vf / e4_Vi)            # J/K
val.add("s51-e4-n", f"{e4_n:.2f}")
val.add("s51-e4-T", f"{e4_T:.0f}")
val.add("s51-e4-Vi", f"{e4_Vi:.2f}")
val.add("s51-e4-Vf", f"{e4_Vf:.1f}")
val.add("s51-e4-ln", sig(math.log(e4_Vf / e4_Vi), 4))
val.add("s51-e4-S", sig(e4_S, 3))
val.add("s51-e4-A", sig(-e4_A / 1000, 3))            # kJ, magnitude
val.add("s51-R", f"{R:.4f}")
# E5 one gram of glucose, maximum non-expansion work and the height a person could be lifted
e5_m, e5_M = 1.00, 70.0                               # g glucose, kg person
e5_n = e5_m / M_GL
e5_w = e5_n * (-gl_G) * 1000                          # J
e5_h = e5_w / (e5_M * G_N)
val.add("s51-e5-m", f"{e5_m:.2f}")
val.add("s51-e5-M", f"{e5_M:.1f}")
val.add("s51-e5-n", sig(e5_n * 1e3, 4) + "e-3")
val.add("s51-e5-w", sig(e5_w / 1000, 3))              # kJ
val.add("s51-e5-wJ", sig(e5_w / 1e4, 3) + "e4")        # J, for the division
assert 1 <= e5_w / 1e4 < 10
val.add("s51-e5-h", sig(e5_h, 3))
val.add("s51-gn", f"{G_N}")
val.add("s51-e5-mg", sig(e5_M * G_N, 3))
# E6 methane: combustion Gibbs energy and the thermodynamic limit of a methane fuel cell
e6_H, e6_G, e6_S = rxn({"ch4": -1, "O2": -2, "co2": 1, "h2ol": 2})
val.add("s51-e6-H", d1(e6_H))
val.add("s51-e6-G", d1(e6_G))
val.add("s51-e6-eff", sig(100 * e6_G / e6_H, 3))
val.add("s51-e6-2h2o-G", d1(2 * G["h2ol"]))
val.add("s51-e6-2h2o-H", d1(2 * H["h2ol"]))
# the reason for the higher limit (science flag S1, pedagogy P1): methane loses more entropy than
# hydrogen, but the heat that must leave, -T dS, is a smaller part of a far larger dH
e6_TS = r1(T0 * e6_S / 1000)
assert r1(e6_H - e6_TS) == e6_G and e6_S < fc_S
val.add("s51-e6-S", m1(e6_S))
val.add("s51-e6-TS", m1(e6_TS))
val.add("s51-e6-ratio", sig(e6_H / fc_H, 2))          # heat of combustion, methane / hydrogen
# P1 carbon as a reducing agent: Fe2O3 + 3 C -> 2 Fe + 3 CO and Al2O3 + 3 C -> 2 Al + 3 CO
T_F = 1500.0                                          # K, chosen furnace temperature
for key, ox, met in (("fe", "fe2o3", "Fe"), ("al", "al2o3", "Al")):
    pH, pG, pS = rxn({ox: -1, "C": -3, met: 2, "co": 3})
    # v2 (D24, PC-031 C5.1): the reaction entropy from the printed source entropies, not rounded
    # to 0.1 before it is multiplied by 1500 K (v1: 872.1 and 472.1 for the aluminum oxide)
    pS = 2 * S_EL[met] + 3 * Sm["co"] - Sm[ox] - 3 * S_EL["C"]
    pT = pH * 1000 / pS
    pGF = r1(pH - T_F * pS / 1000)
    val.add(f"s51-p1-{key}-H", d1(pH))
    val.add(f"s51-p1-{key}-S", f"{pS:.2f}")            # two decimals, as its inputs
    val.add(f"s51-p1-{key}-T", f"{pT:.0f}")            # whole kelvins, like the other crossovers (N11)
    val.add(f"s51-p1-{key}-TS", m1(T_F * pS / 1000))
    val.add(f"s51-p1-{key}-GF", d1(pGF))
    val.add(f"s51-p1-{key}-G298", d1(pG))
    val.add(f"s51-p1-{key}-3co-H", d1(3 * H["co"]))
    val.add(f"s51-p1-{key}-ox-H", m1(H[ox]))
    print("P1", key, pH, pS, pT, pGF)
val.add("s51-p1-T", f"{T_F:.0f}")
# multiples keep the decimals of the printed entropies (numbers flag N6: 197.660, 28.30)
val.add("s51-p1-3co-S", f"{3 * Sm['co']:.3f}")
val.add("s51-p1-3c-S", f"{3 * S_EL['C']:.2f}")
val.add("s51-p1-2fe-S", f"{2 * S_EL['Fe']:.3f}")
val.add("s51-p1-2al-S", f"{2 * S_EL['Al']:.2f}")
# P2 methane combustion: dA = dG - dnu_g RT, with RT = s51-RT3 as in the text (numbers flag N10)
p2_dnu = -2
p2_RT = R * T0 / 1000                                 # kJ/mol
p2_A = r1(e6_G - p2_dnu * p2_RT)
assert sig(-p2_dnu * p2_RT, 3) == f"{-p2_dnu * float(sig(p2_RT, 3)):.2f}"   # 2 x 2.48 = 4.96
val.add("s51-p2-2RT", sig(-p2_dnu * p2_RT, 3))
val.add("s51-p2-A", d1(p2_A))
val.add("s51-p2-A-m", m1(p2_A))
val.add("s51-atm", f"{ATM / 101325:.0f}")             # the normal boiling point refers to 1 atm
val.add("s51-p2-diff", m1(p2_A - e6_G))

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("dfG:", {k: G[k] for k in COMP})
print("fuel cell dH %.1f dG %.1f heat %.1f eff %.2f carnot %.1f" % (fc_H, fc_G, fc_heat, fc_eff, carnot))
print("glucose dH %.1f dS %.1f TdS %.1f dG %.1f" % (gl_H, gl_Sc, gl_TS, gl_G))
print("lime dH %.1f dS %.1f dG %.1f (hs %.1f) T %.1f; water gas %.1f %.1f %.1f T %.1f"
      % (lm_H, lm_S, lm_G, lm_G_hs, lm_T, wg_H, wg_S, wg_G, wg_T))
print("ozone dH %.1f dS %.1f dG %.1f" % (oz_H, oz_S, oz_G))
print("E1 %.1f dec %.1f; E2 H %.1f S %.1f G %.1f T %.1f; E3 T %.1f Tb %.2f; E4 A %.1f J; E5 w %.1f J h %.2f m"
      % (e1_G, e1_dec, e2_H, e2_S, e2_G2, e2_T, e3_T, Tb, e4_A, e5_w, e5_h))
print("E6 H %.1f G %.1f eff %.2f; P2 A %.1f" % (e6_H, e6_G, 100 * e6_G / e6_H, p2_A))
