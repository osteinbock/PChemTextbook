"""Section 5.2 The fundamental equations and Maxwell relations: every number, the figure and its
data.

Writes compute/out/ch05_02.tex (values for the text, boxes, figure caption, alt text, long
description, exercises and solutions) and figures/ch05_02_jt.{pdf,svg,csv}.

Registry values used (registry/data.json):
  - critical constants Tc, pc of N2, CO2, H2, He: van der Waals a and b, computed here exactly as
    compute/ch01/ch01_04.py does (R rounded to 6 decimals in L bar K-1 mol-1, Tc and pc rounded
    to the two decimals that Table 1.4 prints), so that every a and b printed here equals that
    table's entry; never read from Chapter 1's \\val keys;
  - liquid densities of water and benzene at 297.15, 298.15, 299.15 K (1 bar) and at 0.5, 1.0,
    1.5 bar (298.15 K): expansion coefficient and isothermal compressibility by central
    differences, as in Section 2.5 (compute/ch02/ch02_05.py);
  - N2 and CO2 isochores at 299, 300, 301 K: internal pressure from T (dp/dT)_V - p by a central
    difference (registry derive note); no gas constant enters;
  - N2 Joule-Thomson coefficients at 1 bar, 150-700 K (jt_isobar_1bar_wide), plotted directly
    from the WebBook column (no finite differences, which the registry agent found off by about
    1 percent on the 25 K grid); the inversion temperature from jt_isobar_1bar (10 K grid) by
    linear interpolation, as in Section 2.5;
  - Cp,m at 298.15 K and 1 bar of N2, CO2, He (worked example, exercises); the Shomate Cp,m of N2
    (ideal gas, for the van der Waals curve of the figure, 150-900 K);
  - Cp,m of liquid water at 298.15 K; the normal boiling point of N2 (saturation_enthalpies);
  - the gas constant k_B N_A.
Input conditions (amounts, temperatures, volumes, pressure steps) are chosen here, once, and
reach the text through \\val like every computed result.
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
from registry import ROOT, Values, gas_constant, sig, species  # noqa: E402

R_SI = gas_constant()                  # J K-1 mol-1
R = round(R_SI / 100.0, 6)             # L bar K-1 mol-1, the value Section 1.1 prints (0.083145)
L_BAR_J = 100.0                        # 1 L bar = 100 J
T0 = 298.15                            # K, conditions of the registry data
TC_DEC, PC_DEC = 2, 2                  # decimals of Tc and pc as Table 1.4 prints them

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def sci(x, n=3):
    """x to n significant figures in e-notation for siunitx, e.g. 2.57e-4 (built on sig)."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10**e, n)
    if abs(float(m)) >= 10:            # rounding carried into the next decade
        e += 1
        m = sig(x / 10**e, n)
    return f"{m}e{e}"


def commas(text):
    """A whole number written by sig() with thousands commas, for prose (formatting.md 7)."""
    return f"{int(round(float(text))):,}"


def vdw_ab(sp):
    """van der Waals a (bar L2 mol-2) and b (L mol-1) from the critical constants, as
    compute/ch01/ch01_04.py computes them for Table 1.4."""
    Tc, pc = round(species(sp, "Tc"), TC_DEC), round(species(sp, "pc"), PC_DEC)
    return 27 * R**2 * Tc**2 / (64 * pc), R * Tc / (8 * pc)


def section14_values():
    """Values printed by Section 1.4, read only to check that a and b agree (not used in text)."""
    out = os.path.join(ROOT, "compute", "out", "ch01_04.tex")
    vals = {}
    if os.path.exists(out):
        with open(out, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("\\opchemsetval{"):
                    key, text = line.strip()[len("\\opchemsetval{"):-1].split("}{", 1)
                    vals[key] = text
    return vals


S14 = section14_values()
ab = {sp: vdw_ab(sp) for sp in ("N2", "CO2", "H2", "He")}
A_PRINT = {"N2": sig(ab["N2"][0], 5), "CO2": sig(ab["CO2"][0], 5)}     # as Table 1.4 prints
B_PRINT = {sp: sig(ab[sp][1], 3) for sp in ab}
for sp, tag in (("N2", "n2"), ("CO2", "co2"), ("He", "he"), ("H2", "h2")):
    if f"s14-tab-{tag}-b" in S14:
        assert S14[f"s14-tab-{tag}-b"] == B_PRINT[sp], (sp, S14[f"s14-tab-{tag}-b"], B_PRINT[sp])
for sp, tag in (("N2", "n2"), ("CO2", "co2")):
    if f"s14-tab-{tag}-a" in S14:
        assert S14[f"s14-tab-{tag}-a"] == A_PRINT[sp], (sp, S14[f"s14-tab-{tag}-a"], A_PRINT[sp])

val = Values("ch05_02")
val.add("s52-R-lbar", sig(R, 5))
val.add("s52-T0", "298.15")
val.add("s52-T0r", "298")
val.add("s52-p0", "1")
val.add("s52-Lbar-J", f"{L_BAR_J:.0f}")                   # 1 L bar = 100 J (definition)


# ---------------------------------------------------------------------------------------
# Liquids: alpha, kappa_T from densities (as Section 2.5), internal pressure, Maxwell slopes
# ---------------------------------------------------------------------------------------
def liquid(name):
    iso_T = species(name, "liquid_density_isobar_1bar")       # T, rho at 1 bar
    iso_p = species(name, "liquid_density_isotherm_298K")     # p, rho at 298.15 K
    assert [r["T"] for r in iso_T] == [297.15, 298.15, 299.15]
    assert [r["p"] for r in iso_p] == [0.5, 1.0, 1.5]
    rho0 = iso_T[1]["rho"]                                    # mol L-1
    alpha = -(iso_T[2]["rho"] - iso_T[0]["rho"]) / (iso_T[2]["T"] - iso_T[0]["T"]) / rho0
    kappa = (iso_p[2]["rho"] - iso_p[0]["rho"]) / (iso_p[2]["p"] - iso_p[0]["p"]) / rho0  # bar-1
    return alpha, kappa, 1.0 / rho0                            # K-1, bar-1, L mol-1


a_w, k_w, Vm_w = liquid("H2O")
a_b, k_b, Vm_b = liquid("C6H6")
assert abs(a_w - 2.57261e-4) < 1e-8 and abs(k_w - 4.52438e-5) < 1e-9     # as Section 2.5
P0 = 1.0
therm_w = T0 * a_w / k_w                  # T (dp/dT)_V in bar
pi_w = therm_w - P0                       # internal pressure, bar
pi_b = T0 * a_b / k_b - P0
assert abs(pi_w - 1694) < 1 and abs(pi_b - 3735) < 1                     # registry agent's values
val.add("s52-w-alpha", sci(a_w))
val.add("s52-w-kappa", sci(k_w))
val.add("s52-w-ratio", sig(a_w / k_w, 4))                 # bar K-1, as Section 2.5 prints it
val.add("s52-w-therm", sig(therm_w, 4))
val.add("s52-w-pi", sig(pi_w, 4))
assert float(sig(therm_w, 4)) - P0 == float(sig(pi_w, 4))   # printed subtraction holds
# (dS/dV)_T = (dp/dT)_V = alpha/kappa_T for water, in J K-1 cm-3 (1 bar = 0.1 J cm-3)
val.add("s52-w-dsdv", sig(a_w / k_w * 0.1, 3))

# nitrogen gas at 298.15 K and 1 bar: a/Vm^2 with the ideal-gas molar volume
a_n2, b_n2 = ab["N2"]
Vm_n2 = R * T0 / P0
pi_n2_gas = a_n2 / Vm_n2**2
val.add("s52-n2-Vm", sig(Vm_n2, 4))
val.add("s52-n2-pigas", sig(pi_n2_gas, 3))
val.add("s52-pi-ratio", commas(sig(pi_w / pi_n2_gas, 2)))  # about 760,000

# (dH/dp)_T = V(1 - T alpha) for water, per mole; 1 cm3 bar = 0.1 J
Vm_w_cm3 = Vm_w * 1000
dHdp_w = Vm_w_cm3 * (1 - T0 * a_w) * 0.1                  # J mol-1 bar-1
val.add("s52-w-Vm", sig(Vm_w_cm3, 4))
val.add("s52-w-Talpha", sig(T0 * a_w, 3))
val.add("s52-w-dHdp", sig(dHdp_w, 3))
val.add("s52-w-Vm-J", sig(Vm_w_cm3 * 0.1, 3))             # V_m in J mol-1 bar-1

# free expansion of 1.00 mol ideal gas to twice its volume at 298 K: T dS and p dV summed
fe_n = 1.00
fe_TdS = fe_n * R_SI * T0 * math.log(2.0) / 1000          # kJ, equal to nRT ln 2
val.add("s52-fe-n", "1.00")
val.add("s52-fe-TdS", sig(fe_TdS, 3))

# liquid water throttled: mu_JT = Vm (T alpha - 1)/Cp,m, and a 100 bar pressure drop
cp_w0 = species("H2O", "cp_liquid_298K_1bar")
wjt_mu = (Vm_w_cm3 * 0.1) * (T0 * a_w - 1) / cp_w0       # K bar-1
wjt_dp = -100.0
val.add("s52-wjt-mu", sig(wjt_mu, 3))
val.add("s52-wjt-dp", "100")
val.add("s52-wjt-dT", sig(wjt_mu * wjt_dp, 2))
assert wjt_mu < 0

# adiabatic compression of water: (dT/dp)_S = (dV/dS)_p = T alpha Vm / Cp,m (alpha constant)
cp_w = species("H2O", "cp_liquid_298K_1bar")
ad_slope = T0 * a_w * (Vm_w_cm3 * 0.1) / cp_w           # K bar-1 (Vm in J bar-1 mol-1)
ad_dp = 1.00e3                                            # bar
val.add("s52-ad-slope", sci(ad_slope, 3))
val.add("s52-ad-dp", "1.00e3")
val.add("s52-ad-dT", sig(ad_slope * ad_dp, 2))
val.add("s52-w-cp", sig(cp_w, 4))

# Cp,m - CV,m = T Vm alpha^2 / kappa_T for liquid water (text) and benzene (exercise)
dC_w = T0 * (Vm_w_cm3 * 0.1) * a_w**2 / k_w               # J K-1 mol-1
dC_b = T0 * (Vm_b * 1000 * 0.1) * a_b**2 / k_b
val.add("s52-w-dC", sig(dC_w, 3))
val.add("s52-w-dC-pct", sig(100 * dC_w / cp_w, 2))

# isothermal expansion of 1.00 mol N2 (van der Waals) from 1.00 L to 10.0 L: Delta U
du_n, du_Vi, du_Vf = 1.00, 1.00, 10.0
du_Lbar = du_n**2 * a_n2 * (1 / du_Vi - 1 / du_Vf)
val.add("s52-du-n", "1.00")
val.add("s52-du-Vi", "1.00")
val.add("s52-du-Vf", "10.0")
val.add("s52-du-bracket", sig(1 / du_Vi - 1 / du_Vf, 3))
val.add("s52-du-Lbar", sig(du_Lbar, 3))
val.add("s52-du-J", sig(du_Lbar * L_BAR_J, 3))
assert sig(float(A_PRINT["N2"]) * 0.9, 3) == sig(du_Lbar, 3)

# ---------------------------------------------------------------------------------------
# Internal pressure of real gases from isochores (300 K): T (dp/dT)_V - p against a/Vm^2
# ---------------------------------------------------------------------------------------
def isochore(sp, rho):
    rows = {r["T"]: r["p"] for r in species(sp, "isochores_300K") if r["rho"] == rho}
    dpdT = (rows[301.0] - rows[299.0]) / 2.0
    return rows[300.0], dpdT, 300.0 * dpdT - rows[300.0], rows


p_n2, dpdT_n2, pi_n2, _ = isochore("N2", 10.0)
p_co2, dpdT_co2, pi_co2, _ = isochore("CO2", 4.0)
assert abs(pi_n2 - 132.755) < 0.01 and abs(pi_co2 - 100.771) < 0.01     # registry agent
vdw_pi_n2 = a_n2 * 10.0**2
vdw_pi_co2 = ab["CO2"][0] * 4.0**2
val.add("s52-iso-T", "300")
val.add("s52-iso-n2-rho", "10.0")
val.add("s52-iso-n2-p", sig(p_n2, 4))
val.add("s52-iso-n2-dpdT", sig(dpdT_n2, 5))            # five figures: 300 x slope gives therm
val.add("s52-iso-n2-therm", sig(300.0 * dpdT_n2, 4))
assert sig(300.0 * float(sig(dpdT_n2, 5)), 4) == sig(300.0 * dpdT_n2, 4)
val.add("s52-iso-n2-pi", sig(pi_n2, 4))
val.add("s52-iso-n2-vdw", sig(vdw_pi_n2, 4))
val.add("s52-iso-n2-pct", sig(100 * abs(vdw_pi_n2 / pi_n2 - 1), 1))
assert abs(float(sig(300.0 * dpdT_n2, 4)) - float(sig(p_n2, 4)) - float(sig(pi_n2, 4))) < 0.051
val.add("s52-iso-co2-rho", "4.00")
val.add("s52-iso-co2-pi", sig(pi_co2, 3))
val.add("s52-iso-co2-vdw", sig(vdw_pi_co2, 3))
val.add("s52-co2-Tc", sig(round(species("CO2", "Tc"), TC_DEC), 5))

# ---------------------------------------------------------------------------------------
# Worked example: van der Waals Joule-Thomson coefficient of N2 at 298.15 K, low pressure
# mu_JT = (2a/RT - b)/Cp,m ; inversion temperature 2a/(Rb)
# ---------------------------------------------------------------------------------------
cp_n2 = species("N2", "cp_298K_1bar")
mu_n2_meas = species("N2", "jt_coefficient_298K_1bar")


def mu_vdw(T, a, b, cp):
    """Low-pressure van der Waals Joule-Thomson coefficient in K bar-1 (1 L = 100 J bar-1)."""
    return (2 * a / (R * T) - b) * L_BAR_J / cp


term_n2 = 2 * a_n2 / (R * T0)
mu_n2 = mu_vdw(T0, a_n2, b_n2, cp_n2)
Tinv_vdw_n2 = 2 * a_n2 / (R * b_n2)
TB_vdw_n2 = a_n2 / (R * b_n2)
val.add("s52-ex-a", A_PRINT["N2"])
val.add("s52-ex-b", B_PRINT["N2"])
val.add("s52-ex-cp", sig(cp_n2, 4))
val.add("s52-ex-term", sig(term_n2, 4))
val.add("s52-ex-diff", sig(term_n2 - b_n2, 3))
val.add("s52-ex-diffJ", sig((term_n2 - b_n2) * L_BAR_J, 3))   # J bar-1 mol-1
assert sig(float(sig((term_n2 - b_n2) * L_BAR_J, 3)) / float(sig(cp_n2, 4)), 3) == sig(mu_n2, 3)
val.add("s52-ex-mu", sig(mu_n2, 3))
val.add("s52-ex-Tinv", sig(Tinv_vdw_n2, 3))
val.add("s52-ex-TB", sig(TB_vdw_n2, 3))
val.add("s52-ex-mu-meas", sig(mu_n2_meas, 3))
# printed steps reproduce: 0.1103 - 0.0386 = 0.0717; 100 x 0.0717 / 29.17 = 0.246
assert sig(float(sig(term_n2, 4)) - float(B_PRINT["N2"]), 3) == sig(term_n2 - b_n2, 3)
assert sig(100 * float(sig(term_n2 - b_n2, 3)) / float(sig(cp_n2, 4)), 3) == sig(mu_n2, 3)
assert sig(2 * float(A_PRINT["N2"]) / (R * float(B_PRINT["N2"])), 3) == sig(Tinv_vdw_n2, 3)
assert sig(Tinv_vdw_n2 / 2, 3) == sig(TB_vdw_n2, 3)


def inversion(g):
    """Measured inversion temperature at 1 bar, interpolated as in Section 2.5."""
    data = species(g, "jt_isobar_1bar")
    for r0, r1 in zip(data, data[1:]):
        if r0["mu_JT"] > 0 >= r1["mu_JT"]:
            return r0["T"] + r0["mu_JT"] * (r1["T"] - r0["T"]) / (r0["mu_JT"] - r1["mu_JT"])
    raise ValueError(g)


Tinv_meas = {g: inversion(g) for g in ("N2", "H2", "He")}
assert abs(Tinv_meas["N2"] - 607.33) < 0.01
val.add("s52-n2-Tinv", f"{Tinv_meas['N2']:.0f}")          # whole kelvins, as Section 2.5
val.add("s52-ex-mu-pct", sig(100 * (mu_n2 / mu_n2_meas - 1), 2))
val.add("s52-ex-Tinv-pct", sig(100 * (Tinv_vdw_n2 / Tinv_meas["N2"] - 1), 2))

# Your turn: carbon dioxide at 298.15 K
a_co2, b_co2 = ab["CO2"]
cp_co2 = species("CO2", "cp_298K_1bar")
mu_co2 = mu_vdw(T0, a_co2, b_co2, cp_co2)
val.add("s52-yt-a", A_PRINT["CO2"])
val.add("s52-yt-b", B_PRINT["CO2"])
val.add("s52-yt-cp", sig(cp_co2, 4))
val.add("s52-yt-mu", sig(mu_co2, 3))
val.add("s52-yt-mu-meas", sig(species("CO2", "jt_coefficient_298K_1bar"), 3))
val.add("s52-yt-Tinv", sig(2 * a_co2 / (R * b_co2), 3))

# ---------------------------------------------------------------------------------------
# Figure: mu_JT of N2 at 1 bar, measured (WebBook column) and the van der Waals estimate
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def cp_shomate(sp, T):
    """Ideal-gas Cp,m (J K-1 mol-1) from the registry's Shomate coefficients."""
    for c in species(sp, "cp_shomate"):
        if c["T_min"] <= T <= c["T_max"]:
            t = T / 1000.0
            return c["A"] + c["B"] * t + c["C"] * t**2 + c["D"] * t**3 + c["E"] / t**2
    raise ValueError(T)


meas = species("N2", "jt_isobar_1bar_wide")
T_meas = np.array([r["T"] for r in meas])
mu_meas = np.array([r["mu_JT"] for r in meas])
T_line = np.linspace(150.0, 900.0, 301)
mu_line = np.array([mu_vdw(T, a_n2, b_n2, cp_shomate("N2", T)) for T in T_line])
XMIN, XMAX, YMIN, YMAX = 125.0, 900.0, -0.1, 0.85

fig, ax = plt.subplots(figsize=(3.25, 2.7))
ax.axhline(0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot(T_line, mu_line, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.plot(T_meas, mu_meas, "o", mfc="white", mec=GARNET, mew=1.0, ms=3.8, ls="none")
# inversion temperatures on the zero line, labeled directly
# (a filled triangle, so that it stays distinct from the open circle at 600 K beside it)
ax.plot([Tinv_meas["N2"]], [0], "v", color=GARNET, ms=6.0, zorder=5)
ax.plot([Tinv_vdw_n2], [0], "s", color=BLUE, ms=4.5, zorder=5)
ax.annotate(f"{Tinv_meas['N2']:.0f} K", xy=(Tinv_meas["N2"], 0), xytext=(500, -0.06),
            fontsize=8, color=GARNET, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=GARNET, lw=0.6, shrinkA=1, shrinkB=4))
ax.annotate(f"{sig(Tinv_vdw_n2, 3)} K", xy=(Tinv_vdw_n2, 0), xytext=(790, 0.10),
            fontsize=8, color=BLUE, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6, shrinkA=1, shrinkB=3.5))
ax.text(190, 0.615, "measured", color=GARNET, fontsize=8, ha="left", va="center")
ax.text(380, 0.27, "van der Waals", color=BLUE, fontsize=8, ha="left", va="center")
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_xlabel(r"Temperature, $T$/K")
ax.set_ylabel(r"Joule–Thomson coefficient, $\mu_\mathrm{JT}$/(K bar$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch05_02_jt." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch05_02_jt.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Temperature/K", "Measured Joule–Thomson coefficient/(K bar−1)",
                "Van der Waals Joule–Thomson coefficient/(K bar−1)"])
    for T in range(150, 901, 25):
        m = [r["mu_JT"] for r in meas if r["T"] == T]
        w.writerow([f"{T}", f"{m[0]:.4f}" if m else "no data",
                    f"{mu_vdw(T, a_n2, b_n2, cp_shomate('N2', T)):.4f}"])
    # v2 (PC-833): the two inversion markers of the figure, at the precision of their labels
    w.writerow([f"{Tinv_meas['N2']:.0f} (measured inversion temperature, filled triangle)",
                "0", "no data"])
    w.writerow([f"{sig(Tinv_vdw_n2, 3)} (van der Waals inversion temperature, filled square)",
                "no data", "0"])

# where the van der Waals curve crosses the measured points (linear between grid rows)
gap = np.array([mu_vdw(T, a_n2, b_n2, cp_shomate("N2", T)) for T in T_meas]) - mu_meas
i_x = int(np.where(np.diff(np.sign(gap)) > 0)[0][0])
T_cross = T_meas[i_x] - gap[i_x] * (T_meas[i_x + 1] - T_meas[i_x]) / (gap[i_x + 1] - gap[i_x])
val.add("s52-f-Tcross", f"{round(T_cross, -1):.0f}")
mu150_meas = mu_meas[0]
mu150_vdw = mu_vdw(150.0, a_n2, b_n2, cp_shomate("N2", 150.0))
mu300_meas = [r["mu_JT"] for r in meas if r["T"] == 300.0][0]
mu300_vdw = mu_vdw(300.0, a_n2, b_n2, cp_shomate("N2", 300.0))
val.add("s52-f-Tmin", f"{T_meas[0]:.0f}")
val.add("s52-f-Tmax", f"{XMAX:.0f}")
val.add("s52-f-Tmeasmax", f"{T_meas[-1]:.0f}")
val.add("s52-f-mu150-meas", sig(mu150_meas, 2))
val.add("s52-f-mu150-vdw", sig(mu150_vdw, 2))
val.add("s52-f-mu300-meas", sig(mu300_meas, 2))
val.add("s52-f-mu300-vdw", sig(mu300_vdw, 2))
val.add("s52-f-alt", (
    "Graph of the Joule–Thomson coefficient of nitrogen against temperature: the van der Waals "
    f"estimate changes sign at {sig(Tinv_vdw_n2, 3)} K, the measured values at "
    f"{Tinv_meas['N2']:.0f} K."))
val.add("s52-f-long", (
    f"The horizontal axis shows temperature from {XMIN:.0f} to {XMAX:.0f} K and the vertical "
    f"axis the Joule–Thomson coefficient of nitrogen at 1 bar from −0.1 to {YMAX:.2f} K per "
    f"bar, with a dotted line at zero. Open circles, the measured values every 25 K from "
    f"{T_meas[0]:.0f} to {T_meas[-1]:.0f} K, fall steeply from {sig(mu150_meas, 2)} K per bar at "
    f"{T_meas[0]:.0f} K to {sig(mu300_meas, 2)} K per bar at 300 K and then flatten, crossing zero at "
    f"{Tinv_meas['N2']:.0f} K, marked with a filled triangle. The dashed van der Waals curve "
    f"starts lower, at {sig(mu150_vdw, 2)} K per bar, crosses the measured points near {round(T_cross, -1):.0f} K, "
    f"lies slightly above them at 300 K with {sig(mu300_vdw, 2)} K per bar, and falls more "
    f"slowly at high temperature, crossing zero only at {sig(Tinv_vdw_n2, 3)} K, marked with a "
    f"filled square."))
assert mu150_vdw < mu150_meas and mu300_vdw > mu300_meas

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E free expansion of argon (ideal gas), 0.500 mol at 300 K, volume tripled: q, w, Delta U zero;
# the integrals of T dS and p dV between the same states are both nRT ln 3
e0_n, e0_T, e0_f = 0.500, 300.0, 3.0
e0_ln = math.log(e0_f)
e0_dS = e0_n * R_SI * e0_ln                               # J K-1
e0_TdS = e0_T * e0_dS / 1000                              # kJ
val.add("s52-e0-n", "0.500")
val.add("s52-e0-T", "300")
val.add("s52-e0-f", "3")
val.add("s52-e0-ln", sig(e0_ln, 4))
val.add("s52-e0-dS", sig(e0_dS, 3))
val.add("s52-e0-TdS", sig(e0_TdS, 3))
assert sig(e0_n * float(sig(R_SI, 5)) * float(sig(e0_ln, 4)), 3) == sig(e0_dS, 3)
assert sig(e0_T * float(sig(e0_dS, 3)) / 1000, 3) == sig(e0_TdS, 3)

# E entropy of an isothermal van der Waals expansion: CO2, 1.00 mol, 1.00 L -> 10.0 L, 300 K
e3_n, e3_Vi, e3_Vf = 1.00, 1.00, 10.0
e3_Vi_free, e3_Vf_free = e3_Vi - e3_n * b_co2, e3_Vf - e3_n * b_co2
dS_vdw = e3_n * R_SI * math.log(e3_Vf_free / e3_Vi_free)
dS_id = e3_n * R_SI * math.log(e3_Vf / e3_Vi)
val.add("s52-e3-n", "1.00")
val.add("s52-e3-Vi", "1.00")
val.add("s52-e3-Vf", "10.0")
val.add("s52-e3-T", "300")
val.add("s52-e3-R", sig(R_SI, 5))
val.add("s52-e3-Vifree", sig(e3_Vi_free, 4))
val.add("s52-e3-Vffree", sig(e3_Vf_free, 4))
val.add("s52-e3-ratio", sig(e3_Vf_free / e3_Vi_free, 4))
val.add("s52-e3-dS", sig(dS_vdw, 4))
val.add("s52-e3-dSid", sig(dS_id, 4))
val.add("s52-e3-ln", sig(math.log(e3_Vf_free / e3_Vi_free), 4))
val.add("s52-e3-lnid", sig(math.log(e3_Vf / e3_Vi), 5))
val.add("s52-e3-b", B_PRINT["CO2"])
assert sig(R_SI * float(sig(math.log(e3_Vf_free / e3_Vi_free), 4)), 4) == sig(dS_vdw, 4)
assert sig(R_SI * float(sig(math.log(e3_Vf / e3_Vi), 5)), 4) == sig(dS_id, 4)
val.add("s52-e3-diff", sig(dS_vdw - dS_id, 2))

# E energy of the same expansion: Delta U = n^2 a (1/Vi - 1/Vf)
dU_Lbar = e3_n**2 * a_co2 * (1 / e3_Vi - 1 / e3_Vf)
val.add("s52-e4-bracket", sig(1 / e3_Vi - 1 / e3_Vf, 3))
val.add("s52-e4-dU-Lbar", sig(dU_Lbar, 3))
val.add("s52-e4-dU", sig(dU_Lbar * L_BAR_J, 3))
# work and heat on the reversible isothermal path: q = T dS, w = dU - q
q_rev = 300.0 * dS_vdw
val.add("s52-e4-q", sig(q_rev / 1000, 3))                 # kJ
val.add("s52-e4-w", sig((dU_Lbar * L_BAR_J - q_rev) / 1000, 3))
val.add("s52-e4-dU-kJ", sig(dU_Lbar * L_BAR_J / 1000, 3))
val.add("s52-e4-w-mag", sig(abs(dU_Lbar * L_BAR_J - q_rev) / 1000, 3))
val.add("s52-cm3bar-J", "0.1")                            # 1 cm3 bar = 0.1 J (definition)

# E water compressed isothermally by 1.00e3 bar (deep ocean), alpha and Vm constant
e5_dp = 1.00e3                                            # bar
# chapter editor 2026-11-12 (flag C10): alpha printed to three figures, as Table 2.x of
# Section 2.5 prints it, and the answer computed from the printed inputs
e5_alpha = float(sci(a_w, 3))                             # 2.57e-4 K-1
e5_VmJ = float(sig(Vm_w_cm3 * 0.1, 4))                    # J bar-1 mol-1
dS_m = -e5_alpha * e5_VmJ * e5_dp                         # J K-1 mol-1
val.add("s52-e5-dp", "1.00e3")
val.add("s52-e5-alpha", sci(a_w, 3))
val.add("s52-e5-VmJ", sig(Vm_w_cm3 * 0.1, 4))
val.add("s52-e5-dS", sig(dS_m, 3))
# the exercise states 298 K (s52-T0r), so the solution multiplies by 298 K and the printed dS
e5_q = 298.0 * float(sig(dS_m, 3))
val.add("s52-e5-q", sig(e5_q, 3))
val.add("s52-e5-q-mag", sig(abs(e5_q), 3))

# E Cp,m - CV,m = T Vm alpha^2 / kappa_T for benzene (kappa in bar-1, Vm in J bar-1 mol-1)
val.add("s52-e6-b-dC", sig(dC_b, 3))
val.add("s52-e6-b-Vm", sig(Vm_b * 1000, 4))
val.add("s52-e6-b-VmJ", sig(Vm_b * 1000 * 0.1, 4))
val.add("s52-e6-b-alpha", sci(a_b, 4))
val.add("s52-e6-b-kappa", sci(k_b, 3))
val.add("s52-e6-w-alpha", sci(a_w, 3))
val.add("s52-e6-alpha-ratio", sig(a_b / a_w, 2))
val.add("s52-e6-alpha2-ratio", sig((a_b / a_w)**2, 2))
val.add("s52-e6-Vm-ratio", sig(Vm_b / Vm_w, 2))
val.add("s52-e6-k-ratio", sig(k_b / k_w, 2))
val.add("s52-e6-dC-ratio", sig(dC_b / dC_w, 2))
assert sig(T0 * float(sig(Vm_b * 100, 4)) * float(sci(a_b, 4))**2 / float(sci(k_b, 3)), 3) \
    == sig(dC_b, 3)

# E a gas with repulsions only, p (Vm - b) = RT: mu_JT = -b/Cp,m, helium at 298 K
b_he = ab["He"][1]
cp_he = species("He", "cp_298K_1bar")
mu_he_hs = -b_he * L_BAR_J / cp_he
val.add("s52-e7-b", B_PRINT["He"])
val.add("s52-e7-bJ", sig(float(B_PRINT["He"]) * L_BAR_J, 3))   # J bar-1 mol-1
val.add("s52-e7-cp", sig(cp_he, 4))
val.add("s52-e7-mu", sig(mu_he_hs, 3))
val.add("s52-e7-mu-meas", sig(species("He", "jt_coefficient_298K_1bar"), 3))
assert sig(-100 * float(B_PRINT["He"]) / float(sig(cp_he, 4)), 3) == sig(mu_he_hs, 3)

# P van der Waals inversion temperatures of H2 and He, 27 Tc / 4, against measured; N2 boils
for sp, tag in (("H2", "h2"), ("He", "he")):
    Tc_print = round(species(sp, "Tc"), TC_DEC)
    a_, b_ = ab[sp]
    Ti = 2 * a_ / (R * b_)
    assert abs(Ti - 27 * Tc_print / 4) < 1e-9
    val.add(f"s52-p2-{tag}-Tc", f"{Tc_print:.2f}")
    val.add(f"s52-p2-{tag}-Tinv", sig(Ti, 3))
    val.add(f"s52-p2-{tag}-meas", f"{Tinv_meas[sp]:.0f}")
    # percentage from the printed temperatures, so that a student checking it gets the same
    Ti_print, meas_print = float(sig(Ti, 3)), float(f"{Tinv_meas[sp]:.0f}")
    val.add(f"s52-p2-{tag}-pct", sig(100 * abs(Ti_print / meas_print - 1), 2))
T_nbp_n2 = species("N2", "saturation_enthalpies")[0]["T"]
val.add("s52-p2-n2-Tb", sig(T_nbp_n2, 3))

# P internal pressure from two isochores: N2 at 4.00 mol/L and CO2 at 2.00 mol/L, 300 K
for sp, tag, rho in (("N2", "n2", 4.0), ("CO2", "co2", 2.0)):
    p300, dpdT, pi, rows = isochore(sp, rho)
    vdw = ab[sp][0] * rho**2
    if sp == "CO2":                                       # ratio of this problem's own values
        val.add("s52-p3-co2-ratio", sig(float(f"{pi:.2f}") / float(f"{vdw:.2f}"), 2))
        assert sig(float(f"{pi:.2f}") / float(f"{vdw:.2f}"), 2) == sig(pi / vdw, 2)
        # v2 (PC-766): the solution states the shortfall as a percentage of part (a)
        val.add("s52-p3-co2-pct", sig(100 * (1 - vdw / pi), 2))
    val.add(f"s52-p3-{tag}-rho", f"{rho:.2f}")
    # pressures to 0.1 mbar so that the printed difference gives the printed slope
    val.add(f"s52-p3-{tag}-p299", f"{rows[299.0]:.4f}")
    val.add(f"s52-p3-{tag}-p300", f"{rows[300.0]:.2f}")
    val.add(f"s52-p3-{tag}-p301", f"{rows[301.0]:.4f}")
    val.add(f"s52-p3-{tag}-dp", f"{rows[301.0] - rows[299.0]:.4f}")
    val.add(f"s52-p3-{tag}-dpdT", f"{dpdT:.4f}")
    val.add(f"s52-p3-{tag}-therm", f"{300.0 * dpdT:.2f}")
    val.add(f"s52-p3-{tag}-pi", f"{pi:.2f}")
    val.add(f"s52-p3-{tag}-vdw", f"{vdw:.2f}")
    val.add(f"s52-p3-{tag}-Vm", sig(1 / rho, 3))
    val.add(f"s52-p3-{tag}-a", A_PRINT[sp])
    assert abs(float(f"{rows[301.0]:.4f}") - float(f"{rows[299.0]:.4f}")
               - float(f"{rows[301.0] - rows[299.0]:.4f}")) < 1e-9
    assert f"{float(f'{rows[301.0] - rows[299.0]:.4f}') / 2:.4f}" == f"{dpdT:.4f}"
    assert abs(float(f"{300.0 * dpdT:.2f}") - float(f"{rows[300.0]:.2f}") - float(f"{pi:.2f}")) < 0.0051
val.add("s52-p3-T1", "299")
val.add("s52-p3-T2", "301")
val.add("s52-p3-dT", "2")
val.add("s52-p3-co2-Tc", sig(round(species("CO2", "Tc"), TC_DEC), 5))
val.add("s52-p3-n2-Tc", sig(round(species("N2", "Tc"), TC_DEC), 5))

# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("water pi %.2f therm %.2f ; benzene pi %.2f" % (pi_w, therm_w, pi_b))
print("N2 iso pi %.3f vdw %.3f ; CO2 iso pi %.3f vdw %.3f" % (pi_n2, vdw_pi_n2, pi_co2, vdw_pi_co2))
print("mu vdw N2 %.4f meas %.4f ; Tinv vdw %.1f meas %.2f" % (mu_n2, mu_n2_meas, Tinv_vdw_n2,
                                                            Tinv_meas["N2"]))
for k, t in val.items:                     # ASCII only: the Windows console is not UTF-8
    print(k, t.encode("ascii", "replace").decode("ascii"))
