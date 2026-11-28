"""Section 7.2 Ideal mixtures and ideal solutions: every number, the three figures and their data.

Writes compute/out/ch07_02.tex (values for the text, boxes, exercises, solutions, alt text and long
descriptions) and figures/ch07_02_{mixing,raoult,deviation}.{pdf,svg,csv}.

Registry values used (registry/data.json): the gas constant (k_B N_A); standards.atm; the
composition of dry air (materials.dry_air.composition) and its CO2 mole fraction in 2025
(materials.dry_air.co2_mole_fraction_2025); the WebBook vapor pressures of benzene and toluene
(species.C6H6 / C7H8 .vapor_pressure_webbook) and their enthalpies of vaporization (dHvap); the
measured total vapor pressures of benzene-toluene at 353.15 K and 333.15 K
(materials.benzene_toluene.vle_isothermal_lee); the isobaric ethanol-water data at 101.3 kPa
(materials.ethanol_water.vle_101kPa_kamihama), ethanol's WebBook Antoine parameters
(species.C2H5OH.antoine_webbook) and water's vapor-pressure curve (species.H2O.vapor_pressure_curve,
saturation_enthalpies); Henry's law solubility constants of O2, N2 and CO2 in water
(species.<gas>.henry_solubility_sander, Sander 2023, two significant figures) and the amount
concentration of liquid water at 298.15 K (species.H2O.liquid_states_1bar); the measured solubility
of oxygen in water (species.O2.dissolved_solubility_benson_krause, added by this section's writer);
the pressure of the U.S. Standard Atmosphere at 1600 m (materials.us_standard_atmosphere
.pressure_at_altitude); the CO2 mole fraction of power-plant flue gas
(materials.power_plant_flue_gas, added by this section's writer); molar masses.

Methods, stated once:
  Henry's law constant on the mole-fraction scale, p_B = K_H x_B: K_H = c_w/Hscp, with c_w the
  amount concentration of liquid water at 298.15 K (registry note; Sander's Table 1). Tables give
  the inverse form (Hscp in mol m-3 Pa-1); the text prints only K_H. Two significant figures, as
  Sander's constants have. Temperature dependence: Hscp(T) = Hscp(298.15 K) exp[B_s (1/T - 1/298.15 K)],
  so K_H(T) = K_H(298.15 K) exp[-B_s (1/T - 1/298.15 K)] (B_s is Sander's constant; it never
  appears as a symbol in the text, which writes the number in kelvin). The conversion keeps c_w at its
  298.15 K value at every temperature (water's amount concentration changes by 0.3 percent between
  283 and 303 K, far below the two-figure precision of Hscp).
  Dissolved concentration of a dilute gas: c_B = x_B c_w (n_B << n_water).
  Air over water: water-saturated air at a total pressure p, so the dry-air components share
  p - p_w*, with p_w* the vapor pressure of water (the conditions of the Benson-Krause solubility).
  Vapor pressures at temperatures between registry rows: ln p interpolated linearly in 1/T.
  Ethanol-water (Figure 7.x deviation): at each measured point, partial pressures p_J = y_J p with
  p = 101.3 kPa, divided by the pure liquid's vapor pressure at the boiling point of that mixture
  (ethanol from the WebBook Antoine fit, valid to 366.63 K; the most dilute point, 368.18 K, is a short
  extrapolation, 1.55 K beyond the fit's range; water from the IAPWS-95 curve). Version 2 (PC-830): a
  reviewer's independent check of that point against the reference equation of state for ethanol
  (Schroeder et al. 2014) found the pure-ethanol vapor pressure 0.65 percent lower than this
  extrapolation, far inside the one-figure Henry slope it feeds (Section 7.5 uses the same point). This ratio removes the change of the pure liquids'
  vapor pressures along the isobar, so the Raoult line is p_J/p_J* = x_J at every point; it does not
  remove the temperature dependence of the nonideality, so the points are not an isotherm. The Henry
  line of each component is drawn from the end where its mole fraction is zero through its most
  dilute measured point; the ethanol slope rests on that one point and carries one figure.
Precision (formatting.md section 7, D24, version 2): computed values are carried at full precision
and rounded once, for printing; a printed intermediate is never fed back into a later step. Inputs that
the text or a prompt states as data (K_H from the table, the vapor pressures, mole fractions and molar
masses given in the prompts; keys ending in "-pr") are used as stated.
Gas-only mixtures use x for the mole fraction (notation.md section 3, OS [055]); y appears only for a
vapor beside its liquid.
"""
import csv
import math
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

R = gas_constant()                   # J K-1 mol-1
T25 = 298.15                         # K, the temperature of the mixing numbers and of Henry's data
BAR = 1e5
ATM_BAR = DATA["standards"]["atm"]["value"] / BAR      # 1.01325
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"

val = Values("ch07_02")


def mant_exp(x, n):
    """Mantissa (rounded with the shared sig()) and decimal exponent of x."""
    e = math.floor(math.log10(abs(x)))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:                     # rounding carried to the next decade
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def umin(s):
    """A number string for a long description: true minus sign instead of the ASCII hyphen."""
    return s.replace("-", "−")


def nwords(s):
    return len(s.split())


def add_sci(key, x, n):
    """Write x as mantissa and exponent keys (key-mant, key-exp); returns the rounded float."""
    m, e = mant_exp(x, n)
    val.add(key + "-mant", m.lstrip("-"))
    val.add(key + "-exp", e)
    return float(m) * 10 ** int(e)


def addf(key, x, n):
    """Add x rounded to n significant figures; return the rounded float (for printed-input chains)."""
    s = sig(x, n)
    val.add(key, s)
    return float(s)


def addd(key, x, d):
    """Add x with d decimal places; return the rounded float."""
    s = f"{x:.{d}f}"
    val.add(key, s)
    return float(s)


def interp_lnp(rows, T, key_T="T", key_p="p"):
    """Vapor pressure at T: ln p linear in 1/T between the two bracketing rows."""
    rows = sorted(rows, key=lambda r: r[key_T])
    for a, b in zip(rows, rows[1:]):
        if a[key_T] <= T <= b[key_T]:
            f = (1 / T - 1 / a[key_T]) / (1 / b[key_T] - 1 / a[key_T])
            return math.exp(math.log(a[key_p]) + f * (math.log(b[key_p]) - math.log(a[key_p])))
    raise ValueError(T)


def xlnx(x):
    return x * math.log(x) if x > 0 else 0.0


# ---------------------------------------------------------------------------------------
# Registry data
# ---------------------------------------------------------------------------------------
air = {r["species"]: r["x"] for r in DATA["materials"]["dry_air"]["composition"]["value"]}
y_co2_2025 = DATA["materials"]["dry_air"]["co2_mole_fraction_2025"]["value"] * 1e-6
y_N2, y_O2, y_Ar = air["N2"], air["O2"], air["Ar"]
M = {g: species(g, "molar_mass") for g in ("O2", "N2", "CO2", "H2O")}
c_w = species("H2O", "liquid_states_1bar")
c_w = [r for r in c_w if abs(r["T"] - T25) < 1e-9][0]["rho"]          # mol L-1
pw25 = [r for r in species("H2O", "saturation_enthalpies") if abs(r["T"] - T25) < 1e-9][0]["p"]
Hs = {g: DATA["species"][g]["henry_solubility_sander"] for g in ("O2", "N2", "CO2")}
KH = {g: c_w * 1000.0 / Hs[g]["value"] / BAR for g in Hs}               # bar
BK = species("O2", "dissolved_solubility_benson_krause")[0]


def do_measured(t_c):
    """Benson-Krause oxygen solubility, mg L-1, fresh water, 1 atm of water-saturated air."""
    T = t_c + 273.15
    return math.exp(BK["a0"] + BK["a1"] / T + BK["a2"] / T**2 + BK["a3"] / T**3 + BK["a4"] / T**4)


def KH_at(g, T):
    return KH[g] * math.exp(-Hs[g]["B"] * (1 / T - 1 / T25))


RT25 = R * T25                       # J mol-1

# ---------------------------------------------------------------------------------------
# Lead paragraph and mixing of ideal gases: one mole of dry air from its pure components
# ---------------------------------------------------------------------------------------
val.add("s72-T", f"{T25:.2f}")
# running prose, where the exact standard temperature is not the point (D24, formatting.md section 7)
val.add("s72-T-r", f"{T25:.0f}")
RT25_kJ = RT25 / 1000
val.add("s72-RT", sig(RT25_kJ, 4))
air_y = {"N2": y_N2, "O2": y_O2, "Ar": y_Ar, "CO2": y_co2_2025}
sum_ylny = sum(xlnx(y) for y in air_y.values())
dG_air = RT25 * sum_ylny                       # J per mole of air
dS_air = -R * sum_ylny
val.add("s72-air-dg", sig(abs(dG_air) / 1000, 3))          # kJ mol-1 (text writes the minus)
val.add("s72-air-ds", sig(dS_air, 3))                       # J K-1 mol-1
val.add("s72-air-ylny", sig(abs(sum_ylny), 3))
# the separation of air into its components needs at least -dG: kJ per mole of air
# argon and CO2 shares of the sum (the Math note's consequence; also E2)
term = {g: -xlnx(y) for g, y in air_y.items()}
val.add("s72-air-ar-pct", f"{100 * term['Ar'] / abs(sum_ylny):.0f}")
val.add("s72-air-ar-y-pct", sig(100 * y_Ar, 2))
assert abs(sum(air_y.values()) - 1) < 1e-3

# trace term: a component at one part per thousand (the Math note's consequence in the text)
y_trace = 1e-3
val.add("s72-trace-y", "0.001")
val.add("s72-trace-mu", sig(abs(RT25 * math.log(y_trace)) / 1000, 3))     # kJ mol-1
val.add("s72-half-mu", sig(abs(RT25 * math.log(0.5)) / 1000, 3))          # RT ln 0.5
val.add("s72-half-ln2", sig(math.log(2), 3))
# chemical potential of nitrogen and of argon in air relative to the pure gas at the same p and T
val.add("s72-mu-n2", sig(abs(RT25 * math.log(y_N2)) / 1000, 3))     # kJ mol-1
val.add("s72-mu-ar", sig(abs(RT25 * math.log(y_Ar)) / 1000, 3))
val.add("s72-y-n2", sig(y_N2, 4))
val.add("s72-y-ar", sig(y_Ar, 3))
# Stirling's approximation, ln N! ~ N ln N - N, checked at N = 100 (the Math note)
N_st = 100
st_exact, st_approx = math.lgamma(N_st + 1), N_st * math.log(N_st) - N_st
val.add("s72-st-N", f"{N_st}")
val.add("s72-st-exact", f"{st_exact:.1f}")
val.add("s72-st-approx", f"{st_approx:.1f}")
val.add("s72-st-pct", sig(100 * (st_exact - st_approx) / st_exact, 1))

# ---------------------------------------------------------------------------------------
# Figure 1: the Gibbs energy of mixing of a binary ideal mixture, term by term
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
yb = np.linspace(0, 1, 401)
tA = np.array([xlnx(1 - y) for y in yb])
tB = np.array([xlnx(y) for y in yb])
tot = tA + tB
fig, ax = plt.subplots(figsize=(3.25, 2.4))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.plot(yb, tA, color=BLUE, lw=1.2, ls=(0, (5, 2)))
ax.plot(yb, tB, color=DGOLD, lw=1.2, ls=(0, (6, 2, 1.5, 2)))
ax.plot(yb, tot, color=GARNET, lw=1.6, ls="-")
ax.plot([0.5], [-math.log(2)], ls="none", marker="o", ms=3.2, color=GARNET)
ax.text(0.535, -math.log(2) - 0.012, "minimum, $-$ln 2", ha="left", va="center", color=GARNET,
        fontsize=7.5)
ax.text(0.5, -0.52, "sum,\n$\\Delta_\\mathrm{mix}G/nRT$", ha="center", va="center", color=GARNET,
        fontsize=7.5)
# term labels just below the minimum of their own curve, where the two curves are far apart
ax.text(0.71, -0.395, "$x_\\mathrm{A}\\,\\ln x_\\mathrm{A}$", ha="center", va="top", color=BLUE,
        fontsize=7.5)
ax.text(0.29, -0.395, "$x_\\mathrm{B}\\,\\ln x_\\mathrm{B}$", ha="center", va="top", color=DGOLD,
        fontsize=7.5)
ax.set_xlim(0, 1)
ax.set_ylim(-0.78, 0.05)
ax.set_xlabel("Mole fraction of B, $x_\\mathrm{B}$")
ax.set_ylabel("$\\Delta_\\mathrm{mix}G/nRT$ and its two terms")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_02_mixing." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch07_02_mixing.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Mole fraction of B", "xA ln xA", "xB ln xB", "Gibbs energy of mixing / nRT"])
    for y in np.linspace(0, 1, 21):
        a, b = xlnx(1 - y), xlnx(y)
        w.writerow([f"{y:.2f}", f"{a:.4f}", f"{b:.4f}", f"{a + b:.4f}"])
# slope of the sum at x_B = 0.01 (ln x_B - ln x_A), for the long description
slope01 = math.log(0.01) - math.log(0.99)
val.add("s72-fig1-alt", (
    "Graph of the Gibbs energy of mixing of two ideal gases against composition: negative "
    "throughout, lowest at equal amounts, steepest at the ends."))
val.add("s72-fig1-long", (
    "The horizontal axis shows the mole fraction of B from 0 to 1, the vertical axis the Gibbs energy "
    "of mixing divided by nRT, from −0.78 to 0.05. A dotted line marks zero. A dashed curve, the term "
    "xA ln xA of component A, starts at zero for pure A, dips to its lowest value, "
    + umin(sig(-math.exp(-1), 3)) + ", at a mole fraction of B of " + sig(1 - math.exp(-1), 3)
    + ", and returns to zero for pure B. A dash-dot curve, the term xB ln xB, is its mirror image. "
    "The solid curve is their sum: it is zero only for the pure substances, falls steeply from both "
    "ends (its slope at a mole fraction of B of 0.01 is already " + umin(sig(slope01, 3)) + "), and "
    "reaches its minimum, −ln 2 = −" + sig(math.log(2), 3) + ", at equal amounts, marked by a dot."))
assert "_" not in dict(val.items)["s72-fig1-long"]
assert not re.search(r"-\d", dict(val.items)["s72-fig1-long"])     # no hyphen as a minus sign

# ---------------------------------------------------------------------------------------
# In practice: the least work of capturing CO2 (per mole, from air and from flue gas)
# ---------------------------------------------------------------------------------------
fg = DATA["materials"]["power_plant_flue_gas"]["co2_fraction_coal_boiler"]["value"]
w_air = -RT25 * math.log(y_co2_2025) / 1000                 # kJ mol-1
w_fg = [-RT25 * math.log(y) / 1000 for y in fg]
val.add("s72-ip-yair-ppm", f"{y_co2_2025 * 1e6:.0f}")        # ppm, as in Chapter 1's table
val.add("s72-ip-yair", sig(y_co2_2025, 3))
val.add("s72-ip-fg-lo-pct", f"{100 * fg[0]:.0f}")
val.add("s72-ip-fg-hi-pct", f"{100 * fg[1]:.0f}")
val.add("s72-ip-w-air", sig(w_air, 3))
val.add("s72-ip-w-fg-hi", sig(w_fg[0], 2))   # the lower mole fraction needs the larger work
val.add("s72-ip-w-fg-lo", sig(w_fg[1], 2))
val.add("s72-ip-ratio-lo", sig(w_air / w_fg[0], 2))          # full precision (D24)
val.add("s72-ip-ratio-hi", sig(w_air / w_fg[1], 2))
# per metric ton of CO2: kJ mol-1 divided by g mol-1 is kJ g-1, which equals GJ per metric ton
val.add("s72-ip-w-air-gj", sig(w_air / M["CO2"], 2))
# gas-turbine flue gas (natural gas), 3-4 percent
gt = DATA["materials"]["power_plant_flue_gas"]["co2_fraction_gas_turbine"]["value"]
val.add("s72-ip-gt-lo-pct", f"{100 * gt[0]:.0f}")
val.add("s72-ip-gt-hi-pct", f"{100 * gt[1]:.0f}")
val.add("s72-ip-w-gt-hi", sig(-RT25 * math.log(gt[0]) / 1000, 2))
val.add("s72-ip-w-gt-lo", sig(-RT25 * math.log(gt[1]) / 1000, 2))
# capturing most of the CO2 of a coal flue gas: the mole fraction falls as the CO2 is removed, so the
# least work per mole captured, averaged over the capture, exceeds -RT ln y of the feed. Separation of
# one mole of feed (CO2 mole fraction y) into pure CO2 (f y mol) and a depleted gas (1 - f y mol):
# W = Delta_mix G(depleted) - Delta_mix G(feed) (the pure stream has no mixing term).
y_mid = 0.5 * (fg[0] + fg[1])                     # the middle of the 12-14 percent range
f_cap = 0.90                                      # fraction of the CO2 captured (chosen)


def sum_ylny2(y):
    return xlnx(y) + xlnx(1 - y)


n_dep = 1 - f_cap * y_mid
y_dep = (1 - f_cap) * y_mid / n_dep
W_cap = RT25 * (n_dep * sum_ylny2(y_dep) - sum_ylny2(y_mid))     # J per mole of feed
w_cap = W_cap / (f_cap * y_mid) / 1000                            # kJ per mole captured
w_first = -RT25 * math.log(y_mid) / 1000
val.add("s72-ip-ymid-pct", f"{100 * y_mid:.0f}")
val.add("s72-ip-fcap-pct", f"{100 * f_cap:.0f}")
val.add("s72-ip-w-first", sig(w_first, 2))
val.add("s72-ip-w-cap", sig(w_cap, 2))
val.add("s72-ip-ydep-pct", sig(100 * y_dep, 2))
val.add("s72-ip-w-last", sig(-RT25 * math.log(y_dep) / 1000, 2))
assert w_first < w_cap < -RT25 * math.log(y_dep) / 1000

# ---------------------------------------------------------------------------------------
# Raoult's law: benzene and toluene at 353.15 K (Figure 2)
# ---------------------------------------------------------------------------------------
lee = DATA["materials"]["benzene_toluene"]["vle_isothermal_lee"]["value"]
T80 = 353.15
pB80 = interp_lnp(species("C6H6", "vapor_pressure_webbook"), T80)        # bar
pT80 = interp_lnp(species("C7H8", "vapor_pressure_webbook"), T80)
pts80 = [(r["x_benzene"], r["p"] / 100.0) for r in lee if abs(r["T"] - T80) < 1e-6]   # bar
val.add("s72-bt-T", f"{T80:.2f}")
pB80_pr = addf("s72-bt-pb", pB80, 3)
pT80_pr = addf("s72-bt-pt", pT80, 3)
dev = [p - (x * pB80 + (1 - x) * pT80) for x, p in pts80]
rel = [d / (x * pB80 + (1 - x) * pT80) for d, (x, p) in zip(dev, pts80)]
# "within N percent": the largest deviation (2.4 percent at x = 0.207) rounded up, so the claim holds
maxdev_pct = math.ceil(100 * max(abs(r) for r in rel))
val.add("s72-bt-maxdev-pct", f"{maxdev_pct}")
assert maxdev_pct <= 3
# equimolar liquid at 353.15 K: total pressure, and the one sentence on the vapor (7.4's topic)
# the text states the pure-liquid vapor pressures (bt-pb, bt-pt), so the equimolar sum uses them
p_half = 0.5 * pB80_pr + 0.5 * pT80_pr
val.add("s72-bt-phalf", sig(p_half, 3))
val.add("s72-bt-half-pbp", sig(0.5 * pB80_pr, 3))
val.add("s72-bt-half-ptp", sig(0.5 * pT80_pr, 3))
val.add("s72-bt-half-ybenz", sig(0.5 * pB80_pr / p_half, 2))
meas_half = [p for x, p in pts80 if abs(x - 0.5) < 1e-9][0]
val.add("s72-bt-half-meas", sig(meas_half, 3))
# misconception: enthalpies of vaporization; the Gibbs energy of mixing of the equimolar liquid
# benzene: enthalpy of vaporization at 1 atm from the WebBook fluid data, as Sections 3.1, 4.2 and
# 7.3 print it (30.75 kJ mol-1; chapter editor, flag C1); toluene has only dHvap in the registry
bz_nb = [r for r in species("C6H6", "saturation_enthalpies") if abs(r["p"] - ATM_BAR) < 1e-9][0]
dHvap_bz = bz_nb["h_vapor"] - bz_nb["h_liquid"]          # kJ mol-1
val.add("s72-mc-hb", sig(dHvap_bz, 4))
val.add("s72-mc-ht", sig(species("C7H8", "dHvap"), 4))
dGhalf80 = R * T80 * math.log(0.5) / 1000          # kJ per mole of mixture
val.add("s72-mc-dg", sig(abs(dGhalf80), 3))
val.add("s72-mc-ratio-b", f"{dHvap_bz / abs(dGhalf80):.0f}")          # full precision (D24)
val.add("s72-mc-ratio-t", f"{species('C7H8', 'dHvap') / abs(dGhalf80):.0f}")

xx = np.linspace(0, 1, 101)
fig, ax = plt.subplots(figsize=(3.25, 2.5))
ax.plot(xx, xx * pB80 + (1 - xx) * pT80, color=GARNET, lw=1.5, ls="-", zorder=2)
ax.plot(xx, xx * pB80, color=BLUE, lw=1.3, ls=(0, (5, 2)))
ax.plot(xx, (1 - xx) * pT80, color=DGOLD, lw=1.3, ls=(0, (6, 2, 1.5, 2)))
ax.plot([x for x, _ in pts80], [p for _, p in pts80], ls="none", marker="o", ms=3.6, mfc="white",
        mec=NAVY, mew=0.9, zorder=3)
ax.text(0.30, 0.66, "total, $p$", color=GARNET, ha="right", va="bottom", fontsize=8)
ax.text(0.62, 0.36, "benzene, $p_\\mathrm{C_6H_6}$", color=BLUE, ha="left", va="top", fontsize=8)
ax.text(0.03, 0.30, "toluene,\n$p_\\mathrm{C_7H_8}$", color=DGOLD, ha="left", va="top", fontsize=8)
ax.text(0.03, 1.07, "circles: measured\ntotal pressure", color=NAVY, ha="left", va="top",
        fontsize=7.5)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1.1)
ax.set_xlabel("Mole fraction of benzene in the liquid, $x_\\mathrm{C_6H_6}$")
ax.set_ylabel("Vapor pressure, $p$/bar")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_02_raoult." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch07_02_raoult.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Mole fraction of benzene", "Benzene partial pressure (Raoult)/bar",
                "Toluene partial pressure (Raoult)/bar", "Total pressure (Raoult)/bar",
                "Total pressure measured/bar"])
    for x, p in pts80:
        w.writerow([f"{x:.3f}", f"{x * pB80:.4f}", f"{(1 - x) * pT80:.4f}",
                    f"{x * pB80 + (1 - x) * pT80:.4f}", f"{p:.4f}"])
val.add("s72-fig2-alt", (
    "Graph of vapor pressures over benzene–toluene solutions: partial pressures and their sum are "
    "straight lines; measured totals lie close to the sum."))
val.add("s72-fig2-long", (
    "The horizontal axis shows the mole fraction of benzene in the liquid from 0 to 1, the vertical "
    "axis the vapor pressure from 0 to 1.1 bar. A dashed straight line, the partial pressure of "
    "benzene, rises from 0 to " + sig(pB80, 3) + " bar, the vapor pressure of pure benzene. A dash-dot "
    "straight line, the partial pressure of toluene, falls from " + sig(pT80, 3) + " bar for pure "
    "toluene to 0. The solid line, their sum, runs straight from " + sig(pT80, 3) + " to "
    + sig(pB80, 3) + " bar. Eleven open circles, the measured total pressures, lie on the solid line "
    "across the whole range, within " + str(maxdev_pct) + " percent of it."))

# ---------------------------------------------------------------------------------------
# Henry's law: constants, the worked example (oxygen in water), Your turn (a mountain lake)
# ---------------------------------------------------------------------------------------
KH_pr = {}
for g in ("O2", "N2", "CO2"):
    KH_pr[g] = add_sci("s72-kh-" + g.lower(), KH[g], 2)
val.add("s72-kh-Tdata", f"{T25:.2f}")
val.add("s72-o2-tc", sig(species("O2", "Tc"), 3))                  # K
val.add("s72-dsolh-o2", sig(R * Hs["O2"]["B"] / 1000, 2))           # kJ mol-1 released on dissolving
val.add("s72-kh-ratio", f"{KH_pr['O2'] / KH_pr['CO2']:.0f}")      # from the table's constants, the data the text compares
val.add("s72-ex-tC", "25")                        # degC, water of the worked example
val.add("s72-ex-TK", f"{25 + 273.15:.0f}")        # 298 K (a converted temperature keeps 0 decimals)
val.add("s72-cw", sig(c_w, 4))
c_w_pr = float(sig(c_w, 4))
# Worked example
p_atm_pr = ATM_BAR                                # 1.01325 exactly (definition)
val.add("s72-ex-patm", f"{ATM_BAR:.5f}")
val.add("s72-atm", "1")                          # 1 atm, printed with its value in bar where a calculation needs it
pw25_pr = addf("s72-ex-pw", pw25, 3)
yO2_pr = addf("s72-ex-yo2", y_O2, 4)
pdry = p_atm_pr - pw25_pr
pdry_pr = pdry                                     # full precision (D24); printed once
val.add("s72-ex-pdry", sig(pdry, 4))
pO2 = yO2_pr * pdry
val.add("s72-ex-po2", sig(pO2, 4))
# Every result derived from the two-figure K_H is printed to two figures; the intermediate amount
# concentration carries one guard figure. Version 2 (D24): each step uses the unrounded result of
# the step before it.
xO2 = pO2 / KH_pr["O2"]
add_sci("s72-ex-xo2", xO2, 2)
cO2_mol = xO2 * c_w_pr                             # mol L-1
add_sci("s72-ex-co2mol", cO2_mol, 3)               # intermediate: one guard figure
MO2_pr = addf("s72-mo2", M["O2"], 4)
cO2_mg = cO2_mol * MO2_pr * 1000                   # mg L-1
val.add("s72-ex-mg", sig(cO2_mg, 2))
do25 = do_measured(25.0)
val.add("s72-ex-meas", sig(do25, 3))
val.add("s72-ex-diff-pct", f"{100 * (cO2_mg - do25) / do25:.0f}")
# half a unit in the second (last) figure of Sander's constant, relative to the constant
hs_o2 = Hs["O2"]["value"]
hs_half = 0.5 * 10 ** (math.floor(math.log10(hs_o2)) - 1)
val.add("s72-ex-kh-unc-pct", f"{100 * hs_half / hs_o2:.0f}")
# Your turn: a lake at 1600 m, same water temperature
alt = [r for r in DATA["materials"]["us_standard_atmosphere"]["pressure_at_altitude"]["value"]
       if r["Z"] == 1600][0]
val.add("s72-yt-z", f"{alt['Z']}")              # no comma: siunitx reads it as a decimal marker
p_lake_pr = addf("s72-yt-p", alt["P_mb"] / 1000.0, 4)       # bar
pO2_lake = yO2_pr * (p_lake_pr - pw25_pr)
val.add("s72-yt-po2", sig(pO2_lake, 4))
x_lake = pO2_lake / KH_pr["O2"]
add_sci("s72-yt-xo2", x_lake, 2)
add_sci("s72-yt-co2mol", x_lake * c_w_pr, 3)                      # intermediate: guard figure
val.add("s72-yt-mg", sig(x_lake * c_w_pr * MO2_pr * 1000, 2))
# measured solubility at two temperatures (text) and at 25 C, for the text's warm-water statement
for t in (10.0, 30.0):
    val.add(f"s72-do-{t:.0f}", sig(do_measured(t), 3))
val.add("s72-do-drop-pct", f"{100 * (1 - do_measured(30.0) / do_measured(10.0)):.0f}")

# ---------------------------------------------------------------------------------------
# Figure 3: ethanol-water, partial pressures relative to the pure liquids (measured at 101.3 kPa)
# ---------------------------------------------------------------------------------------
KAM = DATA["materials"]["ethanol_water"]["vle_101kPa_kamihama"]
kam = KAM["value"]
ant = species("C2H5OH", "antoine_webbook")[0]
# bar: the data set's constraint, stated in its conditions string ("p = 101.3 kPa"), read from there
P_KAM = float(re.search(r"p = ([\d.]+) kPa", KAM["conditions"]).group(1)) / 100.0
# the compiler's expanded uncertainty of y at the most dilute ethanol point, from the uncertainty note
U_Y_DILUTE = float(re.search(r"([\d.]+) in y at x = 0\.018", KAM["uncertainty"]).group(1))


def p_eth(T):
    return 10 ** (ant["A"] - ant["B"] / (T + ant["C"]))


def p_wat(T):
    return interp_lnp(species("H2O", "vapor_pressure_curve"), T)


EW = []
for r in kam:
    xe, ye, T = r["x_ethanol"], r["y_ethanol"], r["T"]
    EW.append((xe, T, ye * P_KAM / p_eth(T), (1 - ye) * P_KAM / p_wat(T)))
EW.sort()
xe_d, T_d, re_d, _ = EW[0]               # most dilute ethanol
xe_w, _, _, rw_w = EW[-1]                # most dilute water
k_eth = re_d / xe_d                      # Henry slope, ethanol (relative to its p*)
k_wat = rw_w / (1 - xe_w)                # Henry slope, water
# The ethanol slope rests on one point whose vapor mole fraction is uncertain by U_Y_DILUTE: its
# range is the slope with y moved by that amount either way, so it carries one figure only.
y_d = [r["y_ethanol"] for r in kam if r["x_ethanol"] == xe_d][0]
k_eth_range = [(y_d + s * U_Y_DILUTE) * P_KAM / p_eth(T_d) / xe_d for s in (-1, 1)]
k_eth_unc = 0.5 * (k_eth_range[1] - k_eth_range[0])
val.add("s72-ew-kslope-e", sig(k_eth, 1))
val.add("s72-ew-kslope-e-unc", sig(k_eth_unc, 1))
# the same uncertainty as a percentage, the form 7.5 prints for the same point (chapter editor, C9)
val.add("s72-ew-kslope-e-unc-pct", sig(100 * k_eth_unc / k_eth, 1))
val.add("s72-ew-xe-dilute", f"{xe_d:.3f}")
# The water slope: the dilute-water points (water mole fraction up to 0.10) all have p/p* close to one
# straight line from zero; the spread of their ratios p/(p* x) is printed, and the line through the
# most dilute point (two figures) is drawn.
XW_DILUTE = 0.10                         # chosen: the dilute-water end of the figure
dil_w = [e for e in EW if 1 - e[0] <= XW_DILUTE + 1e-9]
ratios_w = [e[3] / (1 - e[0]) for e in dil_w]
val.add("s72-ew-kslope-w", sig(k_wat, 2))
val.add("s72-ew-xw-max", f"{max(1 - e[0] for e in dil_w):.2f}")
val.add("s72-ew-rw-lo", sig(min(ratios_w), 2))
val.add("s72-ew-rw-hi", sig(max(ratios_w), 2))
# the next ethanol point already lies below the line through the most dilute one
assert EW[1][2] < k_eth * EW[1][0]
val.add("s72-ew-Tmin", f"{min(r['T'] for r in kam):.0f}")
val.add("s72-ew-Tmax", f"{max(r['T'] for r in kam):.0f}")
val.add("s72-ew-p", f"{P_KAM * 100:.1f}")
mid = [e for e in EW if abs(e[0] - 0.488) < 1e-9][0]
val.add("s72-ew-mid-x", f"{mid[0]:.3f}")
val.add("s72-ew-mid-e-pct", f"{100 * (mid[2] / mid[0] - 1):.0f}")
val.add("s72-ew-mid-w-pct", f"{100 * (mid[3] / (1 - mid[0]) - 1):.0f}")
assert mid[2] > mid[0] and mid[3] > 1 - mid[0]
fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.plot([0, 1], [0, 1], color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
ax.plot([0, 1], [1, 0], color=SLATEB, lw=0.7, ls=(0, (1, 1.6)))
xh = np.linspace(0, 1.0 / k_eth, 20)
ax.plot(xh, k_eth * xh, color=SLATEB, lw=0.7, ls=(0, (3, 2)))
xh2 = np.linspace(1 - 1.0 / k_wat, 1, 20)
ax.plot(xh2, k_wat * (1 - xh2), color=SLATEB, lw=0.7, ls=(0, (3, 2)))
ax.plot([e[0] for e in EW], [e[2] for e in EW], color=GARNET, lw=1.4, ls="-", marker="o", ms=3,
        zorder=3)
ax.plot([e[0] for e in EW], [e[3] for e in EW], color=BLUE, lw=1.4, ls=(0, (5, 2)), marker="s",
        ms=2.8, zorder=3)
ax.text(0.80, 0.93, "ethanol", color=GARNET, ha="right", va="bottom", fontsize=8)
ax.text(0.26, 0.88, "water", color=BLUE, ha="left", va="bottom", fontsize=8)
ax.text(0.17, 1.02, "Henry", color=SLATEB, ha="right", va="bottom", fontsize=7)
ax.text(0.615, 1.02, "Henry", color=SLATEB, ha="left", va="bottom", fontsize=7)
ax.text(0.40, 0.36, "Raoult", color=SLATEB, ha="left", va="top", fontsize=7)
ax.text(0.72, 0.24, "Raoult", color=SLATEB, ha="right", va="top", fontsize=7)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1.1)
ax.set_xlabel("Mole fraction of ethanol in the liquid, $x_\\mathrm{ethanol}$")
ax.set_ylabel("Partial pressure relative to the\npure liquid, $p_\\mathrm{J}/p_\\mathrm{J}^{*}$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch07_02_deviation." + ext))
plt.close(fig)
with open(os.path.join(FIG, "ch07_02_deviation.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Mole fraction of ethanol in the liquid", "Boiling point/K",
                "Ethanol, p/p*", "Water, p/p*"])
    for xe, T, re_, rw in EW:
        w.writerow([f"{xe:.3f}", f"{T:.2f}", f"{re_:.3f}", f"{rw:.3f}"])
val.add("s72-fig3-alt", (
    "Graph of ethanol and water partial pressures relative to the pure liquids: both lie above "
    "Raoult's law except near the pure liquids."))
val.add("s72-fig3-long", (
    "The horizontal axis shows the mole fraction of ethanol in the liquid from 0 to 1, the vertical "
    "axis each component's partial pressure divided by the vapor pressure of the pure liquid at the "
    "same temperature, from 0 to 1.1. Two dotted diagonals are Raoult's law. The ethanol points, "
    "circles on a solid line, rise steeply from 0, reach " + sig(mid[2], 2) + " at an ethanol mole "
    "fraction of " + f"{mid[0]:.3f}" + " (Raoult: " + f"{mid[0]:.3f}" + "), and merge with the Raoult "
    "line near pure ethanol. The water points, squares on a dashed line, start on the Raoult line "
    "near pure water, are " + sig(mid[3], 2) + " at the same composition (Raoult: "
    + f"{1 - mid[0]:.3f}" + "), and fall to zero at pure ethanol along a thin dashed Henry line, "
    "slope " + sig(k_wat, 2) + " against the water mole fraction. A second Henry line, slope about "
    + sig(k_eth, 1) + ", runs from zero through the most dilute ethanol point only."))
assert nwords(dict(val.items)["s72-fig3-long"]) <= 150
for k in ("s72-fig1-alt", "s72-fig2-alt", "s72-fig3-alt"):
    assert len(dict(val.items)[k]) <= 150, k
for k in ("s72-fig1-long", "s72-fig2-long"):
    assert nwords(dict(val.items)[k]) <= 150, k

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 nitrox: 1.00 mol with y_O2 = 0.320, from pure N2 and O2 at 298.15 K
e1_y = 0.320
val.add("s72-e1-n", "1.00")                       # mol of nitrox
val.add("s72-e1-yo2", f"{e1_y:.3f}")
val.add("s72-e1-yn2", f"{1 - e1_y:.3f}")
l_o, l_n = math.log(e1_y), math.log(1 - e1_y)
addd("s72-e1-lno", l_o, 4)
addd("s72-e1-lnn", l_n, 4)
s_e1 = e1_y * l_o + (1 - e1_y) * l_n
addd("s72-e1-sum", s_e1, 4)
val.add("s72-e1-dg", sig(abs(RT25_kJ * s_e1), 3))
val.add("s72-e1-ds", sig(-R * s_e1, 3))
val.add("s72-R", sig(R, 4))
val.add("s72-e1-ds-o", sig(-e1_y * R * l_o, 3))
val.add("s72-e1-ds-n", sig(-(1 - e1_y) * R * l_n, 3))

# E2 (Math skill): -y ln y of O2, Ar and CO2 in air
# printed as the registry gives them (argon 0.00934 has three figures, as in Chapter 1)
E2_FIG = {"O2": 4, "Ar": 3, "CO2": 3}
for g, key in (("O2", "o2"), ("Ar", "ar"), ("CO2", "co2")):
    val.add(f"s72-e2-y-{key}", sig(air_y[g], E2_FIG[g]))
for g, key in (("O2", "o2"), ("Ar", "ar"), ("CO2", "co2")):
    y_pr = float(sig(air_y[g], E2_FIG[g]))
    lny = math.log(y_pr)
    addd(f"s72-e2-ln-{key}", lny, 3)
    val.add(f"s72-e2-t-{key}", sig(-y_pr * lny, 3))
val.add("s72-e2-ratio-y", f"{air_y['O2'] / air_y['CO2']:.0f}")
val.add("s72-e2-ratio-ln", sig(math.log(air_y["CO2"]) / math.log(air_y["O2"]), 2))
# y ln y at y = 1e-6 (the limit, a number)
add_sci("s72-e2-ppm", abs(1e-6 * math.log(1e-6)), 2)

# E3: benzene-toluene at 298.15 K, x_benzene = 0.400
pb25 = [r for r in species("C6H6", "vapor_pressure_webbook") if abs(r["T"] - T25) < 1e-9][0]["p"]
pt25 = [r for r in species("C7H8", "vapor_pressure_webbook") if abs(r["T"] - T25) < 1e-9][0]["p"]
pb25_pr = addf("s72-e3-pbs", pb25, 4)
pt25_pr = addf("s72-e3-pts", pt25, 4)
e3_x = 0.400
val.add("s72-e3-x", f"{e3_x:.3f}")
val.add("s72-e3-xt", f"{1 - e3_x:.3f}")
e3_pb, e3_pt = e3_x * pb25_pr, (1 - e3_x) * pt25_pr
val.add("s72-e3-pb", sig(e3_pb, 3))
val.add("s72-e3-pt", sig(e3_pt, 3))
val.add("s72-e3-p", sig(e3_pb + e3_pt, 3))
# (b) the composition whose total vapor pressure is 0.1000 bar (Raoult's law solved for x)
e3_ptarget = 0.1000
val.add("s72-e3-ptarget", f"{e3_ptarget:.4f}")
val.add("s72-e3-num", sig(e3_ptarget - pt25_pr, 4))
val.add("s72-e3-den", sig(pb25_pr - pt25_pr, 4))
val.add("s72-e3-xtarget", sig((e3_ptarget - pt25_pr) / (pb25_pr - pt25_pr), 3))
# (c) the same solution as ideal: chemical potential of benzene relative to the pure liquid, and the
# Gibbs energy and entropy of mixing per mole of solution, from the printed ln values
e3_lnb, e3_lnt = math.log(e3_x), math.log(1 - e3_x)
addd("s72-e3-lnb", e3_lnb, 4)
addd("s72-e3-lnt", e3_lnt, 4)
val.add("s72-e3-mu", sig(abs(RT25_kJ * e3_lnb), 3))                  # kJ mol-1 (text writes minus)
e3_sum = e3_x * e3_lnb + (1 - e3_x) * e3_lnt
addd("s72-e3-sum", e3_sum, 4)
val.add("s72-e3-dg", sig(abs(RT25_kJ * e3_sum), 3))                  # kJ mol-1 (text writes minus)
val.add("s72-e3-ds", sig(-R * e3_sum, 3))                            # J K-1 mol-1

# E4: CO2 dissolved in water at 25 C under 1 atm of water-saturated air, for the CO2 mole fraction of
# the standard composition of dry air (U.S. Standard Atmosphere) and for the global mean of 2025
y_co2_std = air["CO2"]
CO2_KEY = "co2_mole_fraction_2025"
val.add("s72-co2-year", CO2_KEY.rsplit("_", 1)[1])          # the year of the registry value
val.add("s72-e4-y76-ppm", f"{y_co2_std * 1e6:.0f}")
y76_pr = float(f"{y_co2_std * 1e6:.0f}") * 1e-6
y25_pr = float(f"{y_co2_2025 * 1e6:.0f}") * 1e-6
MCO2_pr = addf("s72-mco2", M["CO2"], 4)
e4 = {}
for tag, y in (("76", y76_pr), ("25", y25_pr)):
    pc = y * pdry_pr                                         # bar (from data, not from K_H)
    add_sci(f"s72-e4-p{tag}", pc, 3)
    xc = pc / KH_pr["CO2"]
    add_sci(f"s72-e4-x{tag}", xc, 2)                         # two figures, like K_H
    cc = xc * c_w_pr
    add_sci(f"s72-e4-c{tag}", cc, 3)                         # mol L-1, intermediate: guard figure
    e4[tag] = cc * MCO2_pr * 1000
    val.add(f"s72-e4-mg{tag}", sig(e4[tag], 2))
val.add("s72-e4-rise-pct", f"{100 * (y25_pr / y76_pr - 1):.0f}")

# E5: nitrogen in a diver's blood plasma (as water) at 37 C, at the surface and at 4.00 bar
T37 = 37 + 273.15                    # K; 37 degC body temperature, a chosen exercise input like e5_p
val.add("s72-e5-T", f"{T37 - 273.15:.0f}")
val.add("s72-e5-TK", f"{T37:.0f}")   # a converted temperature keeps the input's decimals (none)
KH37 = KH_at("N2", T37)
KH37_pr = add_sci("s72-e5-kh", KH37, 2)
e5_p = 4.00
val.add("s72-e5-pdepth", f"{e5_p:.2f}")
yN2_pr = addf("s72-e5-yn2", y_N2, 4)
e5 = {}
for tag, p in (("s", ATM_BAR), ("d", e5_p)):
    pn = yN2_pr * p
    val.add(f"s72-e5-pn-{tag}", sig(pn, 3))
    xn = pn / KH37_pr
    add_sci(f"s72-e5-x-{tag}", xn, 2)
    e5[tag] = xn * c_w_pr * 1000                                       # mmol L-1
    val.add(f"s72-e5-c-{tag}", sig(e5[tag], 2))
dn = e5["d"] - e5["s"]
val.add("s72-e5-dc", sig(dn, 2))                                       # mmol L-1
RTp37 = R * T37 / ATM_BAR / BAR * 1000                                 # L mol-1 at 1 atm, 37 C
val.add("s72-e5-vm", sig(RTp37, 3))
val.add("s72-e5-ml", sig(dn * 1e-3 * RTp37 * 1000, 2))                 # mL per liter of plasma
val.add("s72-e5-ratio", sig(e5_p / ATM_BAR, 3))

# E6: least work of an oxygen concentrator, per mole of O2 taken from air at 298.15 K
lnO2 = math.log(yO2_pr)
addd("s72-e6-ln", lnO2, 4)
w_o2 = RT25_kJ * abs(lnO2)
val.add("s72-e6-w", sig(w_o2, 3))
val.add("s72-e6-ratio", f"{w_air / w_o2:.0f}")

# P2: minimum of Delta_mix G for a binary, and the last part per million of an impurity
val.add("s72-p2-exp", "-6")                      # one part per million, 10^-6
val.add("s72-p2-dg", sig(RT25_kJ * math.log(2), 3))
val.add("s72-p2-lnppm", sig(abs(math.log(1e-6)), 4))
val.add("s72-p2-mu", sig(RT25_kJ * abs(math.log(1e-6)), 3))
val.add("s72-p2-ratio", f"{math.log(1e-6) / math.log(0.5):.0f}")

# P3: temperature dependence of oxygen solubility, 10.0 and 30.0 C
val.add("s72-p3-bs", f"{Hs['O2']['B']:.0f}")
P3MG = {}
for t in (10.0, 30.0):
    tag = f"{t:.0f}"
    val.add(f"s72-p3-t{tag}", f"{t:.1f}")
    T_pr = addf(f"s72-p3-T{tag}", t + 273.15, 4)      # 283.15 -> 283.2 (half up), one decimal
    ex = -Hs["O2"]["B"] * (1 / T_pr - 1 / T25)
    addd(f"s72-p3-ex{tag}", ex, 4)
    kh = KH_pr["O2"] * math.exp(ex)
    add_sci(f"s72-p3-kh{tag}", kh, 2)                                  # two figures, like K_H
    pw = addf(f"s72-p3-pw{tag}", interp_lnp(species("H2O", "vapor_pressure_curve"), t + 273.15), 3)
    po = yO2_pr * (p_atm_pr - pw)
    val.add(f"s72-p3-po{tag}", sig(po, 4))
    xo = po / kh
    add_sci(f"s72-p3-x{tag}", xo, 2)
    co = xo * c_w_pr
    add_sci(f"s72-p3-c{tag}", co, 2)
    P3MG[tag] = co * MO2_pr * 1000
    val.add(f"s72-p3-mg{tag}", sig(P3MG[tag], 2))
    val.add(f"s72-p3-meas{tag}", sig(do_measured(t), 3))
val.add("s72-p3-drop-est", f"{100 * (1 - P3MG['30'] / P3MG['10']):.0f}")

val.write()
