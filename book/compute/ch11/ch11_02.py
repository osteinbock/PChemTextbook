"""Section 11.2 How catalysts and enzymes lower the barrier: every number, the figures, the data.

Writes compute/out/ch11_02.tex (values for the text, the boxes, practice items, challenges,
solutions, alt text and long descriptions) and figures/ch11_02_{profile,langmuir,fit}.{pdf,svg}
with a CSV of the plotted data for each.

Registry values used (registry/data.json):
  kinetics.sucrose_hydrolysis.k_acid_30C_vyas (k_H+ = 4.0e-4 L mol-1 s-1, 30 degC) and
    Ea_acid_vyas (99 kJ mol-1); uncatalyzed_wolfenden (sucrose and trehalose rows, 25 degC).
  kinetics.glycoside_hydrolases.wolfenden_2008_table2 (invertase, trehalase; no temperature).
  kinetics.carbonic_anhydrase_II.kcat_angeli, K_M_angeli (no temperature or pH: flag N5).
  kinetics.dihydropteroate_synthase.venkatesan_2023_table1 (37 degC, pH 7.5).
  kinetics.langmuir_zeolite_Y.ssl_parameters_azzan (H-Y rows only, the well-fitted ones).
  species.H2O.viscosity_298K_1bar (the encounter ceiling 8RT/3eta, recomputed; 11.1 prints it).

Registry check (work/ch11/flags_registry.json), how this script handles the findings:
  N2: the CA II specificity constant is compared with the ceiling as a ratio computed here
      (about 50), never as "within an order of magnitude"; the registry derive string is unused.
  N5: no temperature or pH is printed for the CA II values; nothing here supplies one.
  N7: the 440-year half-life is ln 2 over the printed k = 5e-11 s-1 (the measured constant).
  N1, N3, N4, N6, N8-N11 concern values this section does not use.

Chosen here, and said to be chosen in the text: the inhibitor concentration 50 umol L-1
(the registry's illustrative value), the pABA concentration of the In practice box, the CO2
concentration of the worked example, the enzyme concentration and substrate concentrations of
the simulated data set of Figure 11.x (fit), its relative scatter and its random seed.

Rounding: printed results are computed from the rounded values the text prints, so that each
printed result follows from printed inputs (writer_common_v4). Version 2 (D24, formatting.md
section 7: round once, at display) changes this for the sites named in PC-031 (P11.13) and for
the values it recomputes (trehalase, PC-801); the rest of the script is unchanged.
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

R = gas_constant()                       # J K-1 mol-1
KB, H = const("k_B"), const("h")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLDB = "#2C2A29", "#565554", "#E7DCC4"
YEAR = 365.25 * 24 * 3600                # s
KCAL = DATA["standards"]["cal_th"]["value"]          # kJ per kcal (thermochemical calorie)

val = Values("ch11_02")
PNG_DIR = os.environ.get("OPCHEM_PNG")      # optional preview images for the writer, never shipped


def save(fig, name):
    for ext in ("pdf", "svg"):
        fig.savefig(os.path.join(FIG, name + "." + ext))
    if PNG_DIR:
        fig.savefig(os.path.join(PNG_DIR, name + ".png"), dpi=200)
KIN = DATA["kinetics"]


def sci(x, n=2):
    """Mantissa and exponent strings of x, mantissa to n significant figures."""
    e = math.floor(math.log10(abs(x)))
    ms = sig(x / 10 ** e, n)
    if abs(float(ms)) >= 10:
        e += 1
        ms = sig(x / 10 ** e, n)
    return ms, str(e)


def add_sci(key, x, n=2):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def add(key, x, n=2):
    s = sig(x, n)
    val.add(key, s)
    return float(s)


def row(table, field, name):
    for r in table:
        if r[field] == name:
            return r
    raise KeyError(name)


# ---------------------------------------------------------------------------------------
# 1. Acid catalysis of sucrose hydrolysis; the uncatalyzed constant (11.1's, recomputed)
# ---------------------------------------------------------------------------------------
SUC = KIN["sucrose_hydrolysis"]
k_non = row(SUC["uncatalyzed_wolfenden"]["value"], "compound", "sucrose")["k_25C"]   # s-1
kH30 = SUC["k_acid_30C_vyas"]["value"]          # L mol-1 s-1 at 30 degC
Ea = SUC["Ea_acid_vyas"]["value"]               # kJ mol-1
C30, C25 = 30, 25
T30, T25 = round(C30 + 273.15), round(C25 + 273.15)     # 303 K, 298 K (keep the input's places)
val.add("s112-c30", f"{C30}")
val.add("s112-c25", f"{C25}")
val.add("s112-T30", f"{T30}")
val.add("s112-T25", f"{T25}")
knon_p = add_sci("s112-knon", k_non, 1)                    # 5e-11 s-1
add("s112-thalf-non", math.log(2) / knon_p / YEAR, 1)      # 400 years, one figure as k, as 11.1 prints
kH30_p = add_sci("s112-kH30", kH30, 2)                     # 4.0e-4
val.add("s112-Ea", f"{Ea:g}")
# pH 1 at 30 degC
pH1 = 1
val.add("s112-pH1", f"{pH1}")
val.add("s112-H1", sig(10.0 ** -pH1, 1))                   # 0.1 mol L-1
kobs30_p = add_sci("s112-kobs30", kH30_p * 10.0 ** -pH1, 2)   # 4.0e-5 s-1
th30 = add("s112-th30", math.log(2) / kobs30_p / 3600, 2)     # 4.8 h
# bring the acid constant to 25 degC with the two-temperature Arrhenius form (10.4)
dinv = 1 / T25 - 1 / T30
fac = add("s112-fac", math.exp(-Ea * 1e3 / R * dinv), 2)     # 0.52
add_sci("s112-dinv", dinv, 3)
add("s112-fac-x", Ea * 1e3 / R * dinv, 3)                  # the exponent, for the solution
kH25_p = add_sci("s112-kH25", kH30_p * fac, 2)             # 2.1e-4
kobs25_p = add_sci("s112-kobs25", kH25_p * 10.0 ** -pH1, 2)   # 2.1e-5 s-1
th25 = add("s112-th25", math.log(2) / kobs25_p / 3600, 2)     # 9.2 h
enh = kobs25_p / knon_p
enh_p = add_sci("s112-enh", enh, 1)                        # 4e5
dG_low = add("s112-dGlow", R * T25 * math.log(enh_p) / 1e3, 2)   # 32 kJ mol-1
add("s112-dGlow-ln", math.log(enh_p), 3)
add("s112-RT25", R * T25 / 1e3, 4)                         # kJ mol-1, for the one-line step
add("s112-RTln10", R * T25 * math.log(10) / 1e3, 2)         # 5.7 kJ mol-1 per factor of ten
add("s112-dGlow-dec", dG_low / (R * T25 * math.log(10) / 1e3), 2)   # powers of ten in 32 kJ
# pH 7 at 25 degC: the acid path against the spontaneous path
pH7 = 7
val.add("s112-pH7", f"{pH7}")
add_sci("s112-kobs7", kH25_p * 10.0 ** -pH7, 2)            # 2.1e-11 s-1
print("acid: fac %.3f kH25 %.3g kobs25 %.3g t1/2 %.3g h enh %.3g dG %.3g" %
      (math.exp(-Ea * 1e3 / R * dinv), kH30 * fac, kobs25_p, th25, enh, dG_low))

# Gibbs energies of activation for the profile (Figure 1): 11.1's Delta-double-dagger G of the
# uncatalyzed reaction (Wolfenden's 31.4 kcal mol-1, converted), the catalyzed pass lower by
# the computed amount. Both at 298 K; the acid pass is the apparent one at pH 1.
dG_non_kcal = row(SUC["uncatalyzed_wolfenden"]["value"], "compound", "sucrose")["dG_act_25C"]
dG_non = float(f"{dG_non_kcal * KCAL:.1f}")                # 131.4 kJ mol-1
val.add("s112-dGnon", f"{dG_non:.1f}")
dG_cat = dG_non - dG_low
val.add("s112-dGcat", f"{dG_cat:.0f}")                     # about 99 kJ mol-1 (lowering known to ~1)

# ---------------------------------------------------------------------------------------
# 2. Figure 1: two passes to the same products
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
G_PROD = -30.0      # drawn level of the products, not to scale (no Delta_r G of hydrolysis stored)


def path(x, top):
    """Gibbs energy along a schematic coordinate: flat reactants, one pass, flat products."""
    g = np.zeros_like(x)
    a = (x >= 0) & (x < 0.5)
    g[a] = top * (1 - np.cos(np.pi * x[a] / 0.5)) / 2
    b = (x >= 0.5) & (x <= 1)
    g[b] = G_PROD + (top - G_PROD) * (1 + np.cos(np.pi * (x[b] - 0.5) / 0.5)) / 2
    g[x > 1] = G_PROD
    return g


xs = np.linspace(-0.2, 1.2, 281)
g_non, g_cat = path(xs, dG_non), path(xs, dG_cat)
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.plot(xs, g_non, color=GARNET, lw=1.4, ls="-")
ax.plot(xs, g_cat, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.annotate("", xy=(0.5, dG_cat), xytext=(0.5, dG_non),
            arrowprops=dict(arrowstyle="<->", color=SLATE, lw=0.8, shrinkA=0, shrinkB=0))
ax.text(0.56, dG_non + 8, f"lowered by {dG_low:g} kJ mol$^{{-1}}$", ha="left", va="center",
        fontsize=7.5)
ax.text(0.30, dG_non + 4, "uncatalyzed", color=GARNET, ha="right", va="bottom", fontsize=8)
ax.text(0.5, 62, f"acid,\npH {pH1}", color=BLUE, ha="center", va="center", fontsize=8)
ax.text(-0.17, -6, "reactants", ha="left", va="top", fontsize=7.5)
ax.text(1.1, G_PROD + 6, "products", ha="center", va="bottom", fontsize=7.5)
G_TOP = 150                                   # upper end of the numbered axis, kJ mol-1
ax.set_xlim(-0.2, 1.2)
ax.set_ylim(-45, G_TOP + 2)
ax.set_yticks([0, 25, 50, 75, 100, 125])
ax.set_xticks([])
ax.set_xlabel("Reaction coordinate")
ax.set_ylabel("Gibbs energy above\nreactants/(kJ mol$^{-1}$)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
save(fig, "ch11_02_profile")
plt.close(fig)
with open(os.path.join(FIG, "ch11_02_profile.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Path", "Top of the pass above the reactants/(kJ mol⁻¹)"])
    w.writerow(["uncatalyzed", f"{dG_non:.1f}"])
    w.writerow([f"acid-catalyzed, pH {pH1}", f"{dG_cat:.0f}"])
val.add("s112-fig1-alt", (
    "Gibbs energy profile of sucrose hydrolysis: with acid the pass is "
    f"{dG_low:g} kilojoules per mole lower, between the same end points."))
val.add("s112-fig1-long", (
    "The horizontal axis is the reaction coordinate, without scale, from the reactants, sucrose "
    "and water, on the left to the products, glucose and fructose, on the right. The vertical "
    f"axis is the Gibbs energy above the reactants, from 0 to about {G_TOP} kilojoules per mole. "
    "Two curves start on the same reactant level, rise to one pass each and fall to the same "
    "product level, which is drawn below the reactants without scale. The solid curve, the "
    f"uncatalyzed path, peaks at {dG_non:.1f} kilojoules per mole. The dashed curve, the path "
    f"catalyzed by acid at pH {pH1}, peaks at about {dG_cat:.0f}. A double arrow between the two "
    f"tops marks the difference, {dG_low:g} kilojoules per mole, computed from the ratio of the "
    f"two rate constants at {T25} kelvin."))

# ---------------------------------------------------------------------------------------
# 3. Langmuir isotherm: CO2, N2, H2 on zeolite H-Y at 298.15 K (fitted parameters)
# ---------------------------------------------------------------------------------------
LANG = KIN["langmuir_zeolite_Y"]["ssl_parameters_azzan"]["value"]
T_L = 298.15
# printed as 298 K: the fit temperature, not the standard temperature (D24, formatting.md section 7)
T_L_TXT = f"{T_L:.0f}"
val.add("s112-TL", T_L_TXT)


def b_of(gas, T=T_L):
    r = [x for x in LANG if x["zeolite"] == "H-Y" and x["gas"] == gas][0]
    return r["b0_1e7"] * 1e-7 * math.exp(r["minus_dU"] * 1e3 / (R * T)), r


b_co2, r_co2 = b_of("CO2")
b_n2, _ = b_of("N2")
b_h2, _ = b_of("H2")
b_co2_p = add("s112-bco2", b_co2, 3)                        # 0.449 bar-1
b_n2_p = add_sci("s112-bn2", b_n2, 3)                       # 1.89e-3 bar-1
b_h2_p = add_sci("s112-bh2", b_h2, 3)
P1BAR = 1
val.add("s112-p1bar", f"{P1BAR}")
th1 = add("s112-th1", b_co2_p * P1BAR / (1 + b_co2_p * P1BAR), 3)  # 0.310 at 1 bar
add("s112-th1pct", 100 * th1, 2)                            # 31 percent
nsat = r_co2["n_sat"]
val.add("s112-nsat", f"{nsat:.2f}")
add("s112-n1", nsat * th1, 3)                               # 1.82 mol kg-1
p_half = add("s112-phalf", 1 / b_co2_p, 3)                  # 2.23 bar
ratio_b = add("s112-bratio", b_co2_p / b_n2_p, 2)           # about 240
print("langmuir b CO2 %.4g N2 %.4g H2 %.4g theta1 %.3f phalf %.3g ratio %.3g" %
      (b_co2, b_n2, b_h2, th1, p_half, b_co2 / b_n2))
# temperature dependence of b (one sentence in the text): b = b0 exp(-Delta_ads U/RT) with
# Delta_ads U < 0, so b falls as T rises; b of CO2 at a second measured isotherm temperature.
T_HOT = 353.15                                               # one of the measured isotherms
val.add("s112-Thot", f"{T_HOT:.0f}")                          # printed 353 K (D24)
b_hot, _ = b_of("CO2", T_HOT)
b_hot_p = add("s112-bhot", b_hot, 3)                         # 0.104 bar-1
add("s112-thhot", b_hot_p * P1BAR / (1 + b_hot_p * P1BAR), 2)
PMAX_L = 10.0
th10_co2 = b_co2_p * PMAX_L / (1 + b_co2_p * PMAX_L)
th10_n2 = b_n2_p * PMAX_L / (1 + b_n2_p * PMAX_L)
add("s112-th10co2", th10_co2, 2)
add_sci("s112-th10n2", th10_n2, 2)
val.add("s112-pmaxL", f"{PMAX_L:g}")

pv = np.linspace(0, PMAX_L, 201)
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.axhline(1.0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot(pv, b_co2_p * pv / (1 + b_co2_p * pv), color=GARNET, lw=1.4, ls="-")
ax.plot(pv, b_n2_p * pv / (1 + b_n2_p * pv), color=BLUE, lw=1.4, ls=(0, (5, 2)))
p_lin = np.linspace(0, 1.0 / b_co2_p * 1.9, 20)
ax.plot(p_lin, b_co2_p * p_lin, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot([p_half], [0.5], ls="none", marker="o", ms=4.5, mfc=NAVY, mec=NAVY)
ax.text(p_half + 0.3, 0.47, f"half covered\nat {p_half:g} bar", ha="left", va="top", fontsize=7.5)
ax.text(6.0, 0.86, "CO$_2$", color=GARNET, ha="center", va="bottom", fontsize=8)
ax.text(6.0, 0.06, "N$_2$", color=BLUE, ha="center", va="bottom", fontsize=8)
ax.text(2.35, 0.95, "initial slope $b$", ha="left", va="center", fontsize=7.5, color=SLATE)
ax.text(9.9, 1.02, "full coverage", ha="right", va="bottom", fontsize=7, color=SLATE)
ax.set_xlim(0, PMAX_L)
ax.set_ylim(0, 1.12)
ax.set_xlabel("Pressure, $p$/bar")
ax.set_ylabel("Fractional coverage, $\\theta$")
save(fig, "ch11_02_langmuir")
plt.close(fig)
with open(os.path.join(FIG, "ch11_02_langmuir.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Pressure, p/bar", "Coverage θ, carbon dioxide", "Coverage θ, nitrogen"])
    for p in (0.5, 1, 2, 3, 4, 5, 6, 8, 10):
        w.writerow([f"{p:g}", f"{b_co2_p * p / (1 + b_co2_p * p):.4f}",
                    f"{b_n2_p * p / (1 + b_n2_p * p):.5f}"])
val.add("s112-fig2-alt", (
    "Graph of coverage against pressure on zeolite H–Y: carbon dioxide fills the surface "
    "toward saturation, nitrogen stays near zero on a straight line."))
val.add("s112-fig2-long", (
    f"The horizontal axis shows the pressure from 0 to {PMAX_L:g} bar, the vertical axis the "
    "fraction of adsorption sites occupied, from 0 to just above 1. Both curves are computed "
    f"from the Langmuir isotherm with parameters fitted to measurements at {T_L_TXT} kelvin. The "
    "solid curve for carbon dioxide rises steeply at first, then bends: it passes 0.5, marked by "
    f"a filled circle, at {p_half:g} bar and reaches {sig(th10_co2, 2)} at {PMAX_L:g} bar, "
    "approaching the dotted horizontal line of full coverage. A thin dotted straight line from "
    "the origin shows its initial slope. The dashed curve for nitrogen is a nearly straight line "
    f"close to the axis, reaching only {sig(th10_n2, 2)} at {PMAX_L:g} bar."))

# ---------------------------------------------------------------------------------------
# 4. Enzymes: invertase (Wolfenden Table 2), carbonic anhydrase II, the encounter ceiling
# ---------------------------------------------------------------------------------------
GH = KIN["glycoside_hydrolases"]["wolfenden_2008_table2"]["value"]
inv = [r for r in GH if r["enzyme"].startswith("invertase")][0]
tre = [r for r in GH if r["enzyme"].startswith("trehalase")][0]
kcat_inv = add_sci("s112-inv-kcat", inv["kcat"], 2)          # 1.0e4 s-1
KM_inv = add_sci("s112-inv-KM", inv["K_m"], 2)               # 2.5e-2 mol L-1
add("s112-inv-KMmm", KM_inv * 1e3, 2)                        # 25 mmol L-1
spec_inv = add_sci("s112-inv-spec", kcat_inv / KM_inv, 2)    # 4.0e5 (not the printed 4.2e5)
knon_inv = inv["k_non"]
assert abs(knon_inv - k_non) < 1e-20                        # the same constant as 11.1's sucrose
enh_inv = add_sci("s112-inv-enh", kcat_inv / knon_p, 1)      # 2e14
add("s112-inv-dG", R * T25 * math.log(enh_inv) / 1e3, 2)     # 82 kJ mol-1
prof_p = add_sci("s112-inv-prof", spec_inv / knon_p, 1)      # 8e15 L mol-1
add_sci("s112-inv-kts", 1 / prof_p, 1)                       # 1e-16 mol L-1 (an interpretation)
print("invertase spec %.3g enh %.3g dG %.3g" % (spec_inv, enh_inv, R * T25 * math.log(enh_inv) / 1e3))

# encounter ceiling, recomputed as 11.1 prints it (one significant figure, 298.15 K)
eta = species("H2O", "viscosity_298K_1bar") * 1e-6             # Pa s
kd = 8 * R * 298.15 / (3 * eta) * 1000                         # L mol-1 s-1
kd_p = add_sci("s112-kd", kd, 1)                               # 7e9
val.add("s112-kd-T", "298")                                   # room temperature, 298 K (D24)

CA = KIN["carbonic_anhydrase_II"]
kcat_ca = add_sci("s112-ca-kcat", CA["kcat_angeli"]["value"], 2)        # 1.4e6 s-1
KM_ca_mm = CA["K_M_angeli"]["value"]
val.add("s112-ca-KM", f"{KM_ca_mm:g}")                                   # 9.3 mmol L-1
S_ca = 1.0                                                               # mmol L-1, chosen
val.add("s112-ca-S", f"{S_ca:.1f}")
add("s112-ca-sum", KM_ca_mm + S_ca, 3)                                   # 10.3
add("s112-ca-frac", S_ca / (KM_ca_mm + S_ca), 2)                         # 0.097
add_sci("s112-ca-v", kcat_ca * S_ca / (KM_ca_mm + S_ca), 2)              # 1.4e5 s-1
val.add("s112-ca-KMmol-m", f"{KM_ca_mm:g}")
val.add("s112-ca-KMmol-e", "-3")
spec_ca = add_sci("s112-ca-spec", kcat_ca / (KM_ca_mm * 1e-3), 2)        # 1.5e8
# the ceiling is printed to one figure, so its ratio to the specificity constant has one figure
ca_ratio = add("s112-ca-ratio", kd_p / spec_ca, 1)                        # about 50
add_sci("s112-ca-lin", spec_ca * S_ca * 1e-3, 2)                          # (kcat/KM)[S], 1.5e5
# Your turn: trehalase (honeybee), specificity constant and distance below the ceiling.
# Version 2 (PC-801, D38): k_cat and K_M from the primary source as corrected by Mori et al. 2009
# (860 s-1, 0.66 mmol L-1, 35 degC, pH 6.7), not the 2.6e3 s-1 of Wolfenden and Yuan's table;
# computed from unrounded values and rounded once (D24).
TRE = KIN["glycoside_hydrolases"]["trehalase_mori_2009"]["value"]
val.add("s112-tre-c", f"{TRE['T_C']:.0f}")                               # assay, degC (registry)
val.add("s112-tre-pH", f"{TRE['pH']:.1f}")                               # assay pH (registry)
add("s112-tre-KMmm", TRE["K_m"] * 1e3, 2)                                 # 0.66 mmol L-1
spec_tre_x = TRE["kcat"] / TRE["K_m"]
add_sci("s112-tre-spec", spec_tre_x, 2)                                   # 1.3e6
# the ceiling is the one-figure guide value the text prints (7e9), as for carbonic anhydrase
# above (s112-ca-ratio); a guide to one figure is not carried with guard digits (flag N1)
add_sci("s112-tre-ratio", kd_p / spec_tre_x, 1)                           # 5e3
add("s112-ca-pct", 100 / ca_ratio, 1)                                     # one in 50: 2 percent (C3)
print("CA: spec %.3g ratio %.3g kd %.4g" % (kcat_ca / (KM_ca_mm * 1e-3), kd / spec_ca, kd))

# ---------------------------------------------------------------------------------------
# 5. Figure 3: a simulated initial-rate data set, fitted two ways
# ---------------------------------------------------------------------------------------
E0_nm = 1.0                                     # nmol L-1, chosen
VMAX = kcat_inv * E0_nm * 1e-9 * 1e6            # umol L-1 s-1 (10)
KM_mm = KM_inv * 1e3                            # mmol L-1 (25)
S_DATA = np.array([2.5, 5.0, 10.0, 20.0, 40.0, 80.0, 160.0])   # mmol L-1, chosen
REL = 0.08                                      # constant relative scatter (standard deviation)
SEED = 2026
val.add("s112-sim-E0", f"{E0_nm:.1f}")
val.add("s112-sim-vmax", f"{VMAX:.0f}")
val.add("s112-sim-n", f"{S_DATA.size}")
val.add("s112-sim-nw", {5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}[S_DATA.size])
val.add("s112-sim-Slo", f"{S_DATA[0]:g}")
val.add("s112-sim-Shi", f"{S_DATA[-1]:g}")
val.add("s112-sim-rel", f"{100 * REL:.0f}")
add_sci("s112-sim-ratio", E0_nm * 1e-9 / (S_DATA[0] * 1e-3), 1)   # [E]0/[S] at most 4e-7


def mm(s, vm, km):
    return vm * s / (km + s)


v_true = mm(S_DATA, VMAX, KM_mm)


def two_fits(v):
    """Weighted nonlinear fit (each residual divided by its standard deviation) and the
    unweighted straight-line fit of 1/v against 1/[S]; returns (vmax, K_M) of each."""
    p, _ = curve_fit(mm, S_DATA, v, p0=[8.0, 20.0], sigma=REL * v)
    s1, i1 = np.polyfit(1 / S_DATA, 1 / v, 1)
    return (p[0], p[1]), (1 / i1, s1 / i1)


# Repeat the whole simulation many times: the spread of K_M from each method (the claim of the
# text rests on this, not on the one data set drawn in the figure).
def weighted_line(v):
    """Straight line of 1/v against 1/[S], each point weighted by 1/sigma(1/v). With a constant
    relative scatter, sigma(1/v) = REL/v (the relative uncertainty survives the reciprocal), so
    the weight is v/REL. Returns (vmax, K_M)."""
    s1, i1 = np.polyfit(1 / S_DATA, 1 / v, 1, w=v / REL)
    return 1 / i1, s1 / i1


N_MC = 2000
rng_mc = np.random.default_rng(SEED)
km_a, km_b, km_w = [], [], []
for _ in range(N_MC):
    v_mc = v_true * (1 + REL * rng_mc.standard_normal(S_DATA.size))
    a, b = two_fits(v_mc)
    km_a.append(a[1])
    km_b.append(b[1])
    km_w.append(weighted_line(v_mc)[1])
km_a, km_b, km_w = np.array(km_a), np.array(km_b), np.array(km_w)
d_med = float(np.median(abs(km_b - km_a)))
val.add("s112-mc-n", f"{N_MC}")   # 2000 (four digits ungrouped, D25)
add("s112-mc-sdnl", km_a.std(), 2)
add("s112-mc-sdlb", km_b.std(), 2)
add("s112-mc-sdwl", km_w.std(), 2)
add("s112-mc-ratio", km_b.std() / km_a.std(), 2)
MISS = 0.20                                    # a miss: K_M off by more than 20 percent
val.add("s112-mc-thr", f"{100 * MISS:.0f}")
# Monte Carlo estimates with standard errors of about 1 percentage point: whole percent
out_nl = 100 * np.mean(abs(km_a - KM_mm) > MISS * KM_mm)
out_lb = 100 * np.mean(abs(km_b - KM_mm) > MISS * KM_mm)
out_wl = 100 * np.mean(abs(km_w - KM_mm) > MISS * KM_mm)
val.add("s112-mc-out-nl", f"{out_nl:.0f}")
val.add("s112-mc-out-lb", f"{out_lb:.0f}")
val.add("s112-mc-out-wl", f"{out_wl:.0f}")
print("MC sd NL %.2f LB %.2f WL %.2f; outside 20%%: NL %.2f LB %.2f WL %.2f; median |dKM| %.2f" %
      (km_a.std(), km_b.std(), km_w.std(), out_nl, out_lb, out_wl, d_med))
# The data set drawn in Figure 3 is a typical one, chosen by a fixed rule: the first seed from
# SEED + 1 upward whose two K_M values differ by at least the median difference over all the runs.
seed = SEED + 1
while True:
    v_try = np.round(v_true * (1 + REL * np.random.default_rng(seed).standard_normal(S_DATA.size)), 2)
    a, b = two_fits(v_try)
    if abs(b[1] - a[1]) >= d_med:
        break
    seed += 1
v_data, sig_v = v_try, REL * v_try
(vm_nl, km_nl), (vm_lb, km_lb) = a, b
sl, ic = km_lb / vm_lb, 1 / vm_lb
add("s112-nl-vmax", vm_nl, 2)
add("s112-nl-KM", km_nl, 2)
add("s112-lb-vmax", vm_lb, 2)
add("s112-lb-KM", km_lb, 2)
add("s112-lb-slope", sl, 3)
add("s112-lb-icpt", ic, 3)
add("s112-lb-stretch", (1 / v_data[0]) / (1 / v_data[-1]), 2)
print("figure data set: seed %d: NL vmax %.3f KM %.2f | LB vmax %.3f KM %.2f" %
      (seed, vm_nl, km_nl, vm_lb, km_lb))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(3.25, 4.5))
fig.subplots_adjust(hspace=0.42)
XMAX_F, YMAX_F = 170, 12                        # axis ends of panel (a)
WORDS = {5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
ss = np.linspace(0, XMAX_F, 300)
ax1.errorbar(S_DATA, v_data, yerr=sig_v, fmt="o", ms=3.5, color=NAVY, mfc=NAVY, ecolor=NAVY,
             elinewidth=0.8, capsize=2, zorder=3)
ax1.plot(ss, mm(ss, vm_nl, km_nl), color=GARNET, lw=1.4, ls="-")
ax1.plot(ss, mm(ss, vm_lb, km_lb), color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax1.text(120, mm(120, vm_nl, km_nl) + 0.55, "nonlinear fit", color=GARNET, ha="center",
         va="bottom", fontsize=7.5)
ax1.text(120, mm(120, vm_lb, km_lb) - 0.55, "from straight line", color=BLUE, ha="center",
         va="top", fontsize=7.5)
ax1.set_xlim(0, XMAX_F)
ax1.set_ylim(0, YMAX_F)
ax1.set_xlabel("Sucrose concentration, [S]/(mmol L$^{-1}$)")
ax1.set_ylabel("Initial rate, $v$/(µmol L$^{-1}$ s$^{-1}$)")
ax1.text(0.02, 0.97, "(a)", transform=ax1.transAxes, ha="left", va="top", fontsize=8,
         fontweight="bold")
xr = 1 / S_DATA
yr = 1 / v_data
yerr_lo = yr - 1 / (v_data + sig_v)
yerr_hi = 1 / (v_data - sig_v) - yr
xx = np.linspace(0, 0.42, 50)
ax2.errorbar(xr, yr, yerr=[yerr_lo, yerr_hi], fmt="o", ms=3.5, color=NAVY, mfc=NAVY,
             ecolor=NAVY, elinewidth=0.8, capsize=2, zorder=3)
ax2.plot(xx, km_nl / vm_nl * xx + 1 / vm_nl, color=GARNET, lw=1.4, ls="-")
ax2.plot(xx, sl * xx + ic, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax2.text(0.30, (km_nl / vm_nl * 0.30 + 1 / vm_nl) + 0.12, "nonlinear fit", color=GARNET,
         ha="right", va="bottom", fontsize=7.5)
ax2.text(0.33, (sl * 0.33 + ic) - 0.12, "straight-line fit", color=BLUE, ha="center", va="top",
         fontsize=7.5)
XMAX_B = 0.42
YMAX_B = float(sig(max(yr + yerr_hi) * 1.1, 2))
ax2.set_xlim(0, XMAX_B)
ax2.set_ylim(0, YMAX_B)
ax2.set_xlabel("(1/[S])/(L mmol$^{-1}$)")
ax2.set_ylabel("(1/$v$)/(L s µmol$^{-1}$)")
ax2.text(0.02, 0.97, "(b)", transform=ax2.transAxes, ha="left", va="top", fontsize=8,
         fontweight="bold")
save(fig, "ch11_02_fit")
plt.close(fig)
with open(os.path.join(FIG, "ch11_02_fit.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    # version 2 (PC-836): also the two fitted curves at the data concentrations and the
    # transformed error-bar ends of panel (b), so that the table holds what the figure draws
    w.writerow(["[S]/(mmol L⁻¹)", "v/(µmol L⁻¹ s⁻¹), simulated",
                "Standard deviation of v/(µmol L⁻¹ s⁻¹)",
                "v/(µmol L⁻¹ s⁻¹), weighted nonlinear fit",
                "v/(µmol L⁻¹ s⁻¹), unweighted straight-line fit", "(1/[S])/(L mmol⁻¹)",
                "(1/v)/(L s µmol⁻¹)", "Lower end of the error bar of 1/v, 1/(v + σ)/(L s µmol⁻¹)",
                "Upper end of the error bar of 1/v, 1/(v − σ)/(L s µmol⁻¹)"])
    for s, v, e in zip(S_DATA, v_data, sig_v):
        w.writerow([f"{s:g}", f"{v:.2f}", f"{e:.2f}", f"{mm(s, vm_nl, km_nl):.2f}",
                    f"{mm(s, vm_lb, km_lb):.2f}", f"{1 / s:.4f}", f"{1 / v:.4f}",
                    f"{1 / (v + e):.4f}", f"{1 / (v - e):.4f}"])
val.add("s112-fig3-alt", (
    "Two graphs of the same simulated enzyme rates: a curve and its double-reciprocal straight "
    "line, where the two fits give different Michaelis constants."))
val.add("s112-fig3-long", (
    f"Panel (a) plots the initial rate, 0 to {YMAX_F} micromoles per liter per second, against the "
    f"sucrose concentration, 0 to {XMAX_F} millimoles per liter. The {WORDS[S_DATA.size]} "
    "simulated points with error bars rise steeply and then level off. The solid curve, the "
    f"weighted nonlinear fit, levels off at {sig(vm_nl, 2)} micromoles per liter per second with "
    f"a Michaelis constant of {sig(km_nl, 2)} millimoles per liter; the dashed curve, from the "
    f"unweighted straight-line fit, levels off at {sig(vm_lb, 2)} with a Michaelis constant of "
    f"{sig(km_lb, 2)}. The simulation used {VMAX:.0f} and {KM_mm:.0f}. Panel (b) plots the "
    f"reciprocal rate, 0 to {YMAX_B:g} liter seconds per micromole, against the reciprocal "
    f"concentration, 0 to {XMAX_B:g} liters per millimole. The point at the lowest concentration "
    "lies farthest to the right and highest, with the longest error bar. The two fitted lines "
    "cross near the points close to the origin and diverge toward the point at the lowest "
    "concentration."))

# ---------------------------------------------------------------------------------------
# 6. Competitive inhibition: dihydropteroate synthase and sulfamethoxazole (37 degC, pH 7.5)
# ---------------------------------------------------------------------------------------
DH = KIN["dihydropteroate_synthase"]["venkatesan_2023_table1"]["value"]
ec, s1, s2, s3 = (row(DH, "enzyme", n) for n in ("Ec DHPS", "Sul1 WT", "Sul2 WT", "Sul3 WT"))
m1, m3 = row(DH, "enzyme", "Sul1 F178G"), row(DH, "enzyme", "Sul3 F177G")
val.add("s112-dh-c", "37")
val.add("s112-dh-T", f"{round(37 + 273.15)}")
val.add("s112-dh-pH", "7.5")
I_SMX = 50.0                                   # umol L-1, chosen for illustration (registry's)
val.add("s112-I", f"{I_SMX:g}")
val.add("s112-ec-KM", f"{ec['K_M_pABA']:.2f}")
val.add("s112-ec-kcat", f"{ec['kcat_pABA']:.2f}")
val.add("s112-ec-Ki", f"{ec['K_i_SMX']:.2f}")
f_ec = 1 + I_SMX / ec["K_i_SMX"]
add("s112-ec-fac", f_ec, 3)                     # 10.7
KMapp_ec = add("s112-ec-KMapp", ec["K_M_pABA"] * f_ec, 3)    # 83.7
val.add("s112-s1-KM", f"{s1['K_M_pABA']:.2f}")
val.add("s112-s1-kcat", f"{s1['kcat_pABA']:.2f}")
val.add("s112-s1-Ki", f"{s1['K_i_SMX']:g}")
val.add("s112-s2-Ki", f"{s2['K_i_SMX']:g}")
val.add("s112-s3-Ki", f"{s3['K_i_SMX']:g}")
add("s112-r-s1", s1["K_i_SMX"] / ec["K_i_SMX"], 3)    # 143 (K_i to three figures)
add("s112-r-s3", s3["K_i_SMX"] / ec["K_i_SMX"], 3)    # 72.5
f_s1 = 1 + I_SMX / s1["K_i_SMX"]
add("s112-s1-fac", f_s1, 4)                    # 1.068 (four figures, so 8.41 x 1.068 = 8.98)
KMapp_s1 = add("s112-s1-KMapp", s1["K_M_pABA"] * f_s1, 3)    # 8.98
# a pABA concentration chosen for illustration; rates per enzyme molecule
S_PABA = 10.0
val.add("s112-pABA", f"{S_PABA:g}")
v_ec0 = add("s112-ec-v0", ec["kcat_pABA"] * S_PABA / (ec["K_M_pABA"] + S_PABA), 2)
v_ec1 = add("s112-ec-v1", ec["kcat_pABA"] * S_PABA / (KMapp_ec + S_PABA), 2)
# the slowdown and the Sul1 percentage from the printed concentrations, not from the two rates
# rounded to two figures: (K_M,app + [S])/(K_M + [S])
add("s112-ec-vfold", (KMapp_ec + S_PABA) / (ec["K_M_pABA"] + S_PABA), 2)     # 5.3
add("s112-s1-vpct", 100 * (s1["K_M_pABA"] + S_PABA) / (KMapp_s1 + S_PABA), 2)   # 97
val.add("s112-m1-Ki", f"{m1['K_i_SMX']:.2f}")
val.add("s112-m3-Ki", f"{m3['K_i_SMX']:.2f}")
# sulfamethoxazole as a second substrate; specificity constants in L mol-1 s-1, from the printed
# kcat and K_M (the stored kcat/K_M columns are not used), two figures
val.add("s112-ec-KMsmx", f"{ec['K_M_SMX']:.2f}")
val.add("s112-ec-kcatsmx", f"{ec['kcat_SMX']:.2f}")
val.add("s112-s1-KMsmx", f"{s1['K_M_SMX']:g}")
val.add("s112-s1-kcatsmx", f"{s1['kcat_SMX']:.2f}")
sp_ec_p = add_sci("s112-ec-spec", ec["kcat_pABA"] / (ec["K_M_pABA"] * 1e-6), 2)     # 4.9e4
sp_ec_s = add_sci("s112-ec-specsmx", ec["kcat_SMX"] / (ec["K_M_SMX"] * 1e-6), 2)    # 6.0e4
sp_s1_p = add_sci("s112-s1-spec", s1["kcat_pABA"] / (s1["K_M_pABA"] * 1e-6), 2)     # 4.5e4
sp_s1_s = add_sci("s112-s1-specsmx", s1["kcat_SMX"] / (s1["K_M_SMX"] * 1e-6), 2)    # 2.6e2
add("s112-ec-pref", sp_ec_p / sp_ec_s, 2)                   # 0.82
add("s112-s1-pref", sp_s1_p / sp_s1_s, 2)                   # 170
print("DHPS KMapp %.4g (Ec), %.4g (Sul1); v %.3g -> %.3g; ratios %.3g %.3g" %
      (ec["K_M_pABA"] * f_ec, s1["K_M_pABA"] * f_s1, v_ec0, v_ec1,
       s1["K_i_SMX"] / ec["K_i_SMX"], s3["K_i_SMX"] / ec["K_i_SMX"]))

# ---------------------------------------------------------------------------------------
# 7. Practice items and challenges
# ---------------------------------------------------------------------------------------
# P: sucrose at 30 degC and pH 2; the pH at which acid and spontaneous paths are equal at 25 degC
pH2 = 2
val.add("s112-p1-pH", f"{pH2}")
k_p1 = add_sci("s112-p1-k", kH30_p * 10.0 ** -pH2, 2)       # 4.0e-6 s-1
add_sci("s112-p1-ts", math.log(2) / k_p1, 2)                 # 1.7e5 s
add("s112-p1-th", math.log(2) / k_p1 / 3600, 2)              # 48 h
Heq = add_sci("s112-p1-H", knon_p / kH25_p, 2)               # 2.4e-7 mol L-1
add("s112-p1-pHeq", -math.log10(Heq), 2)                     # 6.6

# P: coverage of N2 and H2 at 1 bar; the CO2 pressure for 90 percent coverage
add_sci("s112-p2-thn2", b_n2_p / (1 + b_n2_p), 2)
add_sci("s112-p2-thh2", b_h2_p / (1 + b_h2_p), 2)
F90 = 0.90
val.add("s112-p90", f"{100 * F90:.0f}")
val.add("s112-p90f", f"{F90:.2f}")
val.add("s112-p90r", f"{1 - F90:.2f}")
odds = F90 / (1 - F90)
val.add("s112-p90odds", f"{odds:.0f}")                       # 9
add("s112-p2-p90", odds / b_co2_p, 3)                        # 20.0 bar
add("s112-p2-n90", F90 * nsat, 3)

# P: invertase at a chosen sucrose concentration; the concentration for 90 percent
S_p3 = 50
val.add("s112-p3-S", f"{S_p3}")
add("s112-p3-sum", S_p3 + KM_inv * 1e3, 2)
add("s112-p3-frac", S_p3 / (S_p3 + KM_inv * 1e3), 2)          # 0.67
add_sci("s112-p3-S90", odds * KM_inv * 1e3, 2)                 # 2.3e2 mmol L-1 (9 x 25)
add("s112-p3-S90mol", odds * KM_inv, 2)                        # 0.23 mol L-1

# P: trehalase rate enhancement and barrier lowering
# (version 2: k_cat from Mori et al. 2009, PC-801/D38; k_non of trehalose from Wolfenden and
# Yuan; unrounded chain, D24)
add_sci("s112-tre-kcat", TRE["kcat"], 2)                       # 8.6e2 s-1
add_sci("s112-tre-knon", tre["k_non"], 2)                      # 3.3e-15 s-1
enh_tre = TRE["kcat"] / tre["k_non"]
add_sci("s112-tre-enh", enh_tre, 2)                            # 2.6e17
add("s112-tre-ln", math.log(enh_tre), 3)                       # 40.1
add("s112-tre-dG", R * T25 * math.log(enh_tre) / 1e3, 3)       # 99.4 kJ mol-1

# P: K_M and k_cat read from initial rates (resistance enzyme Sul2 with pABA, 37 degC). The rates
# are computed from the published constants, without scatter, at an enzyme concentration chosen
# for illustration (10 nmol L-1, so that [S] >= 200 [E]0 and Derivation 11.1 applies). The
# solution works from the printed rates: reciprocals, the line through the two end points, its
# slope and intercept, then K_M and k_cat.
E0_s2 = 10                                                       # nmol L-1, chosen
val.add("s112-p5-E0", f"{E0_s2}")
val.add("s112-s2-KM", f"{s2['K_M_pABA']:.2f}")                   # 9.63 umol L-1
val.add("s112-s2-kcat", f"{s2['kcat_pABA']:.2f}")                # 0.46 s-1
S_P5 = [2.0, 5.0, 10, 20, 50]                                    # umol L-1, chosen
S_P5_TXT = ["2.0", "5.0", "10", "20", "50"]
v_p5, r_p5, q_p5 = [], [], []
for j, (s, st) in enumerate(zip(S_P5, S_P5_TXT), start=1):
    val.add(f"s112-p5-S{j}", st)
    vj = add(f"s112-p5-v{j}", s2["kcat_pABA"] * E0_s2 * s / (s2["K_M_pABA"] + s), 3)  # nmol L-1 s-1
    rj = 1 / s
    val.add(f"s112-p5-r{j}", f"{rj:.3f}" if rj >= 0.1 else f"{rj:.4f}")   # exact: 0.500 ... 0.0200
    add(f"s112-p5-q{j}", 1 / vj, 3)                                       # L s nmol-1, printed
    v_p5.append(vj)
    r_p5.append(rj)
    q_p5.append(1 / vj)          # version 2 (D24, PC-031): unrounded reciprocals of the printed rates
slope_p5 = add("s112-p5-slope", (q_p5[0] - q_p5[-1]) / (r_p5[0] - r_p5[-1]), 3)   # umol s nmol-1
slope_x = (q_p5[0] - q_p5[-1]) / (r_p5[0] - r_p5[-1])
icpt_x = q_p5[-1] - slope_x * r_p5[-1]
icpt_p5 = add("s112-p5-icpt", icpt_x, 3)                                          # L s nmol-1
add("s112-p5-sx", slope_x * r_p5[-1], 3)                                          # slope x 0.0200
vmax_x = 1 / icpt_x
vmax_p5 = add("s112-p5-vmax", vmax_x, 3)                                          # nmol L-1 s-1
add("s112-p5-KM", slope_x / icpt_x, 3)                                            # umol L-1
add("s112-p5-kcat", vmax_x / E0_s2, 3)                                            # s-1
add("s112-p5-bar", q_p5[0] / q_p5[-1], 2)          # error bar of 1/v at 2.0 against at 50 umol/L
print("P5 Sul2: v", v_p5, "1/v", q_p5, "slope %.4g icpt %.4g KM %.4g kcat %.4g" %
      (slope_p5, icpt_p5, slope_p5 / icpt_p5, vmax_p5 / E0_s2))

# P: K_M,app of Sul1 and of Sul1 F178G at the same inhibitor concentration
val.add("s112-m1-KM", f"{m1['K_M_pABA']:g}")
f_m1 = add("s112-m1-fac", 1 + I_SMX / m1["K_i_SMX"], 3)        # 17.5
add_sci("s112-m1-KMapp", m1["K_M_pABA"] * f_m1, 2)              # 1.7e2 (9.8 x 17.5)

# C: the specificity constant cannot exceed k_1; carbonic anhydrase
# (uses s112-ca-spec, s112-kd, s112-ca-ratio, s112-ca-pct)

val.write()
print("wrote", len(val.items), "values")
