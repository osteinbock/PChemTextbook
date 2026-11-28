"""Section 6.1 Phases and phase diagrams: every number, the three figures and their data.

Writes compute/out/ch06_01.tex (values for the text, table, boxes, exercises, solutions, alt
text and long descriptions) and figures/ch06_01_water.{pdf,svg,csv},
figures/ch06_01_co2.{pdf,svg,csv}, figures/ch06_01_carbon.{pdf,svg,csv}.

Registry inputs:
  water: standards.T_triple_water, H2O.p_triple, H2O.melting_curve_iapws (ice Ih, III, V, VI),
    H2O.ice_liquid_triple_points, H2O.sublimation_curve_iapws, H2O.vapor_pressure_curve,
    H2O.saturation_enthalpies (normal boiling point, 298.15 K), H2O.Tc, pc;
  carbon dioxide: CO2.T_triple, p_triple, melting_curve_sw, sublimation_curve_sw,
    T_sublimation_1atm, saturation_at_triple_point, saturation_curve, isotherm_320K, Tc, pc,
    rhoc, molar_mass;
  carbon: C.graphite_diamond_equilibrium_rj1938 (Rossini and Jessup 1938, Eq. 38, added by this
    section's writer), C.phase_diagram_key_points (approximate high-temperature points),
    C.dHf_298_s_diamond, S_298_s, S_298_s_diamond, Vm_298_s, Vm_298_s_diamond (Section 5.3's
    estimate of the pressure at 298.15 K, recomputed here only to place its point);
  standards.atm, standards.p_standard; constants.R_reference_eos (to reduce NIST densities).
Values that Section 1.4 printed (critical constants) are recomputed here and checked against
compute/out/ch01_04.tex. Chosen inputs (example amounts, pressures, temperatures) are set here
once and reach the text through \\val like every computed value.
"""
import csv
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import LogLocator, NullFormatter, FixedLocator

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, const, gas_constant, sig, species  # noqa: E402

R_SI = gas_constant()                 # J K-1 mol-1
R_EOS = const("R_reference_eos")      # J K-1 mol-1, built into the NIST equations of state
BAR = 1e5                             # Pa per bar
ATM = DATA["standards"]["atm"]["value"]          # Pa, exact
PSTD = DATA["standards"]["p_standard"]["value"]  # Pa, exact (1 bar)
R_LBAR = float(sig(R_SI / (BAR * 1e-3), 5))      # 0.083145 L bar K-1 mol-1, as Section 1.1 prints it

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"


def fix(x, d):
    """x with d decimal places."""
    return f"{x:.{d}f}"


def commas(text):
    """Thousands commas for plain text (alt text, long descriptions); siunitx adds them in the
    typeset text, where a comma would be read as a decimal marker."""
    if "." in text:
        a, b = text.split(".")
        return f"{int(a):,}.{b}"
    return f"{int(text):,}"


def other_section(name):
    """Values another section printed (compute/out/<name>.tex)."""
    vals = {}
    with open(os.path.join(ROOT, "compute", "out", name + ".tex"), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("\\opchemsetval{"):
                key, text = line.strip()[len("\\opchemsetval{"):-1].split("}{", 1)
                vals[key] = text
    return vals


S14 = other_section("ch01_04")
val = Values("ch06_01")

# =======================================================================================
# Water
# =======================================================================================
H2O = DATA["species"]["H2O"]
Tt_w = DATA["standards"]["T_triple_water"]["value"]       # K
pt_w = species("H2O", "p_triple")                          # Pa
Tc_w, pc_w = species("H2O", "Tc"), species("H2O", "pc") * BAR   # K, Pa
assert Tt_w == H2O["melting_curve_iapws"]["value"][0]["T_star"]


def p_melt_ih(T):
    """IAPWS R14-08 Eq. 1: melting pressure of ice Ih (Pa), 251.165-273.16 K."""
    r = H2O["melting_curve_iapws"]["value"][0]
    th = T / r["T_star"]
    pi = 1 + sum(r[f"a{i}"] * (1 - th ** r[f"b{i}"]) for i in (1, 2, 3))
    return pi * r["p_star"]


def p_melt_hp(phase, T):
    """IAPWS Eqs. 2-4: melting pressure (Pa) of ice III, V or VI."""
    r = [q for q in H2O["melting_curve_iapws"]["value"] if q["phase"] == phase][0]
    assert r["p_star_unit"] == "MPa"
    th = T / r["T_star"]
    return (1 - r["c"] * (1 - th ** r["n"])) * r["p_star"] * 1e6


def p_sub_w(T):
    """IAPWS Eq. 6: sublimation pressure of ice Ih (Pa)."""
    r = H2O["sublimation_curve_iapws"]["value"][0]
    th = T / r["T_star"]
    return r["p_star"] * math.exp((r["a1"] * th ** r["b1"] + r["a2"] * th ** r["b2"]
                                   + r["a3"] * th ** r["b3"]) / th)


def bisect(f, lo, hi, tol=1e-10):
    flo = f(lo)
    assert flo * f(hi) < 0, (lo, hi)
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if flo * f(mid) <= 0:
            hi = mid
        else:
            lo, flo = mid, f(mid)
    return 0.5 * (lo + hi)


# vapor-pressure curve: triple point, the 5 K table, the critical point (Pa)
vp_rows = H2O["vapor_pressure_curve"]["value"]
vp_T = [Tt_w] + [r["T"] for r in vp_rows] + [Tc_w]
vp_p = [pt_w] + [r["p"] * BAR for r in vp_rows] + [pc_w]
assert all(a < b for a, b in zip(vp_T, vp_T[1:])) and all(a < b for a, b in zip(vp_p, vp_p[1:]))


def T_at_vp(p, Ts, ps):
    """Temperature (K) at which the tabulated vapor pressure equals p: interpolation of ln p
    against 1/T between neighboring rows (used only for the standard boiling point)."""
    for (T1, p1), (T2, p2) in zip(zip(Ts, ps), zip(Ts[1:], ps[1:])):
        if p1 <= p <= p2:
            f = (math.log(p) - math.log(p1)) / (math.log(p2) - math.log(p1))
            return 1 / (1 / T1 + f * (1 / T2 - 1 / T1))
    raise ValueError(p)


sat_w = {round(r["T"], 4): r for r in H2O["saturation_enthalpies"]["value"]}
Tb_normal = [r for r in H2O["saturation_enthalpies"]["value"] if abs(r["p"] - ATM / BAR) < 1e-9][0]["T"]
Tb_std = T_at_vp(PSTD, vp_T, vp_p)
assert 372 < Tb_std < Tb_normal
Tm_normal = bisect(lambda T: p_melt_ih(T) - ATM, 273.0, Tt_w - 1e-9)
assert abs(Tm_normal - 273.152519) < 2e-6           # the release's own normal melting point
p298 = sat_w[298.15]["p"] * BAR                      # Pa
# dew: air whose water vapor has the vapor pressure of the 285 K row
dew_T = 285.0
dew_p = [r["p"] for r in vp_rows if r["T"] == dew_T][0] * BAR
val.add("s61-dew-T", f"{dew_T:.0f}")
val.add("s61-dew-p", sig(dew_p / 1000, 3))
# critical density of water against the liquid at 298.15 K and 1 bar
rhol298 = [r for r in H2O["liquid_states_1bar"]["value"] if abs(r["T"] - 298.15) < 1e-6][0]
rhol298 = rhol298.get("rho", rhol298.get("rho_liquid"))
val.add("s61-w-rhoc", sig(species("H2O", "rhoc"), 3))
val.add("s61-w-rhol298", sig(rhol298, 3))
val.add("s61-w-rhoc-frac", sig(species("H2O", "rhoc") / rhol298, 2))

val.add("s61-w-Tt", fix(Tt_w, 2))
val.add("s61-w-pt", fix(pt_w, 3))
val.add("s61-w-Tc", fix(Tc_w, 2))
val.add("s61-w-pc", fix(pc_w / BAR, 2))
# Section 1.4 printed the same critical constants (its table): they must agree
assert S14["s14-tab-h2o-Tc"] == fix(Tc_w, 2) and S14["s14-tab-h2o-pc"] == fix(pc_w / BAR, 2)
val.add("s61-w-Tb", fix(Tb_normal, 2))
val.add("s61-w-Tb-C", fix(Tb_normal - 273.15, 2))
val.add("s61-w-Tbstd", fix(Tb_std, 2))
val.add("s61-w-Tb-diff", fix(float(fix(Tb_normal, 2)) - float(fix(Tb_std, 2)), 2))
val.add("s61-w-Tm", fix(Tm_normal, 3))
Tm_diff = float(fix(Tt_w, 2)) - float(fix(Tm_normal, 3))
val.add("s61-w-Tm-diff", fix(Tm_diff, 3))
val.add("s61-w-p298-kPa", sig(p298 / 1000, 3))
val.add("s61-T298", "298.15")
val.add("s61-atm", "1")                          # 1 atm and 1 bar as named pressures
val.add("s61-bar", "1")
val.add("s61-mc-C", "100")                       # the everyday boiling point the misconception names
val.add("s61-mc-K", fix(100 + 273.15, 2))
val.add("s61-sqrt10", sig(math.sqrt(10), 2))
val.add("s61-tick-lo", "3")                      # exponents of the two ticks in the Math note
val.add("s61-tick-hi", "4")
val.add("s61-pt-factor", sig(ATM / pt_w, 3))     # 1 atm over the triple-point pressure
val.add("s61-atm-Pa", "101325")
val.add("s61-atm-bar", fix(ATM / BAR, 5))
# pressure range of the liquid-vapor line: factors of ten
ratio_w = pc_w / pt_w
val.add("s61-w-pratio", sig(ratio_w, 2))                  # 36000
val.add("s61-w-decades", fix(math.log10(ratio_w), 2))

# ice Ih - ice III - liquid triple point, and ice VI at 1 GPa
tp_rows = {r["phases"]: r for r in H2O["ice_liquid_triple_points"]["value"]}
tp13 = tp_rows["ice Ih - ice III - liquid"]
val.add("s61-w-T13", fix(tp13["T"], 1))
val.add("s61-w-p13", sig(tp13["p"], 3))                    # MPa
val.add("s61-w-T13-drop", sig(float(fix(Tt_w, 2)) - float(fix(tp13["T"], 1)), 3))
assert abs(p_melt_ih(tp13["T"]) / 1e6 - tp13["p"]) < 0.01
P_VI = 1e9
T_VI = bisect(lambda T: p_melt_hp("ice VI", T) - P_VI, 273.31, 355.0)
val.add("s61-w-pVI", "1")                                  # GPa, chosen
val.add("s61-w-TVI", sig(T_VI, 3))
assert 298.15 < T_VI < 301

# quick example: a freeze-dryer chamber at a chosen 100 Pa, ice warmed from 240 K
qe_p, qe_T0 = 100.0, 240.0
assert qe_p < pt_w and p_sub_w(qe_T0) < qe_p        # ice is the stable phase at the start
qe_Tsub = bisect(lambda T: p_sub_w(T) - qe_p, qe_T0, Tt_w)
val.add("s61-qe-p", "100")
val.add("s61-qe-T0", "240")
val.add("s61-qe-Tsub", sig(qe_Tsub, 3))
val.add("s61-qe-pt-ratio", sig(pt_w / qe_p, 2))

# ---------------------------------------------------------------------------------------
# Figure 1: water, log pressure axis
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
LW = 1.4

W_XMIN, W_XMAX, W_YMIN, W_YMAX = 150.0, 750.0, 1.0, 1e9
T_sub_1Pa = bisect(lambda T: p_sub_w(T) - W_YMIN, 180.0, Tt_w)
T_sub = np.linspace(T_sub_1Pa, Tt_w, 200)
p_sub = np.array([p_sub_w(T) for T in T_sub])
T_mIh = np.linspace(Tt_w, tp13["T"], 400)
p_mIh = np.array([pt_w] + [p_melt_ih(T) for T in T_mIh[1:]])
tpr = H2O["ice_liquid_triple_points"]["value"]
seg_hp = [("ice III", tpr[0]["T"], tpr[1]["T"]), ("ice V", tpr[1]["T"], tpr[2]["T"]),
          ("ice VI", tpr[2]["T"], T_VI)]
hp_curves = []
for ph, Ta, Tb in seg_hp:
    Ts = np.linspace(Ta, Tb, 60)
    hp_curves.append((ph, Ts, np.array([p_melt_hp(ph, T) for T in Ts])))


def tick_labels_log(ax, lo, hi):
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(LogLocator(base=10, numticks=20))
    ax.yaxis.set_minor_locator(LogLocator(base=10, subs=np.arange(2, 10) * 0.1, numticks=100))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ticks = [10.0 ** k for k in range(int(round(math.log10(lo))), int(round(math.log10(hi))) + 1)]
    ax.yaxis.set_major_locator(FixedLocator(ticks))
    ax.set_yticklabels([f"$10^{{{int(round(math.log10(t)))}}}$" if t not in (1.0, 10.0)
                        else ("1" if t == 1.0 else "10") for t in ticks])


fig, ax = plt.subplots(figsize=(3.25, 3.0))
# guides at Tc and pc (not phase boundaries)
ax.plot([Tc_w, Tc_w], [pc_w, W_YMAX], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot([Tc_w, W_XMAX], [pc_w, pc_w], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
# 1 atm
ax.axhline(ATM, color=BLUE, lw=0.8, ls=(0, (5, 2)))
ax.plot(T_sub, p_sub, color=GARNET, lw=LW)
ax.plot(vp_T, vp_p, color=GARNET, lw=LW)
ax.plot(T_mIh, p_mIh, color=GARNET, lw=LW)
for ph, Ts, ps in hp_curves:
    ax.plot(Ts, ps, color=GARNET, lw=LW)
# points
ax.plot([Tt_w], [pt_w], "o", color=SLATE, ms=3.6, zorder=5)
ax.plot([Tc_w], [pc_w], "o", color=SLATE, ms=3.6, zorder=5)
ax.plot([r["T"] for r in tpr[:3]], [r["p"] * 1e6 for r in tpr[:3]], "o", mfc="white", mec=SLATE,
        mew=0.8, ms=3.0, zorder=5)
ax.plot([Tm_normal, Tb_normal], [ATM, ATM], "s", mfc="white", mec=BLUE, mew=0.9, ms=3.4, zorder=6)
# labels
ax.text(205, 3e4, "ice Ih", ha="center", va="center", fontsize=8)
ax.text(200, 3e8, "other\nices", ha="center", va="center", fontsize=7.5, linespacing=1.0)
ax.text(420, 5e6, "liquid", ha="center", va="center", fontsize=8)
ax.text(470, 3e2, "vapor", ha="center", va="center", fontsize=8)
ax.text(700, 1.5e8, "super-\ncritical\nfluid", ha="center", va="center", fontsize=7.5)
ax.annotate("triple point", xy=(Tt_w, pt_w), xytext=(320, 12), fontsize=8, ha="left",
            va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.annotate("critical point", xy=(Tc_w, pc_w), xytext=(590, 1.2e6), fontsize=8, ha="center",
            va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.text(745, ATM * 1.35, "1 atm", ha="right", va="bottom", fontsize=8, color=BLUE)
ax.set_xlim(W_XMIN, W_XMAX)
ax.set_ylim(W_YMIN, W_YMAX)
tick_labels_log(ax, W_YMIN, W_YMAX)
ax.set_xlabel(r"Temperature, $T$/K")
ax.set_ylabel(r"Pressure, $p$/Pa")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_01_water." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch06_01_water.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Boundary", "Temperature/K", "Pressure/Pa"])
    for T in np.arange(220.0, 270.1, 10.0):
        w.writerow(["ice Ih and vapor", f"{T:.2f}", sig(p_sub_w(T), 4)])
    w.writerow(["triple point (ice Ih, liquid, vapor)", fix(Tt_w, 2), fix(pt_w, 3)])
    for T in (273.15, 273.0, 272.0, 270.0, 265.0, 260.0, 255.0):
        w.writerow(["ice Ih and liquid", f"{T:.2f}", sig(p_melt_ih(T), 4)])
    for r in tpr[:3]:
        w.writerow([f"triple point ({r['phases']})", f"{r['T']:.3f}", sig(r["p"] * 1e6, 4)])
    for ph, Ts, ps in hp_curves:
        for k in (0, len(Ts) // 2):
            w.writerow([f"{ph} and liquid", f"{Ts[k]:.2f}", sig(ps[k], 4)])
    w.writerow(["ice VI and liquid", f"{T_VI:.2f}", sig(P_VI, 4)])
    for T, p in zip(vp_T[1:-1:4], vp_p[1:-1:4]):
        w.writerow(["liquid and vapor", f"{T:.2f}", sig(p, 4)])
    w.writerow(["critical point", fix(Tc_w, 2), sig(pc_w, 5)])

val.add("s61-fw-alt", (
    "Phase diagram of water on a logarithmic pressure axis: ice, liquid, and vapor areas "
    "separated by three lines that meet at the triple point."))
val.add("s61-fw-long", (
    f"The horizontal axis shows temperature from {W_XMIN:.0f} to {W_XMAX:.0f} K; the vertical axis "
    f"shows pressure on a logarithmic scale from 1 Pa to 1 GPa (10⁹ Pa), each labeled tick ten "
    f"times the one below. The sublimation curve rises from 1 Pa at {sig(T_sub_1Pa, 3)} K to "
    f"the triple point, {fix(Tt_w, 2)} K and {fix(pt_w, 3)} Pa. From there the "
    f"vapor-pressure curve rises to the critical point, {fix(Tc_w, 2)} K and {fix(pc_w / BAR, 2)} "
    f"bar, where it ends. The melting curve of ice Ih climbs almost vertically from the triple "
    f"point and leans slightly to lower temperature, reaching {sig(tp13['p'], 3)} MPa at "
    f"{fix(tp13['T'], 1)} K; above that the liquid borders high-pressure ices, whose melting "
    f"curve reaches 1 GPa at {sig(T_VI, 3)} K. A dashed line at 1 atm ({commas('101325')} Pa) "
    f"crosses the melting curve at {fix(Tm_normal, 3)} K and the vapor-pressure curve at "
    f"{fix(Tb_normal, 2)} K. Dotted guides at the critical temperature and pressure mark the "
    f"supercritical region; they are not phase boundaries."))

# =======================================================================================
# Carbon dioxide
# =======================================================================================
CO2 = DATA["species"]["CO2"]
Tt_c, pt_c = species("CO2", "T_triple"), species("CO2", "p_triple") * 1e6   # K, Pa
Tc_c, pc_c = species("CO2", "Tc"), species("CO2", "pc") * BAR
rhoc_c = species("CO2", "rhoc")
M_co2 = species("CO2", "molar_mass")
T_dry = species("CO2", "T_sublimation_1atm")
sat_c = CO2["saturation_curve"]["value"]
sat_c_by_T = {r["T"]: r for r in sat_c}
tp_sat = CO2["saturation_at_triple_point"]["value"][0]


def p_sub_c(T):
    """Span-Wagner Eq. 3.12: sublimation pressure of CO2 (Pa)."""
    r = CO2["sublimation_curve_sw"]["value"][0]
    x = 1 - T / r["T_t"]
    return r["p_t"] * 1e6 * math.exp(r["T_t"] / T * (r["a1"] * x + r["a2"] * x ** 1.9
                                                       + r["a3"] * x ** 2.9))


def p_melt_c(T):
    """Span-Wagner Eq. 3.10: melting pressure of CO2 (Pa)."""
    r = CO2["melting_curve_sw"]["value"][0]
    x = T / r["T_t"] - 1
    return r["p_t"] * 1e6 * (1 + r["a1"] * x + r["a2"] * x ** 2)


assert abs(bisect(lambda T: p_sub_c(T) - ATM, 180, Tt_c) - 194.6855) < 2e-4
val.add("s61-c-Tt", fix(Tt_c, 2))
val.add("s61-c-pt-bar", sig(pt_c / BAR, 3))
val.add("s61-c-pt-atm", sig(pt_c / ATM, 3))
val.add("s61-c-pt-MPa", f"{species('CO2', 'p_triple'):.5f}")
val.add("s61-c-pt-Pa", f"{species('CO2', 'p_triple') * 1e6:.0f}")
val.add("s61-atm-MPa", f"{ATM / 1e6:.6f}")
assert sig(float(f"{species('CO2', 'p_triple') * 1e6:.0f}") / ATM, 3) == sig(pt_c / ATM, 3)
val.add("s61-c-Tdry", fix(T_dry, 1))
val.add("s61-c-Tdry-C", fix(T_dry - 273.15, 1).lstrip("-"))     # printed with a minus sign
assert T_dry < 273.15
val.add("s61-c-Tc", fix(Tc_c, 2))
val.add("s61-c-pc", fix(pc_c / BAR, 2))
assert S14["s14-tab-co2-Tc"] == fix(Tc_c, 2) and S14["s14-tab-co2-pc"] == fix(pc_c / BAR, 2)
val.add("s61-c-Tc-C", fix(float(fix(Tc_c, 2)) - 273.15, 2))
val.add("s61-c-rhoc", sig(rhoc_c, 3))

# cylinder at 295 K (22 deg C)
cyl_T = 295.0
cyl = sat_c_by_T[cyl_T]
val.add("s61-cyl-T", "295")
val.add("s61-cyl-T-C", fix(cyl_T - 273.15, 0))
val.add("s61-cyl-p", sig(cyl["p"], 3))
# worked example: 4.50 kg in a 10.0 L cylinder at 295 K
ex_m, ex_V = 4.50, 10.0          # kg, L (chosen)
M_p = float(sig(M_co2, 4))       # 44.01 g mol-1 as printed
ex_n = float(sig(ex_m * 1000 / M_p, 3))
ex_rho = float(sig(ex_n / ex_V, 3))
rl, rv = float(sig(cyl["rho_liquid"], 3)), float(sig(cyl["rho_vapor"], 3))
assert rv < ex_rho < rl
ex_x = (ex_rho - rv) / (rl - rv)
ex_Vl = float(sig(ex_x * ex_V, 3))
ex_pid = float(sig(ex_n * R_LBAR * cyl_T / ex_V, 3))
val.add("s61-ex-m", fix(ex_m, 2))
val.add("s61-ex-mg", f"{ex_m * 1000:.0f}")
assert sig(float(f"{ex_m * 1000:.0f}") / M_p, 3) == sig(ex_n, 3)
assert sig((ex_rho - rv) / (rl - rv), 3) == sig(float(sig(ex_rho - rv, 3)) / float(sig(rl - rv, 4)), 3)
val.add("s61-ex-V", fix(ex_V, 1))
val.add("s61-ex-M", sig(M_co2, 4))
val.add("s61-ex-n", sig(ex_n, 3))
val.add("s61-ex-rho", sig(ex_rho, 3))
val.add("s61-ex-rhol", sig(rl, 3))
val.add("s61-ex-rhov", sig(rv, 3))
val.add("s61-ex-num", sig(ex_rho - rv, 3))
val.add("s61-ex-den", sig(rl - rv, 4))
val.add("s61-ex-x", sig(ex_x, 3))
val.add("s61-ex-Vl", sig(ex_Vl, 3))
val.add("s61-ex-Vv", sig(ex_V - ex_Vl, 3))
val.add("s61-R-lbar", sig(R_LBAR, 5))
val.add("s61-ex-pid", sig(ex_pid, 3))
val.add("s61-ex-pid-ratio", sig(ex_pid / float(sig(cyl["p"], 3)), 2))
# check of the mass balance from the unrounded data
x_true = (ex_m * 1000 / M_co2 / ex_V - cyl["rho_vapor"]) / (cyl["rho_liquid"] - cyl["rho_vapor"])
assert abs(x_true - ex_x) < 0.01
# your turn: half the carbon dioxide drawn off
yt_m = ex_m / 2
yt_n = float(sig(yt_m * 1000 / M_p, 3))
yt_rho = float(sig(yt_n / ex_V, 3))
assert rv < yt_rho < rl
yt_Vl = (yt_rho - rv) / (rl - rv) * ex_V
val.add("s61-yt-m", fix(yt_m, 2))
val.add("s61-yt-Vl", sig(yt_Vl, 2))

# ---------------------------------------------------------------------------------------
# Figure 2: carbon dioxide, log pressure axis
# ---------------------------------------------------------------------------------------
C_XMIN, C_XMAX, C_YMIN, C_YMAX = 170.0, 340.0, 0.1, 1000.0      # K, bar
T_csub = np.linspace(C_XMIN, Tt_c, 200)
p_csub = np.array([p_sub_c(T) for T in T_csub]) / BAR
T_mtop = bisect(lambda T: p_melt_c(T) / BAR - C_YMAX, Tt_c + 1e-6, 260.0)
T_cm = np.linspace(Tt_c, T_mtop, 100)
p_cm = np.array([p_melt_c(T) for T in T_cm]) / BAR
cvp_T = [Tt_c] + [r["T"] for r in sat_c] + [Tc_c]
cvp_p = [pt_c / BAR] + [r["p"] for r in sat_c] + [pc_c / BAR]
assert all(a < b for a, b in zip(cvp_p, cvp_p[1:]))
assert abs(tp_sat["p"] - pt_c / BAR) < 1e-3

fig, ax = plt.subplots(figsize=(3.25, 2.8))
ax.plot([Tc_c, Tc_c], [pc_c / BAR, C_YMAX], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.plot([Tc_c, C_XMAX], [pc_c / BAR, pc_c / BAR], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.axhline(ATM / BAR, color=BLUE, lw=0.8, ls=(0, (5, 2)))
ax.plot(T_csub, p_csub, color=GARNET, lw=LW)
ax.plot(cvp_T, cvp_p, color=GARNET, lw=LW)
ax.plot(T_cm, p_cm, color=GARNET, lw=LW)
ax.plot([Tt_c], [pt_c / BAR], "o", color=SLATE, ms=3.6, zorder=5)
ax.plot([Tc_c], [pc_c / BAR], "o", color=SLATE, ms=3.6, zorder=5)
ax.plot([T_dry], [ATM / BAR], "s", mfc="white", mec=BLUE, mew=0.9, ms=3.4, zorder=6)
ax.text(195, 60, "solid", ha="center", va="center", fontsize=8)
ax.text(250, 80, "liquid", ha="center", va="center", fontsize=8)
ax.text(280, 0.35, "gas", ha="center", va="center", fontsize=8)
ax.text(323, 350, "super-\ncritical\nfluid", ha="center", va="center", fontsize=7.5)
ax.annotate("triple point", xy=(Tt_c, pt_c / BAR), xytext=(232, 1.6), fontsize=8, ha="left",
            va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.annotate("critical point", xy=(Tc_c, pc_c / BAR), xytext=(312, 18), fontsize=8, ha="center",
            va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.annotate("dry ice", xy=(T_dry, ATM / BAR), xytext=(212, 0.3), fontsize=8, ha="left",
            va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.text(337, ATM / BAR * 1.3, "1 atm", ha="right", va="bottom", fontsize=8, color=BLUE)
ax.set_xlim(C_XMIN, C_XMAX)
ax.set_ylim(C_YMIN, C_YMAX)
ax.set_yscale("log")
ticks = [0.1, 1.0, 10.0, 100.0, 1000.0]
ax.yaxis.set_major_locator(FixedLocator(ticks))
ax.yaxis.set_minor_locator(LogLocator(base=10, subs=np.arange(2, 10) * 0.1, numticks=100))
ax.yaxis.set_minor_formatter(NullFormatter())
ax.set_yticklabels(["0.1", "1", "10", "100", "1000"])
ax.set_xlabel(r"Temperature, $T$/K")
ax.set_ylabel(r"Pressure, $p$/bar")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_01_co2." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch06_01_co2.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Boundary", "Temperature/K", "Pressure/bar"])
    for T in (170.0, 180.0, 190.0, 200.0, 210.0):
        w.writerow(["solid and gas", f"{T:.2f}", sig(p_sub_c(T) / BAR, 4)])
    w.writerow(["solid and gas (1 atm)", fix(T_dry, 2), fix(ATM / BAR, 5)])
    w.writerow(["triple point", fix(Tt_c, 3), sig(pt_c / BAR, 5)])
    for T in (220.0, 225.0, 230.0):
        w.writerow(["solid and liquid", f"{T:.2f}", sig(p_melt_c(T) / BAR, 4)])
    w.writerow(["solid and liquid", f"{T_mtop:.2f}", sig(C_YMAX, 4)])
    for r in sat_c:
        w.writerow(["liquid and gas", f"{r['T']:.2f}", sig(r["p"], 4)])
    w.writerow(["critical point", fix(Tc_c, 2), fix(pc_c / BAR, 2)])

val.add("s61-fc-alt", (
    "Phase diagram of carbon dioxide on a logarithmic pressure axis: the triple point lies above "
    "1 atm, so at 1 atm the solid turns directly into gas."))
val.add("s61-fc-long", (
    f"The horizontal axis shows temperature from {C_XMIN:.0f} to {C_XMAX:.0f} K; the vertical axis "
    f"shows pressure on a logarithmic scale from {C_YMIN:.1f} to {commas(fix(C_YMAX, 0))} bar. The "
    f"sublimation curve rises from {sig(p_sub_c(C_XMIN) / BAR, 2)} bar at {C_XMIN:.0f} K to the "
    f"triple point, {fix(Tt_c, 2)} K and {sig(pt_c / BAR, 3)} bar. From there the vapor-pressure "
    f"curve rises to the critical point, {fix(Tc_c, 2)} K and {fix(pc_c / BAR, 2)} bar, where it "
    f"ends, and the melting curve rises steeply and leans to higher temperature, reaching "
    f"{commas(fix(C_YMAX, 0))} bar at {sig(T_mtop, 3)} K. A dashed line at 1 atm "
    f"({fix(ATM / BAR, 5)} bar) lies below the triple point and meets only the sublimation curve, "
    f"at {fix(T_dry, 1)} K, marked as dry ice. Areas are labeled solid, liquid, gas, and "
    f"supercritical fluid; dotted guides at the critical temperature and pressure are not phase "
    f"boundaries."))

# ---------------------------------------------------------------------------------------
# Coexisting densities and the 320 K isotherm (critical point, supercritical fluid)
# ---------------------------------------------------------------------------------------
val.add("s61-co-T1", "220")
val.add("s61-co-l1", sig(sat_c_by_T[220.0]["rho_liquid"], 3))
val.add("s61-co-v1", sig(sat_c_by_T[220.0]["rho_vapor"], 3))
val.add("s61-co-r1", sig(sat_c_by_T[220.0]["rho_liquid"] / sat_c_by_T[220.0]["rho_vapor"], 2))
val.add("s61-co-T2", "304")
val.add("s61-co-l2", sig(sat_c_by_T[304.0]["rho_liquid"], 3))
val.add("s61-co-v2", sig(sat_c_by_T[304.0]["rho_vapor"], 3))

iso = {r["p"]: r for r in CO2["isotherm_320K"]["value"]}
TAB_P = [1.0, 25.0, 50.0, 75.0, 100.0, 150.0, 200.0, 300.0]
for p in TAB_P:
    rho = iso[p]["rho"]
    k = f"{p:.0f}"
    val.add(f"s61-tab-p{k}", k)
    val.add(f"s61-tab-rho{k}", sig(rho, 4))
    val.add(f"s61-tab-mass{k}", sig(rho * M_co2 / 1000, 3))
val.add("s61-iso-T", "320")
# path around the critical point: liquid at 290 K and 100 bar ... gas at 290 K and 25 bar
path_T, path_phi, path_plo = 290.0, 100.0, 25.0
p290 = sat_c_by_T[path_T]["p"]
assert path_plo < p290 < path_phi and path_phi > pc_c / BAR and 320.0 > Tc_c
val.add("s61-path-T", "290")
val.add("s61-path-phi", "100")
val.add("s61-path-plo", "25")
val.add("s61-path-psat", sig(p290, 3))
# supercritical density at 200 bar against the saturated liquid at 290 K
val.add("s61-liq290", sig(sat_c_by_T[path_T]["rho_liquid"], 3))
val.add("s61-sc-ratio", sig(iso[200.0]["rho"] / iso[1.0]["rho"], 2))
val.add("s61-sc-75-100", sig(iso[100.0]["rho"] / iso[75.0]["rho"], 2))
assert abs(iso[200.0]["rho"] - sat_c_by_T[path_T]["rho_liquid"]) / iso[200.0]["rho"] < 0.01

# =======================================================================================
# Carbon
# =======================================================================================
C = DATA["species"]["C"]
RJ = C["graphite_diamond_equilibrium_rj1938"]
eq = RJ["equation"]


def dF_rj(T, P):
    """Rossini-Jessup Eq. 38: dF (cal mol-1) of graphite -> diamond at T (K), P (atm)."""
    return (eq["c0"] + eq["c1"] / T + eq["c2"] * T * math.log10(T) + eq["c3"] * T
            + eq["c4"] * T ** 2
            - (eq["d0"] + eq["d1"] * T + eq["d2"] * T ** 2 + eq["d3"] * T ** 3) * P
            + eq["e2"] * P ** 2)


assert abs(dF_rj(298.15, 1) - 686.0) < 0.5          # the paper's 686 cal at 25 deg C


def P_eq_rj(T):
    """Equilibrium pressure (atm): smaller root of the quadratic dF(T, P) = 0."""
    a = eq["e2"]
    b = -(eq["d0"] + eq["d1"] * T + eq["d2"] * T ** 2 + eq["d3"] * T ** 3)
    c = dF_rj(T, 0.0)
    return (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)


GPA = 1e9
atm_GPa = ATM / GPA
T_rj_end = bisect(lambda T: P_eq_rj(T) - 20000.0, 300.0, 1400.0)
rj_pts = {r["T"]: r["p"] for r in RJ["value"]}
# the paper's own rounded statements: about 16,000 atm at 300 K, about 20,000 atm at 470 K
assert abs(P_eq_rj(300.0) / rj_pts[300] - 1) < 0.02
assert abs(T_rj_end - 470) < 10
P298 = P_eq_rj(298.15) * atm_GPa
val.add("s61-rj-298", sig(P298, 2))
val.add("s61-rj-298-atm", sig(P_eq_rj(298.15), 2))          # 16000, \num adds the comma
val.add("s61-rj-Pend", sig(20000 * atm_GPa, 2))
val.add("s61-rj-0", sig(rj_pts[0] * atm_GPa, 2))
val.add("s61-rj-T2", f"{470:.0f}")                       # the paper's statement, registry row
assert 470 in rj_pts
val.add("s61-rj-p2", sig(rj_pts[470] * atm_GPa, 2))
val.add("s61-rj-Tlo", "273")
# Section 5.3's estimate at 298.15 K (constant volume change), recomputed here only to place it
dG = C["dHf_298_s_diamond"]["value"] * 1000 - 298.15 * (C["S_298_s_diamond"]["value"]
                                                       - C["S_298_s"]["value"])
dV = (C["Vm_298_s_diamond"]["value"] - C["Vm_298_s"]["value"]) * 1e-6
P53 = (PSTD + dG / (-dV)) / GPA
val.add("s61-c53-p", sig(P53, 2))
val.add("s61-dia-Vm", f"{C['Vm_298_s_diamond']['value']:.3f}")
val.add("s61-gra-Vm", f"{C['Vm_298_s']['value']:.3f}")
assert abs(P53 / P298 - 1) < 0.1
kp = C["phase_diagram_key_points"]["value"]
gdl = kp[0]
glv = kp[3]
assert gdl["p_unit"] == "GPa" and glv["p_unit"] == "MPa"
val.add("s61-gdl-T", sig(gdl["T"], 2))
val.add("s61-gdl-Tunc", sig(gdl["T_unc"], 1))
val.add("s61-gdl-p", fix(gdl["p"], 1))
val.add("s61-gdl-punc", sig(gdl["p_unc"], 1))
val.add("s61-gdl-Tmin", sig(kp[1]["T_min"], 2))
val.add("s61-gdl-Tmax", sig(kp[1]["T_max"], 2))
val.add("s61-glv-T", sig(glv["T"], 1))
val.add("s61-glv-p", sig(glv["p"], 2))                 # MPa
val.add("s61-glv-atm", sig(glv["p"] * 1e6 / ATM, 2))

# ---------------------------------------------------------------------------------------
# Figure 3: carbon, linear GPa axis
# ---------------------------------------------------------------------------------------
K_XMAX, K_YMAX = 6000.0, 14.0
T_rj = np.linspace(273.0, T_rj_end, 60)
P_rj = np.array([P_eq_rj(T) for T in T_rj]) * atm_GPa
fig, ax = plt.subplots(figsize=(3.25, 2.6))
# extrapolation to 0 K and the approximate continuation to the triple point (dashed)
ax.plot([0.0, 273.0], [rj_pts[0] * atm_GPa, P_rj[0]], color=GARNET, lw=1.0, ls=(0, (4, 2)))
ax.plot([T_rj_end, gdl["T"]], [P_rj[-1], gdl["p"]], color=GARNET, lw=1.0, ls=(0, (4, 2)))
ax.plot([gdl["T"], glv["T"]], [gdl["p"], glv["p"] / 1000], color=GARNET, lw=1.0, ls=(0, (4, 2)))
ax.plot(T_rj, P_rj, color=GARNET, lw=2.2, solid_capstyle="butt")
ax.errorbar([gdl["T"]], [gdl["p"]], xerr=[gdl["T_unc"]], yerr=[gdl["p_unc"]], fmt="o",
            color=SLATE, ms=3.6, elinewidth=0.7, capsize=2, zorder=5)
ax.plot([glv["T"]], [glv["p"] / 1000], "o", color=SLATE, ms=3.6, zorder=5, clip_on=False)
ax.plot([298.15], [P53], "D", mfc="white", mec=BLUE, mew=0.9, ms=3.6, zorder=6)
ax.text(1500, 9.0, "diamond", ha="center", va="center", fontsize=8)
ax.text(2600, 3.0, "graphite", ha="center", va="center", fontsize=8)
ax.text(5500, 7.0, "liquid", ha="center", va="center", fontsize=8)
ax.annotate("triple point (approximate)", xy=(gdl["T"], gdl["p"]), xytext=(2300, 13.1),
            fontsize=7.5, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=4))
ax.annotate("calculated", xy=(400, P_eq_rj(400.0) * atm_GPa), xytext=(150, 5.6), fontsize=7.5,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2))
ax.annotate("Section 5.3", xy=(298.15, P53), xytext=(1000, 0.7), fontsize=7.5, ha="left",
            va="center", color=BLUE,
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.set_xlim(0, K_XMAX)
ax.set_ylim(0, K_YMAX)
ax.set_xlabel(r"Temperature, $T$/K")
ax.set_ylabel(r"Pressure, $p$/GPa")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_01_carbon." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch06_01_carbon.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Feature", "Temperature/K", "Pressure/GPa", "Status"])
    w.writerow(["graphite and diamond (lowest pressure of diamond stability)", "0",
                sig(rj_pts[0] * atm_GPa, 3), "extrapolated"])
    for T in (273.0, 298.15, 350.0, 400.0, 450.0):
        w.writerow(["graphite and diamond", f"{T:.2f}", sig(P_eq_rj(T) * atm_GPa, 3),
                    "calculated from calorimetric data"])
    w.writerow(["graphite and diamond", f"{T_rj_end:.0f}", sig(20000 * atm_GPa, 3),
                "calculated from calorimetric data"])
    w.writerow(["Section 5.3 estimate", "298.15", sig(P53, 3), "calculated, constant volume change"])
    w.writerow(["graphite, diamond, and liquid (triple point)", f"{gdl['T']:.0f}",
                fix(gdl["p"], 1), f"approximate, ±{gdl['T_unc']:.0f} K and ±{gdl['p_unc']:.0f} GPa"])
    w.writerow(["graphite, liquid, and vapor (triple point)", f"{glv['T']:.0f}",
                sig(glv["p"] / 1000, 2), "approximate"])

val.add("s61-fk-alt", (
    "Phase diagram of carbon on a linear pressure axis: diamond is stable only above a line "
    "that rises from about 1.3 GPa, graphite below it."))
val.add("s61-fk-long", (
    f"The horizontal axis shows temperature from 0 to {commas(fix(K_XMAX, 0))} K; the vertical axis "
    f"shows pressure from 0 to {K_YMAX:.0f} GPa on a linear scale. The graphite–diamond line, "
    f"drawn solid between {273} and {T_rj_end:.0f} K where it is calculated from calorimetric "
    f"data, rises from {sig(P_eq_rj(273.0) * atm_GPa, 2)} to {sig(20000 * atm_GPa, 2)} GPa; a "
    f"dashed extrapolation reaches {sig(rj_pts[0] * atm_GPa, 2)} GPa at 0 K. Diamond is labeled "
    f"above the line and graphite below it. An open diamond at 298.15 K and {sig(P53, 2)} GPa "
    f"marks the estimate of Section 5.3, just below the line. Dashed, approximate lines continue "
    f"the graphite–diamond line to a triple point of graphite, diamond, and liquid near "
    f"{commas(sig(gdl['T'], 2))} K and {fix(gdl['p'], 1)} GPa, drawn with error bars of "
    f"{gdl['T_unc']:.0f} K and {gdl['p_unc']:.0f} GPa, and from there down to a triple point of "
    f"graphite, liquid, and vapor near {commas(sig(glv['T'], 1))} K and {sig(glv['p'], 2)} MPa, "
    f"which lies on the temperature axis at this scale. The liquid is labeled at the right."))

# =======================================================================================
# Exercises and problems
# =======================================================================================
# E1 phase of water at four conditions
vp_by_T = {r["T"]: r["p"] for r in vp_rows}
e1 = [(300.0, 1.00), (250.0, 1.00), (400.0, 1.00), (700.0, 300.0)]
for k, (T, p) in enumerate(e1, start=1):
    val.add(f"s61-e1-T{k}", f"{T:.0f}")
    val.add(f"s61-e1-p{k}", fix(p, 2) if p < 10 else f"{p:.0f}")
val.add("s61-e1-pv300", sig(vp_by_T[300.0], 3))
val.add("s61-e1-pv400", sig(vp_by_T[400.0], 3))
assert vp_by_T[300.0] < 1.0 < vp_by_T[400.0]
assert 250.0 < Tm_normal and 700.0 > Tc_w and 300.0 > pc_w / BAR
# E2 dry ice (values above)
# E3 math skill: decades and the halfway point
e3_half = 10 ** 3.5
val.add("s61-e3-half", sig(e3_half / 1000, 3))             # kPa
val.add("s61-e3-pcPa", sig(pc_w, 4))                        # 22060000 -> written in sci. notation
val.add("s61-e3-pc-mant", fix(pc_w / 1e7, 4))
assert abs(e3_half / p298 - 1) < 0.01
# E4 normal and standard boiling points by linear interpolation
p370, p375 = float(sig(vp_by_T[370.0], 4)), float(sig(vp_by_T[375.0], 4))
e4_slope = float(sig((p375 - p370) / 5.0, 4))
e4_dT = 0.01325 / e4_slope
val.add("s61-e4-T1", "370")
val.add("s61-e4-T2", "375")
val.add("s61-e4-dTint", "5")
val.add("s61-e3-pc-exp", "7")
val.add("s61-p3-T1", "290")
val.add("s61-p3-T2", "300")
val.add("s61-p3-T3", "304")
val.add("s61-e4-p370", sig(p370, 4))
val.add("s61-e4-p375", sig(p375, 4))
val.add("s61-e4-dp", sig(p375 - p370, 4))
val.add("s61-e4-slope", sig(e4_slope, 4))
val.add("s61-e4-ratio", "1.01325")
val.add("s61-e4-dpatm", "0.01325")
val.add("s61-e4-dT", sig(e4_dT, 2))
assert abs(e4_dT - (Tb_normal - Tb_std)) < 0.03
# E5 path around the critical point of water (values from E1 and the critical constants)
e5_p, e5_T = 300.0, 700.0
val.add("s61-e5-p", f"{e5_p:.0f}")
val.add("s61-e5-T", f"{e5_T:.0f}")
# E6 compression factor of supercritical CO2 at 320 K and 200 bar
e6_rho = float(sig(iso[200.0]["rho"], 4))
e6_id = float(sig(200.0 * BAR / (R_EOS * 320.0) / 1000, 4))
e6_Z = e6_id / e6_rho
assert sig(e6_Z, 3) == sig(200.0 * BAR / (iso[200.0]["rho"] * 1000 * R_EOS * 320.0), 3)
val.add("s61-e6-rho", sig(e6_rho, 4))
val.add("s61-e6-id", sig(e6_id, 4))
val.add("s61-e6-Z", sig(e6_Z, 3))
val.add("s61-R-SI", sig(R_EOS, 5))
val.add("s61-e6-pPa", "2.00e7")
assert abs(float(sig(200.0 * BAR / (float(sig(R_EOS, 5)) * 320.0) / 1000, 4)) - e6_id) < 1e-9
val.add("s61-e6-ratio", sig(1 / float(sig(e6_Z, 3)), 2))
val.add("s61-rj-0-atm", f"{RJ['value'][0]['p']:.0f}")
val.add("s61-rj-p2-atm", f"{rj_pts[470]:.0f}")
# P1 how fast the density changes with pressure at 320 K
r1, r25, r75, r100 = (float(sig(iso[p]["rho"], 4)) for p in (1.0, 25.0, 75.0, 100.0))
p1_lo = float(sig((r25 - r1) / 24.0, 3))
p1_hi = float(sig((r100 - r75) / 25.0, 3))
val.add("s61-p1-wlo", "24")
val.add("s61-p1-whi", "25")
val.add("s61-p1-dlo", sig(r25 - r1, 4))
val.add("s61-p1-dhi", sig(r100 - r75, 4))
val.add("s61-p1-lo", sig(p1_lo, 3))
val.add("s61-p1-hi", sig(p1_hi, 3))
val.add("s61-p1-ratio", sig(p1_hi / p1_lo, 2))
p1_id = float(sig(1 / (R_LBAR * 320.0), 3))     # ideal gas: 1/(RT) per bar, mol L-1 bar-1
val.add("s61-p1-id", sig(p1_id, 3))
val.add("s61-p1-RT", sig(R_LBAR * 320.0, 4))
val.add("s61-p1-idratio", sig(p1_hi / p1_id, 2))
# P2 carbon (values above); graphite at 1 atm and 4000 K
val.add("s61-p2-T", "4000")
assert glv["p"] * 1e6 > ATM
# P3 sealed tube of CO2 filled at the critical density
p3 = []
for T in (290.0, 300.0, 304.0):
    rl3, rv3 = float(sig(sat_c_by_T[T]["rho_liquid"], 3)), float(sig(sat_c_by_T[T]["rho_vapor"], 3))
    rc3 = float(sig(rhoc_c, 3))
    frac = (rc3 - rv3) / (rl3 - rv3)
    k = f"{T:.0f}"
    val.add(f"s61-p3-l{k}", sig(rl3, 3))
    val.add(f"s61-p3-v{k}", sig(rv3, 3))
    val.add(f"s61-p3-f{k}", sig(frac, 2))
    p3.append(frac)
assert all(0.4 < f < 0.6 for f in p3)
# a tube filled at a lower density, 5.00 mol L-1: its liquid is gone before Tc
p3_low = 5.00
val.add("s61-p3-low", fix(p3_low, 2))
f290 = (p3_low - float(sig(sat_c_by_T[290.0]["rho_vapor"], 3))) / (
    float(sig(sat_c_by_T[290.0]["rho_liquid"], 3)) - float(sig(sat_c_by_T[290.0]["rho_vapor"], 3)))
val.add("s61-p3-flow290", sig(f290, 2))
assert sat_c_by_T[295.0]["rho_vapor"] < p3_low < sat_c_by_T[300.0]["rho_vapor"]
val.add("s61-p3-Tgone-lo", "295")
val.add("s61-p3-Tgone-hi", "300")
val.add("s61-p3-v295", sig(sat_c_by_T[295.0]["rho_vapor"], 3))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print(f"water: Tb {Tb_normal:.4f}, Tb(1 bar) {Tb_std:.4f}, Tm(1 atm) {Tm_normal:.6f}, "
      f"p298 {p298:.1f} Pa, ratio {ratio_w:.0f}, T(ice VI, 1 GPa) {T_VI:.2f}, QE Tsub {qe_Tsub:.2f}")
print(f"CO2: Tt {Tt_c}, pt {pt_c / BAR:.4f} bar = {pt_c / ATM:.3f} atm, melt top {T_mtop:.2f} K, "
      f"psub(170) {p_sub_c(170) / BAR:.4f} bar")
print(f"cylinder: n {ex_n}, rho {ex_rho}, x {ex_x:.4f} (true {x_true:.4f}), Vl {ex_Vl}, pid {ex_pid}")
print(f"carbon: P(298.15) {P298:.3f} GPa = {P_eq_rj(298.15):.0f} atm; P(300) {P_eq_rj(300):.0f} atm;"
      f" T(20000 atm) {T_rj_end:.1f} K; 5.3 estimate {P53:.3f} GPa")
print(f"E4 dT {e4_dT:.4f} vs {Tb_normal - Tb_std:.4f}; E6 Z {e6_Z:.4f}; P1 {p1_lo} {p1_hi}; P3 {p3}")
