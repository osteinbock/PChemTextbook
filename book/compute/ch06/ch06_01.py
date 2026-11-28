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
    estimate of the pressure at 298.15 K, recomputed here only as a check: the text and figure use
    the values compute/out/ch05_03.tex prints, read from the book's copy if the sandbox has a
    placeholder);
  standards.atm, standards.p_standard; constants.R_reference_eos (to reduce NIST densities).
Values that Section 1.4 printed (critical constants) are recomputed here and checked against
compute/out/ch01_04.tex. Chosen inputs (example amounts, pressures, temperatures) are set here
once and reach the text through \\val like every computed value.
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


def decimals(text):
    """Number of decimal places in a printed value."""
    return len(text.split(".")[1]) if "." in text else 0


def diff_printed(a, b):
    """a - b for two printed values, to the decimal places the less precise one justifies."""
    return fix(float(a) - float(b), min(decimals(a), decimals(b)))


def sci(x, d):
    """x in the e-notation siunitx reads, d decimals in the mantissa (2.00e7)."""
    m, e = f"{x:.{d}e}".split("e")
    return f"{m}e{int(e)}"


SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
NUM_WORDS = dict(enumerate("zero one two three four five six seven eight nine".split()))


def other_section(name, need=None):
    """Values another section printed (compute/out/<name>.tex). If the sandbox copy lacks the key
    `need` (a placeholder chapter), read the book's copy instead."""
    paths = [os.path.join(ROOT, "compute", "out", name + ".tex"),
             os.path.join(ROOT, "..", "..", "book", "compute", "out", name + ".tex")]
    for path in paths:
        vals = {}
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("\\opchemsetval{"):
                    key, text = line.strip()[len("\\opchemsetval{"):-1].split("}{", 1)
                    vals[key] = text
        if need is None or need in vals:
            return vals
    raise KeyError((name, need))


S14 = other_section("ch01_04")
S53 = other_section("ch05_03", need="s53-di-p-GPa")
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
# triple-point pressure: one printed form for the whole chapter, 611.657 Pa (chapter editor, C3)
PT_W_TXT = sig(pt_w, 6)
val.add("s61-w-pt", PT_W_TXT)
val.add("s61-w-pt-r", sig(pt_w, 3))             # 612 Pa in running prose (D24: at most three figures)
val.add("s61-w-Tc", fix(Tc_w, 2))
val.add("s61-w-pc", fix(pc_w / BAR, 2))
# Section 1.4 printed the same critical constants (its table): they must agree
assert S14["s14-tab-h2o-Tc"] == fix(Tc_w, 2) and S14["s14-tab-h2o-pc"] == fix(pc_w / BAR, 2)
val.add("s61-w-Tb", fix(Tb_normal, 2))
val.add("s61-w-Tb-C", fix(Tb_normal - 273.15, 2))
val.add("s61-w-Tbstd", fix(Tb_std, 2))
val.add("s61-w-Tb-diff", fix(float(fix(Tb_normal, 2)) - float(fix(Tb_std, 2)), 2))
# normal melting point as Chapters 1-5 print it (273.15 K); the 7 mK shift from the triple point
# is Section 6.3's (chapter editor, flags C2 and C9)
val.add("s61-w-Tm", fix(Tm_normal, 2))
assert fix(Tm_normal, 2) == "273.15"
val.add("s61-w-p298-kPa", sig(p298 / 1000, 3))
val.add("s61-T298", "298.15")
val.add("s61-Troom", "298")                     # room temperature in prose (D24, formatting.md section 7)
val.add("s61-atm", "1")                          # 1 atm and 1 bar as named pressures
val.add("s61-bar", "1")
val.add("s61-mc-C", "100")                       # the everyday boiling point the misconception names
val.add("s61-mc-K", fix(100 + 273.15, 2))
val.add("s61-sqrt10", sig(math.sqrt(10), 2))
val.add("s61-tick-lo", "3")                      # exponents of the two ticks in the Math note
val.add("s61-tick-hi", "4")
val.add("s61-atm-Pa", f"{ATM:.0f}")
val.add("s61-atm-bar", fix(ATM / BAR, 5))
# pressure range of the liquid-vapor line: factors of ten
ratio_w = pc_w / pt_w
val.add("s61-w-pratio", sig(ratio_w, 2))                  # 36000
val.add("s61-w-decades", fix(math.log10(ratio_w), 2))
pc_exp = int(math.floor(math.log10(pc_w)))
val.add("s61-e3-pc-exp", f"{pc_exp}")
val.add("s61-e3-pc-mant", fix(pc_w / 10 ** pc_exp, 4))
val.add("s61-e3-pc-mant-r", sig(pc_w / 10 ** pc_exp, 3))   # 2.21, running prose (D24)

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

# quick example: ice warmed from 250 K at a chosen 1.00 kPa, just above the triple-point pressure
# (freeze-drying belongs to Section 6.3; chapter editor, flag C10)
qe_p, qe_T0 = 1000.0, 250.0
assert pt_w < qe_p and p_sub_w(qe_T0) < qe_p        # ice is the stable phase at the start
qe_Tm = bisect(lambda T: p_melt_ih(T) - qe_p, 273.0, Tt_w - 1e-9)
qe_Tb = T_at_vp(qe_p, vp_T, vp_p)
assert Tt_w < qe_Tb < 285.0
val.add("s61-qe-p", fix(qe_p / 1000, 2))             # kPa
val.add("s61-qe-T0", f"{qe_T0:.0f}")
val.add("s61-qe-pt-ratio", sig(qe_p / float(PT_W_TXT), 2))
qe_Tm_txt = val.add("s61-qe-Tm", fix(qe_Tm, 2))
qe_Tb_txt = val.add("s61-qe-Tb", fix(qe_Tb, 2))     # to 0.01 K like the melting point (flag N4)
val.add("s61-qe-span", fix(qe_Tb - qe_Tm, 2))      # guard digits, rounded once (PC-031, D24): 6.96 K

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
ax.text(205, 3e4, "ice", ha="center", va="center", fontsize=8)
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
    w.writerow(["triple point (ice Ih, liquid, vapor)", fix(Tt_w, 2), PT_W_TXT])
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
    "Phase diagram of water on a logarithmic pressure axis: three lines meet at the triple point, "
    "and the vapor-pressure curve ends at the critical point."))   # PC-014
assert len(val.items[-1][1]) <= 150
tp_open = tpr[:3]
val.add("s61-fw-long", (
    f"The horizontal axis shows temperature from {W_XMIN:.0f} to {W_XMAX:.0f} K; the vertical axis "
    f"shows pressure on a logarithmic scale from {W_YMIN:.0f} Pa to {W_YMAX / 1e9:.0f} GPa "
    f"(10{f'{math.log10(W_YMAX):.0f}'.translate(SUP)} Pa). The sublimation curve rises from "
    f"{W_YMIN:.0f} Pa at {sig(T_sub_1Pa, 3)} K to the triple point (filled circle), "
    f"{fix(Tt_w, 2)} K and {PT_W_TXT} Pa. The vapor-pressure curve rises from there to the "
    f"critical point (filled circle), {fix(Tc_w, 2)} K and {fix(pc_w / BAR, 2)} bar, where it "
    f"ends. The melting line of ice Ih climbs almost vertically and leans slightly to lower "
    f"temperature, reaching {sig(tp13['p'], 3)} MPa at {fix(tp13['T'], 1)} K; above that the "
    f"liquid borders high-pressure ices, and the line reaches {W_YMAX / 1e9:.0f} GPa at "
    f"{sig(T_VI, 3)} K. Open circles mark {NUM_WORDS[len(tp_open)]} triple points of the liquid with two "
    f"ices, from {sig(tp_open[0]['p'], 3)} to {sig(tp_open[-1]['p'], 3)} MPa. A dashed line at "
    f"1 atm ({commas(f'{ATM:.0f}')} Pa) meets the melting line at {fix(Tm_normal, 2)} K and the "
    f"vapor-pressure curve at {fix(Tb_normal, 2)} K (open squares). Areas are labeled ice, other "
    f"ices, liquid, vapor, and supercritical fluid; dotted guides at the critical temperature and "
    f"pressure are not phase boundaries."))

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
# triple-point pressure of CO2: one printed form for the chapter, 5.18 bar (chapter editor, C3)
pt_c_txt = val.add("s61-c-pt-bar", sig(pt_c / BAR, 3))
val.add("s61-c-pt-atm", sig(float(pt_c_txt) / float(fix(ATM / BAR, 5)), 3))
assert sig(float(pt_c_txt) / float(fix(ATM / BAR, 5)), 3) == sig(pt_c / ATM, 3)
val.add("s61-c-Tdry", fix(T_dry, 1))
val.add("s61-c-Tdry-C", fix(T_dry - 273.15, 1).lstrip("-"))     # printed with a minus sign
assert T_dry < 273.15
val.add("s61-c-Tc", fix(Tc_c, 2))
val.add("s61-c-pc", fix(pc_c / BAR, 2))
assert S14["s14-tab-co2-Tc"] == fix(Tc_c, 2) and S14["s14-tab-co2-pc"] == fix(pc_c / BAR, 2)
val.add("s61-c-Tc-C", fix(float(fix(Tc_c, 2)) - 273.15, 2))
val.add("s61-c-rhoc", sig(rhoc_c, 4))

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
val.add("s61-ex-m", fix(ex_m, 2))
val.add("s61-ex-mg", f"{ex_m * 1000:.0f}")
assert sig(float(f"{ex_m * 1000:.0f}") / M_p, 3) == sig(ex_n, 3)
val.add("s61-ex-V", fix(ex_V, 1))
val.add("s61-ex-M", sig(M_co2, 4))
val.add("s61-ex-n", sig(ex_n, 3))
rho_txt = val.add("s61-ex-rho", sig(ex_rho, 3))
rl_txt = val.add("s61-ex-rhol", sig(rl, 3))
rv_txt = val.add("s61-ex-rhov", sig(rv, 3))
# differences keep the decimals of the less precise input (10.2 - 4.77 = 5.4)
num_txt = val.add("s61-ex-num", diff_printed(rho_txt, rv_txt))
den_txt = val.add("s61-ex-den", diff_printed(rl_txt, rv_txt))
n_fig = min(len(num_txt.replace(".", "").lstrip("0")), len(den_txt.replace(".", "").lstrip("0")))
ex_x = float(num_txt) / float(den_txt)
x_txt = val.add("s61-ex-x", sig(ex_x, n_fig))
ex_Vl = float(sig(float(x_txt) * ex_V, n_fig))
val.add("s61-ex-Vl", sig(ex_Vl, n_fig))
val.add("s61-ex-Vv", diff_printed(fix(ex_V, 1), sig(ex_Vl, n_fig)))
ex_pid = float(sig(ex_n * R_LBAR * cyl_T / ex_V, 3))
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
    w.writerow(["triple point", fix(Tt_c, 2), pt_c_txt])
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
    f"ends, and the melting line rises steeply and leans to higher temperature, reaching "
    f"{commas(fix(C_YMAX, 0))} bar at {sig(T_mtop, 3)} K. A dashed line at 1 atm "
    f"({fix(ATM / BAR, 5)} bar) lies below the triple point and meets only the sublimation curve, "
    f"at {fix(T_dry, 1)} K, marked as dry ice. Areas are labeled solid, liquid, gas, and "
    f"supercritical fluid; dotted guides at the critical temperature and pressure are not phase "
    f"boundaries."))

# ---------------------------------------------------------------------------------------
# Coexisting densities and the 320 K isotherm (critical point, supercritical fluid)
# ---------------------------------------------------------------------------------------
val.add("s61-co-T1", "220")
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
rj_pts = {r["T"]: r["p"] for r in RJ["value"]}
assert all(r["p_unit"] == "atm" for r in RJ["value"])
# temperature range of Eq. 38 as the registry states it ("T = 273 to 1400 K, ...")
T_valid_lo, T_valid_hi = (float(t) for t in re.search(r"T = (\d+) to (\d+) K", eq["valid"]).groups())
T_rj_end = max(rj_pts)          # 470 K, the paper's last stated point (about 20,000 atm)
# the paper's own rounded statements: about 16,000 atm at 300 K, about 20,000 atm at 470 K
assert abs(P_eq_rj(300.0) / rj_pts[300] - 1) < 0.02
assert abs(P_eq_rj(T_rj_end) / rj_pts[T_rj_end] - 1) < 0.02
assert T_valid_lo < 298.15 and T_rj_end < T_valid_hi
P298 = P_eq_rj(298.15) * atm_GPa
rj298_txt = val.add("s61-rj-298", sig(P298, 2))
rj0_txt = val.add("s61-rj-0", sig(rj_pts[0] * atm_GPa, 2))
val.add("s61-rj-T2", f"{T_rj_end:.0f}")
rjp2_txt = val.add("s61-rj-p2", sig(rj_pts[T_rj_end] * atm_GPa, 2))
val.add("s61-rj-Tlo", f"{T_valid_lo:.0f}")
# Section 5.3's estimate at 298.15 K (constant volume change): the value 5.3 prints, and its
# three-figure value to place the point; recomputed here only as a check
val.add("s61-c53-p", S53["s53-di-p-GPa"])
P53 = float(S53["s53-di-p-GPa3"])
dG = C["dHf_298_s_diamond"]["value"] * 1000 - 298.15 * (C["S_298_s_diamond"]["value"]
                                                       - C["S_298_s"]["value"])
dV = (C["Vm_298_s_diamond"]["value"] - C["Vm_298_s"]["value"]) * 1e-6
assert abs((PSTD + dG / (-dV)) / GPA - P53) < 0.006
assert abs(P53 / P298 - 1) < 0.1
val.add("s61-dia-Vm", f"{C['Vm_298_s_diamond']['value']:.3f}")
val.add("s61-gra-Vm", f"{C['Vm_298_s']['value']:.3f}")
kp = C["phase_diagram_key_points"]["value"]
gdl, gdl_later, glv = kp[0], kp[1], kp[3]
assert gdl["p_unit"] == "GPa" and glv["p_unit"] == "MPa" and "later" in gdl_later["feature"]
val.add("s61-gdl-T", sig(gdl["T"], 2))
val.add("s61-gdl-p", fix(gdl["p"], 1))
val.add("s61-gdl-punc", sig(gdl["p_unc"], 1))
val.add("s61-gdl-Tmin", sig(gdl_later["T_min"], 2))
val.add("s61-gdl-Tmax", sig(gdl_later["T_max"], 2))
val.add("s61-glv-T", sig(glv["T"], 1))
val.add("s61-glv-p", sig(glv["p"], 1))                 # MPa; the source gives "~10 MPa"
val.add("s61-glv-atm", sig(glv["p"] * 1e6 / ATM, 1))   # one figure, like the source
glv_bar_txt = val.add("s61-glv-bar", sig(glv["p"] * 1e6 / BAR, 1))

# ---------------------------------------------------------------------------------------
# Figure 3: carbon, linear GPa axes; (a) the calculated graphite-diamond line, (b) the whole
# diagram, approximate at high temperature
# ---------------------------------------------------------------------------------------
KA_XMAX, KA_YMIN, KA_YMAX = 500.0, 1.2, 2.2
K_XMAX, K_YMIN, K_YMAX = 6000.0, -0.4, 14.5
GOLD_TINT = "#E7DCC4"
T_rj = np.linspace(T_valid_lo, T_rj_end, 60)
P_rj = np.array([P_eq_rj(T) for T in T_rj]) * atm_GPa
P_rj0 = rj_pts[0] * atm_GPa
box_T0, box_T1 = gdl_later["T_min"], gdl_later["T_max"]
box_p0, box_p1 = gdl["p"] - gdl["p_unc"], gdl["p"] + gdl["p_unc"]
box_Tm = 0.5 * (box_T0 + box_T1)

fig, (axa, axb) = plt.subplots(2, 1, figsize=(3.25, 4.7),
                               gridspec_kw={"height_ratios": [1.0, 1.3], "hspace": 0.42})
# (a) calculated line, extrapolation to 0 K, the estimate of Section 5.3
axa.plot([0.0, T_valid_lo], [P_rj0, P_rj[0]], color=GARNET, lw=1.0, ls=(0, (4, 2)))
axa.plot(T_rj, P_rj, color=GARNET, lw=LW)
axa.plot([298.15], [P53], "D", mfc="white", mec=BLUE, mew=0.9, ms=3.8, zorder=6)
axa.text(150, 1.98, "diamond", ha="center", va="center", fontsize=8)
axa.text(440, 1.40, "graphite", ha="center", va="center", fontsize=8)
axa.annotate("calculated", xy=(400, P_eq_rj(400.0) * atm_GPa), xytext=(420, 1.66), fontsize=7.5,
             ha="left", va="center",
             arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2))
axa.annotate("extrapolated", xy=(90, P_rj0 + (P_rj[0] - P_rj0) * 90 / T_valid_lo), xytext=(20, 1.62),
             fontsize=7.5, ha="left", va="center",
             arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2))
axa.annotate("simpler estimate", xy=(298.15, P53), xytext=(150, 1.36), fontsize=7.5, ha="left",
             va="center", color=BLUE,
             arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=3))
axa.text(0.02, 0.95, "(a)", transform=axa.transAxes, ha="left", va="top", fontsize=8)
axa.set_xlim(0, KA_XMAX)
axa.set_ylim(KA_YMIN, KA_YMAX)
axa.set_xlabel(r"Temperature, $T$/K")
axa.set_ylabel(r"Pressure, $p$/GPa")
# (b) the whole diagram
axb.add_patch(plt.Rectangle((box_T0, box_p0), box_T1 - box_T0, box_p1 - box_p0, facecolor=GOLD_TINT,
                            edgecolor=SLATE, lw=0.7, zorder=3))
axb.plot([0.0, T_valid_lo], [P_rj0, P_rj[0]], color=GARNET, lw=1.0, ls=(0, (4, 2)))
axb.plot([T_rj_end, box_Tm], [P_rj[-1], gdl["p"]], color=GARNET, lw=1.0, ls=(0, (4, 2)), zorder=2)
axb.plot(T_rj, P_rj, color=GARNET, lw=LW)
axb.plot([glv["T"]], [glv["p"] / 1000], "o", color=SLATE, ms=3.6, zorder=5)
axb.text(1500, 9.0, "diamond", ha="center", va="center", fontsize=8)
axb.text(2600, 3.0, "graphite", ha="center", va="center", fontsize=8)
axb.text(5450, 7.0, "liquid", ha="center", va="center", fontsize=8)
axb.text(box_T1 + 120, gdl["p"], "triple\npoint", ha="left", va="center", fontsize=7.5,
         linespacing=1.0)
axb.text(glv["T"], 1.4, "triple point", ha="center", va="center", fontsize=7.5)
axb.text(0.02, 0.96, "(b)", transform=axb.transAxes, ha="left", va="top", fontsize=8)
axb.set_xlim(0, K_XMAX)
axb.set_ylim(K_YMIN, K_YMAX)
K_TICKS = list(range(0, int(K_YMAX) + 1, 2))
axb.set_yticks(K_TICKS)
axb.set_xlabel(r"Temperature, $T$/K")
axb.set_ylabel(r"Pressure, $p$/GPa")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch06_01_carbon." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch06_01_carbon.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Feature", "Temperature/K", "Pressure/GPa", "Status"])
    w.writerow(["graphite and diamond (lowest pressure of diamond stability)", "0",
                sig(P_rj0, 3), "extrapolated"])
    for T in (T_valid_lo, 298.15, 350.0, 400.0, 450.0, T_rj_end):
        w.writerow(["graphite and diamond", f"{T:.2f}", sig(P_eq_rj(T) * atm_GPa, 3),
                    "calculated from calorimetric and density data"])
    w.writerow(["simpler estimate, constant volume change", "298.15", S53["s53-di-p-GPa"], "calculated"])
    w.writerow(["graphite, diamond, and liquid (triple point)",
                f"{box_T0:.0f}–{box_T1:.0f}", fix(gdl["p"], 1),
                f"approximate: temperature range of later experiments; pressure of the first "
                f"estimate, ±{gdl['p_unc']:.0f} GPa"])
    w.writerow(["graphite, liquid, and vapor (triple point)", f"{glv['T']:.0f}",
                sig(glv["p"] / 1000, 1), "approximate"])

val.add("s61-fk-alt", (
    f"Phase diagram of carbon in two panels: diamond is stable only above a line rising from about "
    f"{rj0_txt} GPa; the high-temperature part is approximate."))
val.add("s61-fk-long", (
    f"Panel (a) shows temperature from 0 to {KA_XMAX:.0f} K and pressure from {fix(KA_YMIN, 1)} to "
    f"{fix(KA_YMAX, 1)} GPa. The graphite–diamond line, solid from {T_valid_lo:.0f} to "
    f"{T_rj_end:.0f} K where it is calculated from calorimetric and density data, rises from "
    f"{sig(P_rj[0], 2)} to {rjp2_txt} GPa; a dashed extrapolation reaches {rj0_txt} GPa at 0 K. "
    f"Diamond lies above the line, graphite below. An open diamond at 298.15 K and about "
    f"{S53['s53-di-p-GPa']} GPa, just below the line, marks a simpler estimate that takes the volume change as constant. "
    f"Panel (b) shows the whole diagram, temperature from 0 to {commas(fix(K_XMAX, 0))} K and "
    f"pressure from 0 to {K_TICKS[-1]} GPa. A dashed straight guide continues the graphite–diamond "
    f"line to a shaded box, the approximate graphite–diamond–liquid triple point, from "
    f"{commas(f'{box_T0:.0f}')} to {commas(f'{box_T1:.0f}')} K and from {fix(box_p0, 1)} to "
    f"{fix(box_p1, 1)} GPa. A filled circle near {commas(sig(glv['T'], 1))} K on the temperature "
    f"axis marks the graphite–liquid–vapor triple point, about {sig(glv['p'], 1)} MPa. Melting "
    f"lines are not drawn; the liquid is labeled at the right."))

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
# E2 counting phases (values above: normal melting and boiling points, triple points)
# E3 dry ice (values above)
# E4 math skill: decades, and where the triple-point pressure sits within its decade
e3_half = 10 ** 3.5                                          # Math note: halfway, 10^3 to 10^4 Pa
val.add("s61-e3-half", sig(e3_half / 1000, 3))             # kPa
e3_lo = int(math.floor(math.log10(pt_w)))
val.add("s61-e3b-lo", f"{e3_lo}")
val.add("s61-e3b-hi", f"{e3_lo + 1}")
e3b_ratio_txt = val.add("s61-e3b-ratio", sig(pt_w / 10 ** e3_lo, 6))
val.add("s61-e3b-frac", sig(math.log10(float(e3b_ratio_txt)), 2))
# E5 normal and standard boiling points by linear interpolation
e4_T1, e4_T2 = 370.0, 375.0                                  # neighboring rows of the table
p370_txt, p375_txt = fix(vp_by_T[e4_T1], 4), fix(vp_by_T[e4_T2], 4)
dp_txt = diff_printed(p375_txt, p370_txt)
e4_slope = float(sig(float(dp_txt) / (e4_T2 - e4_T1), 4))
ratio_txt = fix(ATM / PSTD, 5)
dpatm_txt = fix((ATM - PSTD) / BAR, 5)
e4_dT = float(dpatm_txt) / e4_slope
val.add("s61-e4-T1", f"{e4_T1:.0f}")
val.add("s61-e4-T2", f"{e4_T2:.0f}")
val.add("s61-e4-dTint", f"{e4_T2 - e4_T1:.0f}")
val.add("s61-e4-p370", p370_txt)
val.add("s61-e4-p375", p375_txt)
val.add("s61-e4-dp", dp_txt)
val.add("s61-e4-slope", sig(e4_slope, 4))
val.add("s61-e4-ratio", ratio_txt)
val.add("s61-e4-dpatm", dpatm_txt)
val.add("s61-e4-dT", sig(e4_dT, 2))
assert abs(e4_dT - (Tb_normal - Tb_std)) < 0.03
# E6 path around the critical point of water (values from E1 and the critical constants)
e5_p, e5_T = 300.0, 700.0
val.add("s61-e5-p", f"{e5_p:.0f}")
val.add("s61-e5-T", f"{e5_T:.0f}")
# E7 compression factor of supercritical CO2 at 320 K and 200 bar
e6_p, e6_T = 200.0, 320.0
R5 = float(sig(R_EOS, 5))
e6_rho = float(sig(iso[e6_p]["rho"], 4))
idm3_txt = val.add("s61-e6-idm3", sig(e6_p * BAR / (R5 * e6_T), 4))     # mol m-3
L_PER_M3 = 1000
val.add("s61-L-per-m3", f"{L_PER_M3}")
e6_id = float(idm3_txt) / L_PER_M3                                      # mol L-1
e6_Z = e6_id / e6_rho
assert sig(e6_Z, 3) == sig(e6_p * BAR / (iso[e6_p]["rho"] * 1000 * R_EOS * e6_T), 3)
val.add("s61-e6-rho", sig(e6_rho, 4))
val.add("s61-e6-id", sig(e6_id, 4))
val.add("s61-e6-Z", sig(e6_Z, 3))
val.add("s61-R-SI", sig(R_EOS, 5))
val.add("s61-e6-pPa", sci(e6_p * BAR, 2))
val.add("s61-e6-ratio", sig(1 / float(sig(e6_Z, 3)), 2))
# P1 how fast the density changes with pressure at 320 K
t1, t25, t75, t100 = (sig(iso[p]["rho"], 4) for p in (1.0, 25.0, 75.0, 100.0))
dlo_txt, dhi_txt = diff_printed(t25, t1), diff_printed(t100, t75)
p1_lo = float(sig(float(dlo_txt) / (25.0 - 1.0), 3))
p1_hi = float(sig(float(dhi_txt) / (100.0 - 75.0), 3))
val.add("s61-p1-wlo", f"{25.0 - 1.0:.0f}")
val.add("s61-p1-whi", f"{100.0 - 75.0:.0f}")
val.add("s61-p1-dlo", dlo_txt)
val.add("s61-p1-dhi", dhi_txt)
val.add("s61-p1-lo", sig(p1_lo, 3))
val.add("s61-p1-hi", sig(p1_hi, 3))
val.add("s61-p1-ratio", sig(p1_hi / p1_lo, 2))
p1_id = float(sig(1 / (R_LBAR * 320.0), 3))     # ideal gas: 1/(RT) per bar, mol L-1 bar-1
val.add("s61-p1-id", sig(p1_id, 3))
val.add("s61-p1-RT", sig(R_LBAR * 320.0, 4))
val.add("s61-p1-idratio", sig(p1_hi / p1_id, 2))
# P2 carbon: the 298.15 K pressure against 1 atm; liquid carbon against liquid CO2
val.add("s61-p2-ratio", sig(float(rj298_txt) * GPA / ATM, 2))
val.add("s61-p2-co2ratio", sig(float(glv_bar_txt) / float(sig(pt_c / BAR, 3)), 1))
val.add("s61-p2-T", "4000")
assert glv["p"] * 1e6 > ATM
# P3 sealed tube of CO2 filled at the critical density (four figures, so that the second
# figure of each fraction does not depend on rounding the inputs)
rc3_txt = sig(rhoc_c, 4)
p3 = []
for T in (290.0, 300.0, 304.0):
    rl3_txt, rv3_txt = sig(sat_c_by_T[T]["rho_liquid"], 4), sig(sat_c_by_T[T]["rho_vapor"], 4)
    frac = float(diff_printed(rc3_txt, rv3_txt)) / float(diff_printed(rl3_txt, rv3_txt))
    true = (rhoc_c - sat_c_by_T[T]["rho_vapor"]) / (sat_c_by_T[T]["rho_liquid"] - sat_c_by_T[T]["rho_vapor"])
    assert sig(frac, 2) == sig(true, 2), (T, frac, true)
    k = f"{T:.0f}"
    val.add(f"s61-p3-T{len(p3) + 1}", k)
    val.add(f"s61-p3-l{k}", rl3_txt)
    val.add(f"s61-p3-v{k}", rv3_txt)
    val.add(f"s61-p3-f{k}", sig(frac, 2))
    p3.append(frac)
assert all(0.4 < f < 0.6 for f in p3)
# a tube filled at a lower density, 5.00 mol L-1: its liquid is gone before Tc
p3_low = 5.00
low_txt = val.add("s61-p3-low", fix(p3_low, 2))
f290 = float(diff_printed(low_txt, sig(sat_c_by_T[290.0]["rho_vapor"], 4))) / float(
    diff_printed(sig(sat_c_by_T[290.0]["rho_liquid"], 4), sig(sat_c_by_T[290.0]["rho_vapor"], 4)))
val.add("s61-p3-flow290", sig(f290, 2))
assert sat_c_by_T[295.0]["rho_vapor"] < p3_low < sat_c_by_T[300.0]["rho_vapor"]
val.add("s61-p3-Tgone-lo", "295")
val.add("s61-p3-Tgone-hi", "300")
val.add("s61-p3-v295", sig(sat_c_by_T[295.0]["rho_vapor"], 4))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print(f"water: Tb {Tb_normal:.4f}, Tb(1 bar) {Tb_std:.4f}, Tm(1 atm) {Tm_normal:.6f}, "
      f"p298 {p298:.1f} Pa, ratio {ratio_w:.0f}, T(ice VI, 1 GPa) {T_VI:.2f}, QE Tm {qe_Tm:.5f} Tb {qe_Tb:.3f}")
print(f"CO2: Tt {Tt_c}, pt {pt_c / BAR:.4f} bar = {pt_c / ATM:.3f} atm, melt top {T_mtop:.2f} K, "
      f"psub(170) {p_sub_c(170) / BAR:.4f} bar")
print(f"cylinder: n {ex_n}, rho {ex_rho}, x {ex_x:.4f} (true {x_true:.4f}), Vl {ex_Vl}, pid {ex_pid}")
print(f"carbon: P(298.15) {P298:.3f} GPa = {P_eq_rj(298.15):.0f} atm; P(300) {P_eq_rj(300):.0f} atm;"
      f" T(20000 atm) {T_rj_end:.1f} K; 5.3 estimate {P53:.3f} GPa")
print(f"E4 dT {e4_dT:.4f} vs {Tb_normal - Tb_std:.4f}; E6 Z {e6_Z:.4f}; P1 {p1_lo} {p1_hi}; P3 {p3}")
