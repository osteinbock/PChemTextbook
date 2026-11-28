"""Section 6.4 Drops, bubbles, and capillary rise: every number, the nucleation figure and its data.

Writes compute/out/ch06_04.tex (values for the text, table, boxes, exercises, solutions, alt
text and long descriptions) and figures/ch06_04_nucleation.{pdf,svg,csv}. The capillary
schematic is TikZ (figures/src/ch06_04_capillary.tex) and carries no numbers.

Registry inputs: surface tension of water (IAPWS R1-76(2014) equation), of ethanol, n-hexane
and mercury (Jasper 1972 fits, gamma = a - b t) and of benzene (Jasper table, mean of the 20 and
30 degC rows, as the registry's 'derive' note says); water's molar mass, liquid density at
298.15 K and 1 bar, saturation enthalpies (vapor pressure and enthalpy of vaporization at
298.15 K, normal boiling point) and vapor-pressure table (275-645 K); mercury's molar mass and
molar volume at 298.15 K; contact angles of water and mercury on clean glass; g_n; k_B, N_A;
the standard atmosphere. Chosen inputs (radii, supersaturations, heights, the fraction of
neighbors a surface molecule lacks) are set here, once, and named as chosen in the text.

Rule for worked steps: where the text prints the inputs of a step, the result is computed from
the printed (rounded) inputs, so a reader who repeats the step gets the printed result.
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
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

val = Values("ch06_04")
FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)


def num(text):
    """The float a printed string stands for."""
    return float(text)


def fix(x, d):
    """x with d decimal places, as printed."""
    return f"{x:.{d}f}"


def sci(x, n=3):
    """x to n significant figures in LaTeX scientific notation (math mode), e.g. 8.23\\times10^{5};
    returns (latex, float of the printed value)."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10**e, n)
    if num(m) >= 10:                       # rounding carried to the next decade
        e += 1
        m = sig(x / 10**e, n)
    return f"{m}\\times10^{{{e}}}", num(m) * 10**e


def commas(text):
    """Thousands commas for a plain integer string in alt text or a long description."""
    return f"{int(text):,}" if text.lstrip("-").isdigit() and abs(int(text)) >= 10000 else text


# ---------------------------------------------------------------------------------------
# Registry values
# ---------------------------------------------------------------------------------------
R_exact = gas_constant()                         # J K-1 mol-1
kB = const("k_B")                                # J K-1
NA = const("N_A")                                # mol-1
g_n = DATA["standards"]["g_n"]["value"]          # m s-2
ATM = DATA["standards"]["atm"]["value"]          # Pa
BAR = DATA["standards"]["bar"]["value"]          # Pa

iapws = species("H2O", "surface_tension_iapws")[0]


def gamma_water(T):
    """Surface tension of water, mN m-1 (IAPWS R1-76(2014))."""
    tau = 1 - T / iapws["Tc"]
    return iapws["B"] * tau**iapws["mu"] * (1 + iapws["b"] * tau)


M_w = species("H2O", "molar_mass")                       # g mol-1
rho_w_amount = [r for r in species("H2O", "liquid_states_1bar") if r["T"] == 298.15][0]["rho"]
rho_w = rho_w_amount * M_w                               # g L-1 = kg m-3
Vm_w = M_w / rho_w * 1e-3                                # m3 mol-1
sat = species("H2O", "saturation_enthalpies")
sat298 = [r for r in sat if r["T"] == 298.15][0]
satTb = [r for r in sat if abs(r["p"] - 1.01325) < 1e-9][0]
vp_rows = sorted(species("H2O", "vapor_pressure_curve"), key=lambda r: r["T"])

M_hg = species("Hg", "molar_mass")
Vm_hg = species("Hg", "Vm_298_l")                        # cm3 mol-1
rho_hg = M_hg / Vm_hg * 1000                             # kg m-3
theta_hg = species("Hg", "contact_angle_glass")          # degree
theta_w = species("H2O", "contact_angle_clean_glass")    # degree


def jasper_fit(sp, t):
    e = DATA["species"][sp]["surface_tension_jasper"]
    return e["a"] - e["b"] * t


def jasper_row(sp, t):
    return [r for r in species(sp, "surface_tension_jasper") if r["t"] == t][0]["gamma"]


def p_sat(T):
    """Vapor pressure of water (bar) from the registry table: ln p linear in 1/T between rows."""
    for a, b in zip(vp_rows, vp_rows[1:]):
        if a["T"] <= T <= b["T"]:
            x = (1 / T - 1 / a["T"]) / (1 / b["T"] - 1 / a["T"])
            return math.exp(math.log(a["p"]) + x * (math.log(b["p"]) - math.log(a["p"])))
    raise ValueError(T)


def bisect(f, lo, hi, tol=1e-9):
    flo = f(lo)
    assert flo * f(hi) < 0
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if flo * f(mid) <= 0:
            hi = mid
        else:
            lo, flo = mid, f(mid)
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------------------
# Printed inputs. The registry rows (density, saturation data) are at 298.15 K; the text
# prints 298 K, and every temperature-dependent result (gamma, RT, k_B T) is computed at the
# printed 298 K, so printed results follow from the printed input (editor, 2026-11-12).
# Chosen radii written with two figures (1.0 mm, 0.50 um, 10 nm) give results to two figures.
# ---------------------------------------------------------------------------------------
T_REG = 298.15
T = num(fix(T_REG, 0))                           # 298 K
val.add("s64-T", fix(T, 0))
g_w_txt = fix(gamma_water(T), 1)                # 72.0 mN m-1
val.add("s64-gw", g_w_txt)
gw = num(g_w_txt) * 1e-3                         # N m-1, as printed
rho_w_txt = sig(rho_w, 4)                        # 997.0 kg m-3
val.add("s64-rhow", rho_w_txt)
rw = num(rho_w_txt)
Vm_txt = sig(Vm_w * 1e6, 4)                      # 18.07 cm3 mol-1
val.add("s64-Vmw", Vm_txt)
Vm = num(Vm_txt) * 1e-6
g_txt = sig(g_n, 4)                              # 9.807 m s-2
val.add("s64-g", g_txt)
g = num(g_txt)
R_txt = sig(R_exact, 4)                          # 8.314
val.add("s64-R", R_txt)
RT_txt = sig(num(R_txt) * T, 4)                  # 2479 J mol-1
val.add("s64-RT", RT_txt)
RT = num(RT_txt)
kT_zJ_txt = sig(kB * T * 1e21, 3)                # 4.12 zJ
val.add("s64-kT", kT_zJ_txt)
kT = num(kT_zJ_txt) * 1e-21
val.add("s64-kT-tex", sci(kB * T, 3)[0])                  # 4.12\times10^{-21} (J)
assert abs(sci(kB * T, 3)[1] - kT) < 1e-30

# ---------------------------------------------------------------------------------------
# Surface tension: table of five liquids at 298 K, water's temperature dependence
# ---------------------------------------------------------------------------------------
tab = {
    "hexane": jasper_fit("C6H14", 25),
    "ethanol": jasper_fit("C2H5OH", 25),
    "benzene": 0.5 * (jasper_row("C6H6", 20) + jasper_row("C6H6", 30)),
    "water": gamma_water(T),
    "mercury": jasper_row("Hg", 25),
}
for k, v in tab.items():
    val.add(f"s64-tab-{k}", fix(v, 1))
assert tab["hexane"] < tab["ethanol"] < tab["benzene"] < tab["water"] < tab["mercury"]
val.add("s64-hg-water-ratio", sig(num(fix(tab["mercury"], 1)) / num(fix(tab["water"], 1)), 2))
T_tp = DATA["standards"]["T_triple_water"]["value"]
val.add("s64-T-tp", fix(T_tp, 2))
val.add("s64-gw-tp", fix(gamma_water(T_tp), 1))
val.add("s64-T-373", fix(373.15, 0))
val.add("s64-gw-373", fix(gamma_water(373.15), 1))
# critical temperature as 1.4 and 6.1 print it, from the same registry key (chapter editor, C4)
assert abs(iapws["Tc"] - species("H2O", "Tc")) < 1e-6
val.add("s64-Tc", fix(species("H2O", "Tc"), 2))
slope = (gamma_water(T + 0.5) - gamma_water(T - 0.5))
val.add("s64-gw-slope", sig(-slope, 2))
# a water molecule's share: per-molecule numbers are not used in the text

# ---------------------------------------------------------------------------------------
# Laplace pressure of water drops at 298 K
# ---------------------------------------------------------------------------------------
dp_1mm = 2 * gw / 1e-3                            # Pa
val.add("s64-lap-r1", "1.0")                      # mm, chosen
val.add("s64-lap-dp1", sig(dp_1mm / 1000, 2))     # kPa (two figures, as the radius)
val.add("s64-lap-r2", "1.0")                      # um, chosen
val.add("s64-lap-dp2", sig(2 * gw / 1e-6 / BAR, 2))   # bar
val.add("s64-lap-r3", "10")                       # nm, chosen
val.add("s64-lap-dp3", sci(2 * gw / 10e-9 / BAR, 2)[0])  # bar, 1.4\times10^{2}
# soap bubbles of two chosen radii joined by a tube (misconception box)
rs_small, rs_large = 1.0, 3.0                     # cm, chosen
val.add("s64-soap-r1", fix(rs_small, 1))
val.add("s64-soap-r2", fix(rs_large, 1))
val.add("s64-soap-ratio", sig(rs_large / rs_small, 2))

# ---------------------------------------------------------------------------------------
# Capillary rise: worked example (r = 0.250 mm, water and mercury at 298 K), Your turn
# ---------------------------------------------------------------------------------------
r_ex_txt = "0.250"
val.add("s64-ex-r", r_ex_txt)
r_ex = num(r_ex_txt) * 1e-3
val.add("s64-ex-r-m", sci(r_ex, 3)[0])
val.add("s64-ex-thw", fix(theta_w, 0))
# capillary length sqrt(gamma/(rho g)): the meniscus is spherical when r is small compared with it
val.add("s64-caplen", sig(math.sqrt(gw / (rw * g)) * 1e3, 2))      # mm
h_w = 2 * gw * math.cos(math.radians(theta_w)) / (rw * g * r_ex)
val.add("s64-ex-num-w", sig(2 * gw, 3))                     # N m-1 (2 gamma)
val.add("s64-ex-den-w", sig(rw * g * r_ex, 4))              # Pa m-1 ... N m-3 x m = N m-2... (kg m-2 s-2)
h_w = num(sig(2 * gw, 3)) / num(sig(rw * g * r_ex, 4))
val.add("s64-ex-hw", sig(h_w * 1e3, 3))                      # mm
# mercury: "about 140 degrees" (registry note: 139 deg is one cleaned glass; 130-140 is common)
th_hg_txt = sig(theta_hg, 2)                                # 140
val.add("s64-thhg", th_hg_txt)
val.add("s64-thhg-reg", fix(theta_hg, 0))
cos_hg_txt = fix(math.cos(math.radians(num(th_hg_txt))), 3)  # -0.766
val.add("s64-coshg", cos_hg_txt.replace("-", ""))            # magnitude; the text writes the minus
g_hg_txt = fix(tab["mercury"], 1)                            # 485.5
val.add("s64-ghg", g_hg_txt)
rho_hg_txt = sig(rho_hg, 5)                                  # 13533 (no ambiguous zero)
val.add("s64-rhohg", rho_hg_txt)
num_hg = 2 * num(g_hg_txt) * 1e-3 * num(cos_hg_txt)
den_hg = num(rho_hg_txt) * g * r_ex
val.add("s64-ex-num-hg", fix(abs(num_hg), 3))
num_hg = -num(fix(abs(num_hg), 3))
val.add("s64-ex-den-hg", sig(den_hg, 4))
h_hg = num_hg / num(sig(den_hg, 4))
val.add("s64-ex-hhg", sig(abs(h_hg) * 1e3, 2))               # mm, magnitude (depression)
val.add("s64-ex-ratio", sig(num(sig(h_w * 1e3, 3)) / num(sig(abs(h_hg) * 1e3, 2)), 2))
# Your turn: radius for a rise of 1.00 m
h_yt = 1.00
val.add("s64-yt-h", fix(h_yt, 2))
r_yt = num(sig(2 * gw, 3)) / (rw * g * h_yt)
val.add("s64-yt-r", sig(r_yt * 1e6, 3))                      # um

# ---------------------------------------------------------------------------------------
# Kelvin equation for water at 298 K
# ---------------------------------------------------------------------------------------
LK = 2 * gw * Vm / RT                                         # m, from printed inputs
LK_txt = sig(LK * 1e9, 3)                                     # 1.05 nm
val.add("s64-LK", LK_txt)
LKn = num(LK_txt)                                             # nm
val.add("s64-kel-pct1", sig(100 * (math.exp(LKn / 1000) - 1), 2))   # r = 1.0 um
val.add("s64-kel-pct2", sig(100 * (math.exp(LKn / 10) - 1), 2))     # r = 10 nm
val.add("s64-kel-ratio3", sig(math.exp(LKn / 1), 2))                # r = 1.0 nm
val.add("s64-kel-r3", "1.0")
# the neglected term: molar volume of liquid against that of the vapor at p*
p298 = sat298["p"]                                            # bar
val.add("s64-pstar-kpa", sig(p298 * BAR / 1000, 3))
vol_ratio = Vm_w / (R_exact * T / (p298 * BAR))
v_tex, _ = sci(vol_ratio, 2)
val.add("s64-volratio", v_tex)

# ---------------------------------------------------------------------------------------
# Nucleation: Delta G(r) for a water drop at 298 K, supersaturations 2 and 4
# ---------------------------------------------------------------------------------------
S_lo, S_hi = 2.0, 4.0
val.add("s64-S1", fix(S_lo, 0))
val.add("s64-S2", fix(S_hi, 0))


def crit(S):
    """critical radius (nm, printed), barrier (zJ, printed), barrier/kT, molecules, from LK."""
    ln_txt = fix(math.log(S), 3)
    rc_txt = sig(LKn / num(ln_txt), 3)
    rc = num(rc_txt) * 1e-9
    dG = 4 * math.pi / 3 * gw * rc**2
    dG_txt = sig(dG * 1e21, 3)
    ratio_txt = sig(num(dG_txt) / num(kT_zJ_txt), 3)
    N = 4 * math.pi / 3 * rc**3 / Vm * NA
    return ln_txt, rc_txt, dG_txt, ratio_txt, sig(N, 2)


for tag, S in (("1", S_lo), ("2", S_hi)):
    ln_txt, rc_txt, dG_txt, ratio_txt, N_txt = crit(S)
    val.add(f"s64-nuc-ln{tag}", ln_txt)
    val.add(f"s64-nuc-rc{tag}", rc_txt)
    val.add(f"s64-nuc-dG{tag}", dG_txt)
    val.add(f"s64-nuc-kT{tag}", ratio_txt)
    val.add(f"s64-nuc-N{tag}", N_txt)
_, rc1_txt, dG1_txt, kT1_txt, N1_txt = crit(S_lo)
_, rc2_txt, dG2_txt, kT2_txt, N2_txt = crit(S_hi)


def dG_terms(r, S):
    """surface and bulk terms (J) for a drop of radius r (m)."""
    surf = 4 * math.pi * r**2 * gw
    bulk = -(4 * math.pi * r**3 / 3) / Vm * RT * math.log(S)
    return surf, bulk


plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": "#2C2A29", "axes.labelcolor": "#2C2A29", "xtick.color": "#2C2A29",
    "ytick.color": "#2C2A29", "text.color": "#2C2A29", "xtick.direction": "in",
    "ytick.direction": "in", "svg.fonttype": "none", "pdf.fonttype": 42,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATEB = "#565554"
XMAX, YMIN, YMAX = 3.0, -200.0, 300.0
r_nm = np.linspace(0.0, XMAX, 601)
r_m = r_nm * 1e-9
surf = 4 * np.pi * r_m**2 * gw / kT
bulk2 = -(4 * np.pi * r_m**3 / 3) / Vm * RT * np.log(S_lo) / kT
bulk4 = -(4 * np.pi * r_m**3 / 3) / Vm * RT * np.log(S_hi) / kT
tot2, tot4 = surf + bulk2, surf + bulk4

fig, ax = plt.subplots(figsize=(3.25, 2.6))
ax.axhline(0, color=SLATEB, lw=0.6, ls=(0, (1.2, 1.6)))
ax.plot(r_nm, surf, color=BLUE, lw=1.3, ls=(0, (5, 2)))
ax.plot(r_nm, bulk2, color=DGOLD, lw=1.3, ls=(0, (6, 2, 1.5, 2)))
ax.plot(r_nm, tot2, color=GARNET, lw=1.5, ls="-")
ax.plot(r_nm, tot4, color=NAVY, lw=1.5, ls=(0, (1.2, 1.6)))
rc1, rc2 = num(rc1_txt), num(rc2_txt)
m1, m2 = num(kT1_txt), num(kT2_txt)
ax.plot([rc1, rc2], [m1, m2], "o", color="#2C2A29", ms=3.4, zorder=5)
ax.text(0.95, 262, "surface term", color=BLUE, ha="right", va="center")
PS = r"$p/p$*"                      # Arial's asterisk already sits high; no superscript
S1_lbl, S2_lbl = f"{S_lo:.0f}", f"{S_hi:.0f}"
ax.text(0.06, -150, "bulk term,\n" + PS + " = " + S1_lbl, color=DGOLD, ha="left", va="center")
ax.text(rc1 + 0.06, m1 + 16, "sum, " + PS + " = " + S1_lbl, color=GARNET, ha="left",
        va="bottom")
ax.text(rc2 + 0.08, m2 + 10, "sum, " + PS + " = " + S2_lbl, color=NAVY, ha="left", va="bottom")
ax.annotate("critical radius", xy=(rc1, m1), xytext=(2.05, 118), ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color="#2C2A29", lw=0.6, shrinkA=1, shrinkB=2.5))
ax.set_xlim(0, XMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_xlabel(r"Radius of the drop, $r$/nm")
ax.set_ylabel(r"Gibbs energy of the drop, $\Delta G/(k_\mathrm{B}T)$")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_04_nucleation." + ext))
if os.environ.get("S64_PREVIEW"):            # PNG for looking at the figure while writing
    fig.savefig(os.environ["S64_PREVIEW"], dpi=200)
plt.close(fig)

with open(os.path.join(FIG, "ch06_04_nucleation.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Radius/nm", "Surface term/(kB T)", f"Bulk term/(kB T), p/p* = {S1_lbl}",
                f"Sum/(kB T), p/p* = {S1_lbl}", f"Sum/(kB T), p/p* = {S2_lbl}"])
    for i in range(0, 601, 20):
        w.writerow([f"{r_nm[i]:.1f}"] + [str(int(round(v))) for v in
                                          (surf[i], bulk2[i], tot2[i], tot4[i])])

# where the two terms leave the plotted range (long description)
r_top = math.sqrt(YMAX * kT / (4 * math.pi * gw)) * 1e9
r_bot = (-YMIN * kT / (4 * math.pi / 3 / Vm * RT * math.log(S_lo))) ** (1 / 3) * 1e9
# zero crossing of the sum: r = 1.5 r_crit
val.add("s64-nuc-zero1", sig(1.5 * rc1, 3))
val.add("s64-fig-alt", (
    "Graph of the Gibbs energy of a water drop against its radius: the sum of a rising surface "
    "term and a falling bulk term passes through a maximum."))
val.add("s64-fig-long", (
    f"The horizontal axis shows the radius of the drop from 0 to {XMAX:.0f} nm and the vertical "
    f"axis the Gibbs energy of forming it from the vapor, in units of the thermal energy at "
    f"{T:.0f} K, from −{-YMIN:.0f} to {YMAX:.0f}. The dashed surface term rises as the square of "
    f"the radius and leaves the top of the graph near {r_top:.1f} nm. The dash-dot bulk term for a "
    f"supersaturation of {S_lo:.0f} falls as the cube of the radius and leaves the bottom near "
    f"{r_bot:.1f} nm. Their sum, the solid curve, rises to a maximum of {kT1_txt} times the thermal "
    f"energy at a radius of {rc1_txt} nm, crosses zero at {sig(1.5 * rc1, 3)} nm, and then falls "
    f"steeply. The dotted sum for a supersaturation of {S_hi:.0f} has a lower maximum, {kT2_txt} "
    f"times the thermal energy, at {rc2_txt} nm. Dots mark the two maxima."))
# check the two marked maxima against the curves
assert abs(tot2.max() - m1) / m1 < 0.02 and abs(tot4.max() - m2) / m2 < 0.03

# ---------------------------------------------------------------------------------------
# In practice: superheating water at 1 atm before a vapor bubble of radius r can grow
# ---------------------------------------------------------------------------------------
# 1 atm and the normal boiling point as Sections 6.1-6.3 print them (chapter editor, C5)
p_ex = ATM / BAR                                  # 1.01325 bar
val.add("s64-pex", fix(p_ex, 5))
val.add("s64-atm", "1")                                         # 1 atm in running prose (D24)
Tb = satTb["T"]
Tb_txt = fix(Tb, 2)
val.add("s64-Tb", Tb_txt)


def superheat(r):
    """temperature (K) at which water's vapor pressure equals p_ex + 2 gamma(T)/r."""
    f = lambda Tx: p_sat(Tx) - (p_ex + 2 * gamma_water(Tx) * 1e-3 / r / BAR)
    Ts = bisect(f, Tb, 640.0)
    return Ts, p_sat(Ts), gamma_water(Ts)


pex_txt = fix(p_ex, 5)


def T_of_p(p):
    """temperature (K) at which water's vapor pressure (registry table) equals p (bar)."""
    return bisect(lambda Tx: p_sat(Tx) - p, 280.0, 640.0)


for tag, r, r_txt in (("a", 1.0e-6, "1.0"), ("b", 0.10e-3, "0.10")):
    Ts, ps, gs = superheat(r)
    g_txt = fix(gs, 1)                                   # printed surface tension at Ts
    dp_txt = sig(2 * num(g_txt) * 1e-3 / r / BAR, 2)     # two figures, as the radius
    dec = len(dp_txt.split(".")[1]) if "." in dp_txt else 0
    p_txt = fix(num(pex_txt) + num(dp_txt), dec)         # sum to the decimals of the excess
    Tp = T_of_p(num(p_txt))
    if dec <= 1:                                         # p to 0.1 bar: T to about 1 K
        T_txt = sig(Tp, 3)
        dT_txt = fix(num(T_txt) - num(Tb_txt), 0)
    else:
        T_txt = fix(Tp, 1)
        dT_txt = fix(num(T_txt) - num(Tb_txt), 1)
    assert abs(Tp - Ts) < 1.0
    val.add(f"s64-ip-r{tag}", r_txt)
    val.add(f"s64-ip-g{tag}", g_txt)
    val.add(f"s64-ip-p{tag}", p_txt)
    val.add(f"s64-ip-T{tag}", T_txt)
    val.add(f"s64-ip-dT{tag}", dT_txt)

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1: drop and bubble of radius 0.50 um in water at 298 K
r1 = 0.50e-6
val.add("s64-e1-r", "0.50")
val.add("s64-e1-r-m", sci(r1, 2)[0])
val.add("s64-e3-r-m", sci(0.10e-3, 2)[0])
val.add("s64-e4-r-m", sci(0.50e-3, 2)[0])
val.add("s64-p2-r-m", sci(10e-6, 2)[0])
e1_dp = sig(2 * gw / r1 / BAR, 2)                              # bar, two figures
val.add("s64-e1-dp", e1_dp)
val.add("s64-e1-dp-pa", sci(2 * gw / r1, 2)[0])                # Pa
val.add("s64-e1-patm", fix(p_ex, 3))
val.add("s64-e1-pin", fix(num(e1_dp) + num(fix(p_ex, 3)), 1))  # to the decimals of 2.9
# E2: soap bubbles (no surface tension needed); the small one shrinks from 2.0 to 1.0 cm
val.add("s64-e2-r1", "2.0")
val.add("s64-e2-r2", "5.0")
val.add("s64-e2-r3", "1.0")
val.add("s64-e2-ratio", sig(2.0 / 1.0, 2))                     # rise of the small one's excess
val.add("s64-e2-ratio2", sig(5.0 / 1.0, 2))                    # against the large one
# E3: capillary rise of water at 298 K, r = 0.10 mm; radius for 5.0 cm
r3 = 0.10e-3
val.add("s64-e3-r", "0.10")
val.add("s64-e3-den", sig(rw * g * r3, 3))
e3_h = num(sig(2 * gw, 3)) / num(sig(rw * g * r3, 3))
val.add("s64-e3-h", sig(e3_h * 100, 2))                        # cm
val.add("s64-e3-h2", "5.0")
e3_den2 = sig(rw * g * 0.050, 3)
val.add("s64-e3-den2", e3_den2)
val.add("s64-e3-r2", sig(num(sig(2 * gw, 3)) / num(e3_den2) * 1e3, 2))   # mm
# E4: mercury in a glass tube of radius 0.50 mm at 298 K
r4 = 0.50e-3
val.add("s64-e4-r", "0.50")
e4_den = sig(num(rho_hg_txt) * g * r4, 3)
val.add("s64-e4-den", e4_den)
val.add("s64-e4-h", sig(abs(num_hg) / num(e4_den) * 1e3, 2))   # mm
# E5: Kelvin, r = 20 nm; radius at which the excess is 1.0 percent
val.add("s64-e5-r", "20")
e5_x = sig(LKn / 20, 2)                                         # two figures, as 20 nm
val.add("s64-e5-x", e5_x)
val.add("s64-e5-ratio", fix(math.exp(num(e5_x)), 3))           # 1.054: excess to two figures
val.add("s64-e5-pct", sig(100 * (math.exp(num(e5_x)) - 1), 2))
e5_target = "1.0"
val.add("s64-e5-target", e5_target)
e5_S = fix(1 + num(e5_target) / 100, 3)                         # 1.010
val.add("s64-e5-S", e5_S)
e5_ln = sig(math.log(num(e5_S)), 3)
val.add("s64-e5-ln", e5_ln)
val.add("s64-e5-r2", sig(LKn / num(e5_ln), 3))                 # nm
# E6: critical radius at a supersaturation of 3.0, and molecules in the nucleus
S6 = 3.0
val.add("s64-e6-S", fix(S6, 1))
e6_ln = fix(math.log(S6), 3)
val.add("s64-e6-ln", e6_ln)
# version 2 (D24, PC-031): intermediates unrounded, each printed value rounded once
rc6 = LKn / math.log(S6) * 1e-9                                 # m
e6_rc = sig(rc6 * 1e9, 3)
val.add("s64-e6-rc", e6_rc)
e6_V_full = 4 * math.pi / 3 * rc6**3                             # m3
e6_V_tex, e6_V = sci(e6_V_full, 3)
val.add("s64-e6-V", e6_V_tex)
e6_n_full = e6_V_full / Vm
e6_n_tex, e6_n = sci(e6_n_full, 3)
val.add("s64-e6-n", e6_n_tex)
val.add("s64-NA", sig(NA / 1e23, 4))
val.add("s64-e6-N", sig(e6_n_full * NA, 3))
# E7: surface tension of water estimated from its enthalpy of vaporization (model check)
dvapH = sat298["h_vapor"] - sat298["h_liquid"]                  # kJ mol-1
dvapH_txt = fix(dvapH, 2)
val.add("s64-e7-dH", dvapH_txt)
val.add("s64-e7-f", "1/4")
f7 = 0.25
NA_txt = sig(NA / 1e23, 4)
eps_tex, eps = sci(num(dvapH_txt) * 1e3 / (num(NA_txt) * 1e23), 3)
val.add("s64-e7-eps", eps_tex)
val.add("s64-e7-c", sig(rho_w_amount, 4))                       # mol L-1
nd_tex, nd = sci(num(sig(rho_w_amount, 4)) * 1e3 * num(NA_txt) * 1e23, 3)
val.add("s64-e7-n", nd_tex)
area_tex, area = sci(nd ** (2 / 3), 3)
val.add("s64-e7-area", area_tex)
g_est = f7 * eps * area                                          # J m-2
g_est_txt = sig(g_est * 1e3, 2)
val.add("s64-e7-gest", g_est_txt)
val.add("s64-e7-ratio", sig(num(g_est_txt) / num(g_w_txt), 2))
# P1: barrier at supersaturations 1.010 and 5.00
for tag, S in (("a", 1.010), ("b", 5.00)):
    ln_txt = sig(math.log(S), 3)
    val.add(f"s64-p1-S{tag}", fix(S, 3) if tag == "a" else fix(S, 2))
    val.add(f"s64-p1-ln{tag}", ln_txt)
    rc = LKn / math.log(S) * 1e-9                              # unrounded (D24, PC-031)
    rc_txt = sig(rc * 1e9, 3)
    val.add(f"s64-p1-rc{tag}", rc_txt)
    dG = 4 * math.pi / 3 * gw * rc**2
    dG_tex, dGp = sci(dG, 3)
    val.add(f"s64-p1-dG{tag}", dG_tex)
    ratio = dG / kT
    val.add(f"s64-p1-kT{tag}", sci(ratio, 3)[0] if ratio >= 1e4 else sig(ratio, 3))
# P2: superheat for a bubble of radius 10 um in water at 1 atm, from two table rows
r_p2 = 10e-6
val.add("s64-p2-r", "10")
rowA = [r for r in vp_rows if r["T"] == 375.0][0]
rowB = [r for r in vp_rows if r["T"] == 380.0][0]
pA_txt, pB_txt = fix(rowA["p"], 4), fix(rowB["p"], 4)
val.add("s64-p2-TA", fix(rowA["T"], 0))
val.add("s64-p2-TB", fix(rowB["T"], 0))
val.add("s64-p2-pA", pA_txt)
val.add("s64-p2-pB", pB_txt)
g375_txt = fix(gamma_water(375.0), 1)
val.add("s64-p2-g", g375_txt)
# version 2 (D24, PC-031): from the printed inputs (pA, pB, gamma, 10 um), intermediates unrounded
dp2 = 2 * num(g375_txt) * 1e-3 / r_p2 / BAR
dp2_txt = sig(dp2, 2)                                           # two figures, as 10 um
val.add("s64-p2-dp", dp2_txt)
pneed = num(pex_txt) + dp2
pneed_txt = fix(pneed, 2)                                      # to the decimals of 0.12
val.add("s64-p2-pneed", pneed_txt)
frac = (pneed - num(pA_txt)) / (num(pB_txt) - num(pA_txt))
frac_txt = sig(frac, 2)
val.add("s64-p2-frac", frac_txt)
T2_txt = sig(rowA["T"] + 5 * frac, 5)             # 376.15, so the 3.0 K checks (flag N1)
val.add("s64-p2-T", T2_txt)
val.add("s64-p2-dT", fix(rowA["T"] + 5 * frac - num(Tb_txt), 1))
# check the linear interpolation against the ln p - 1/T interpolation used in the box
Ts_check = superheat(r_p2)[0]
assert abs(Ts_check - num(T2_txt)) < 0.15, (Ts_check, T2_txt)
# P3: cloud drops of radii 1.0 um and 0.10 um in vapor at p/p* = 1.005
val.add("s64-p3-ra", "1.0")
val.add("s64-p3-rb", "0.10")
val.add("s64-p3-S", "1.005")
p3_xa, p3_xb = sig(LKn / 1000, 2), sig(LKn / 100, 2)           # two figures, as the radii
val.add("s64-p3-xa", p3_xa)
val.add("s64-p3-xb", p3_xb)
val.add("s64-p3-pcta", sig(100 * (math.exp(num(p3_xa)) - 1), 2))
val.add("s64-p3-pctb", sig(100 * (math.exp(num(p3_xb)) - 1), 2))
val.add("s64-p3-rstar", sig(LKn / math.log(1.005), 3))         # nm, radius in equilibrium

val.write()

if __name__ == "__main__":
    for k, v in val.items:
        if "alt" not in k and "long" not in k:
            print(k, v)
