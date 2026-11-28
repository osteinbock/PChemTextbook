"""Section 1.4 The van der Waals equation and the critical point: every number, both figures
and their data.

Writes compute/out/ch01_04.tex (values for the text, table, boxes, exercises, solutions, alt
text and long descriptions) and figures/ch01_04_isotherms.{pdf,svg,csv},
figures/ch01_04_corresponding.{pdf,svg,csv}.

Registry inputs: critical constants (Tc, pc, rhoc) of He, H2, N2, Ar, CH4, CO2, NH3, H2O; the CO2
saturation curve and 300 K and 320 K isotherms; the N2 300 K isotherm; the isotherms of N2, Ar,
CH4 and CO2 at T = 1.2 Tc and 2.0 Tc (corresponding states). The measured Boyle temperatures and
the second virial coefficient of argon are Section 1.3's, read from compute/out/ch01_03.tex
(chapter flag C9), so the two sections cannot disagree. The van der Waals constants are
not stored: they follow from the measured Tc and pc, a = 27 R^2 Tc^2/(64 pc), b = R Tc/(8 pc)
(registry 'derive' note on rhoc). Input conditions (amounts, temperatures, pressures,
volumes) are chosen here, once, and reach the text through \\val like every computed result.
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
from registry import DATA, ROOT, Values, const, gas_constant, species  # noqa: E402

R_SI = gas_constant()          # J K-1 mol-1 (exact: k_B N_A)
BAR = 1e5                      # Pa per bar (definition of the bar)
LITRE = 1e-3                   # m3 per L
# L bar K-1 mol-1: the five-figure value that Section 1.1 states for every calculation in the
# book (s11-R-lbar), so that the table's a and b reproduce from the R printed there (flag C2)
R = round(R_SI / (BAR * LITRE), 6)
# R built into the NIST reference equations of state: used only to reduce NIST densities
# to Z (registry constants.R_reference_eos, shared with Section 1.3, flag C10)
R_EOS = const("R_reference_eos")   # J K-1 mol-1


def section13_values():
    """The values Section 1.3 printed (compute/out/ch01_03.tex). The measured Boyle temperatures
    and second virial coefficients are computed once, in compute/ch01/ch01_03.py, and this
    section compares the van der Waals results with them (flag C9). build_figures.ps1 runs
    ch01_03.py before this script; a stale file stops the run."""
    out = os.path.join(ROOT, "compute", "out", "ch01_03.tex")
    src = [os.path.join(ROOT, "compute", "ch01", "ch01_03.py"),
           os.path.join(ROOT, "registry", "data.json")]
    assert all(os.path.getmtime(out) >= os.path.getmtime(f) for f in src), \
        "run compute/ch01/ch01_03.py first"
    vals = {}
    with open(out, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("\\opchemsetval{"):
                key, text = line.strip()[len("\\opchemsetval{"):-1].split("}{", 1)
                vals[key] = text
    return vals


S13 = section13_values()

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB = "#2C2A29", "#565554"
DASHES = ["-", (0, (5, 2)), (0, (6, 2, 1.5, 2)), (0, (1.2, 1.6))]


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    d = max(d, 0)
    return f"{round(x, d):.{d}f}"


def fix(x, d):
    """x with d decimal places."""
    return f"{x:.{d}f}"


TC_DEC, PC_DEC = 2, 2           # decimals of Tc and pc as printed in the table


def vdw_ab(sp):
    """van der Waals constants (bar L2 mol-2, L mol-1) from the measured critical constants,
    rounded as the table prints them, so that the table reproduces from its own entries."""
    Tc, pc = round(species(sp, "Tc"), TC_DEC), round(species(sp, "pc"), PC_DEC)
    return 27 * R**2 * Tc**2 / (64 * pc), R * Tc / (8 * pc)


def p_vdw(Vm, T, a, b):
    """van der Waals pressure (bar) at molar volume Vm (L mol-1)."""
    return R * T / (Vm - b) - a / Vm**2


def cubic(Vm, T, p, a, b):
    """The van der Waals equation as a cubic in Vm, divided by p (L3 mol-3)."""
    return Vm**3 - (b + R * T / p) * Vm**2 + (a / p) * Vm - a * b / p


def vdw_roots(T, p, a, b):
    """Real roots (L mol-1) of the van der Waals cubic, larger than b, sorted."""
    r = np.roots([1.0, -(b + R * T / p), a / p, -a * b / p])
    return sorted(x.real for x in r if abs(x.imag) < 1e-10 and x.real > b)


def bisect(f, lo, hi, tol=1e-10):
    """Root of f between lo and hi (f changes sign), by bisection; returns root and steps."""
    flo = f(lo)
    assert flo * f(hi) < 0
    steps = 0
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if flo * f(mid) <= 0:
            hi = mid
        else:
            lo, flo = mid, f(mid)
        steps += 1
    return 0.5 * (lo + hi), steps


def rho_at(rows, p):
    """Density (mol L-1) at pressure p (bar) from a list of registry rows (first match)."""
    for r in rows:
        if abs(r["p"] - p) < 1e-9:
            return r["rho"]
    raise KeyError(p)


val = Values("ch01_04")
val.add("s14-R-lbar", sig(R, 5))

# ---------------------------------------------------------------------------------------
# Lead: carbon dioxide liquefies at room temperature, nitrogen does not
# ---------------------------------------------------------------------------------------
sat = DATA["species"]["CO2"]["saturation_curve"]["value"]
sat_by_T = {r["T"]: r for r in sat}
Tc = {sp: species(sp, "Tc") for sp in ("He", "H2", "N2", "Ar", "CH4", "CO2", "NH3", "H2O")}
pc = {sp: species(sp, "pc") for sp in Tc}
rhoc = {sp: species(sp, "rhoc") for sp in Tc}
val.add("s14-lead-T", "300")
val.add("s14-co2-psat300", sig(sat_by_T[300.0]["p"]))
# version 2 (D24, formatting.md section 7): three figures in running prose (the lead and the
# misconception box); the table keeps its full precision (s14-tab-*-Tc)
val.add("s14-co2-Tc", sig(Tc["CO2"], 3))
val.add("s14-n2-Tc", sig(Tc["N2"], 3))
n2_300 = DATA["species"]["N2"]["isotherm_300K"]["value"]
val.add("s14-n2-pcyl", "200")
# four figures, as Section 1.3 prints the same state (s13-p2-rho, flag C7)
val.add("s14-n2-rho200", sig(rho_at(n2_300, 200.0), 4))
assert sig(rho_at(n2_300, 200.0), 4) == S13["s13-p2-rho"]

# ---------------------------------------------------------------------------------------
# The two corrections; quick example: 1.00 mol CO2 in 0.500 L at 300 K
# ---------------------------------------------------------------------------------------
a_co2, b_co2 = vdw_ab("CO2")
val.add("s14-co2-b", fix(b_co2, 4))
qe_n, qe_V, qe_T = 1.00, 0.500, 300.0
qe_Vm = qe_V / qe_n
qe_id = R * qe_T / qe_Vm
qe_rep = R * qe_T / (qe_Vm - b_co2)
qe_att = a_co2 / qe_Vm**2
qe_p = qe_rep - qe_att
val.add("s14-qe-n", "1.00")
val.add("s14-qe-V", "0.500")
val.add("s14-qe-T", "300")
val.add("s14-qe-pid", sig(qe_id))
# the two terms with one more digit, so that the printed subtraction gives the printed p
val.add("s14-qe-rep", sig(qe_rep, 4))
val.add("s14-qe-att", sig(qe_att, 4))
assert sig(float(sig(qe_rep, 4)) - float(sig(qe_att, 4))) == sig(qe_p)
val.add("s14-qe-p", sig(qe_p))
val.add("s14-qe-free", sig(qe_Vm - b_co2))
# b against the molar volume of the liquid (saturated liquid CO2 at 220 K)
liq_T = 220.0
liq_Vm = 1 / sat_by_T[liq_T]["rho_liquid"]
val.add("s14-liq-T", "220")
val.add("s14-liq-Vm", sig(liq_Vm))

# ---------------------------------------------------------------------------------------
# Second virial coefficient and Boyle temperature: van der Waals against measured
# ---------------------------------------------------------------------------------------
# The measured values are Section 1.3's (s13-tb-n2, s13-tb-ar, s13-tab-b-ar), printed in this
# section through those keys; only the comparisons are computed here, from the printed values.
TB_n2 = float(S13["s13-tb-n2"])       # K
TB_ar = float(S13["s13-tb-ar"])       # K
B_ar_300 = float(S13["s13-tab-b-ar"])   # cm3 mol-1, Table of Section 1.3 (300 K)
a_n2, b_n2 = vdw_ab("N2")
a_ar, b_ar = vdw_ab("Ar")
TB_vdw_n2 = a_n2 / (R * b_n2)
TB_vdw_ar = a_ar / (R * b_ar)
val.add("s14-n2-TB-vdw", sig(TB_vdw_n2))
val.add("s14-n2-TB-pct", f"{100 * (TB_vdw_n2 / TB_n2 - 1):.0f}")
val.add("s14-TB-factor-frac", "27/8")

# ---------------------------------------------------------------------------------------
# Figure 1: van der Waals isotherms of CO2 below, at and above Tc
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

T_low, T_high = 270.0, 330.0
T_crit = round(Tc["CO2"], TC_DEC)          # the table's Tc, from which a and b come
Vc_vdw = 3 * b_co2
pc_vdw = a_co2 / (27 * b_co2**2)          # equals the table's pc by construction
assert abs(pc_vdw - round(pc["CO2"], PC_DEC)) < 1e-9
assert abs(8 * a_co2 / (27 * R * b_co2) - T_crit) < 1e-9


def extrema(T, a, b):
    """Volumes (L mol-1) where dp/dVm = 0 on a van der Waals isotherm: roots of
    R T Vm^3 - 2 a (Vm - b)^2 = 0 with Vm > b."""
    r = np.roots([R * T, -2 * a, 4 * a * b, -2 * a * b**2])
    return sorted(x.real for x in r if abs(x.imag) < 1e-10 and x.real > b * 1.0001)


V_min_loop, V_max_loop = extrema(T_low, a_co2, b_co2)   # local minimum, then local maximum
p_min_loop, p_max_loop = p_vdw(V_min_loop, T_low, a_co2, b_co2), p_vdw(V_max_loop, T_low, a_co2, b_co2)
psat_low = sat_by_T[T_low]["p"]
assert p_min_loop < psat_low < p_max_loop


def equal_area_p(T, a, b):
    """Pressure (bar) of the flat line that cuts equal areas from the van der Waals loop:
    the integral of p dVm from the liquid root to the vapor root equals p (Vg - Vl)."""
    lo, hi = max(p_vdw(extrema(T, a, b)[0], T, a, b), 1e-6), p_vdw(extrema(T, a, b)[1], T, a, b)

    def excess(p):
        Vl, Vg = vdw_roots(T, p, a, b)[0], vdw_roots(T, p, a, b)[-1]
        area = R * T * math.log((Vg - b) / (Vl - b)) + a * (1 / Vg - 1 / Vl)
        return area - p * (Vg - Vl)
    return bisect(excess, lo * 1.000001, hi * 0.999999)[0]


p_eq_low = equal_area_p(T_low, a_co2, b_co2)
assert p_eq_low > psat_low
val.add("s14-loop-peq", sig(p_eq_low))

XMIN, XMAX, YMIN, YMAX = 0.05, 0.50, 0.0, 130.0
V_curve = np.linspace(0.056, XMAX, 600)
fig, ax = plt.subplots(figsize=(3.25, 2.55))
ax.axhline(0, color=SLATEB, lw=0.6)
curves = [(T_high, NAVY, DASHES[3], f"{T_high:.0f} K"),
          (T_crit, GARNET, DASHES[0], f"$T_\\mathrm{{c}}$ = {T_crit:.2f} K"),
          (T_low, BLUE, DASHES[1], f"{T_low:.0f} K")]
for T, color, ls, txt in curves:
    p = p_vdw(V_curve, T, a_co2, b_co2)
    ax.plot(V_curve, p, color=color, lw=1.4, ls=ls, label=txt)
# the curves run too close together at large volume for direct labels: a legend in the
# empty upper right
ax.legend(loc="upper right", fontsize=8, frameon=False, handlelength=2.6, borderaxespad=0.4)
# critical point, labeled in the gap between the critical and the 270 K isotherm
ax.plot([Vc_vdw], [pc_vdw], "o", color=SLATE, ms=3.6, zorder=5)
ax.annotate("critical point", xy=(Vc_vdw, pc_vdw), xytext=(0.155, 57.5), fontsize=8,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2))
# maximum and minimum of the loop
ax.plot([V_min_loop, V_max_loop], [p_min_loop, p_max_loop], "o", mfc="white", mec=BLUE,
        mew=1.0, ms=3.6, zorder=5)
ax.annotate("minimum", xy=(V_min_loop, p_min_loop), xytext=(0.105, 14), fontsize=8,
            ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.annotate("maximum", xy=(V_max_loop, p_max_loop), xytext=(0.30, 30), fontsize=8,
            ha="left", va="center",
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=2.5))
ax.set_xlim(XMIN, XMAX)
ax.set_ylim(YMIN, YMAX)
ax.set_xlabel(r"Molar volume, $V_\mathrm{m}$/(L mol$^{-1}$)")
ax.set_ylabel(r"Pressure, $p$/bar")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch01_04_isotherms." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch01_04_isotherms.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Molar volume/(L mol-1)", f"Pressure at {T_low:.0f} K/bar",
                f"Pressure at {T_crit:.2f} K/bar", f"Pressure at {T_high:.0f} K/bar"])
    for V in np.round(np.arange(0.06, 0.5001, 0.02), 2):
        w.writerow([f"{V:.2f}"] + [f"{p_vdw(V, T, a_co2, b_co2):.1f}"
                                   for T in (T_low, T_crit, T_high)])

val.add("s14-f1-Tlow", f"{T_low:.0f}")
val.add("s14-f1-Thigh", f"{T_high:.0f}")
val.add("s14-co2-Vc-vdw", sig(Vc_vdw))
val.add("s14-loop-pmax", sig(p_max_loop))
val.add("s14-loop-pmin", sig(p_min_loop))
val.add("s14-loop-Vmax", sig(V_max_loop))
val.add("s14-loop-Vmin", sig(V_min_loop))
val.add("s14-co2-psatlow", sig(psat_low))
val.add("s14-f1-alt", (
    f"Graph of three van der Waals isotherms of carbon dioxide: smooth at and above the "
    f"critical temperature, with a loop at {T_low:.0f} K."))
val.add("s14-f1-long", (
    f"The horizontal axis shows molar volume from {XMIN:.2f} to {XMAX:.2f} L per mole and the "
    f"vertical axis pressure from 0 to {YMAX:.0f} bar. All three curves are computed from the "
    f"van der Waals equation with the constants of carbon dioxide. The dotted {T_high:.0f} K "
    f"isotherm falls steadily as the volume grows. The solid isotherm at the critical "
    f"temperature, {T_crit:.2f} K, also falls everywhere but flattens to zero slope at the "
    f"critical point, {sig(Vc_vdw)} L per mole and {sig(pc_vdw)} bar, marked with a dot. The "
    f"dashed {T_low:.0f} K isotherm falls steeply at small volume to a minimum of "
    f"{sig(p_min_loop)} bar at {sig(V_min_loop)} L per mole, rises to a maximum of "
    f"{sig(p_max_loop)} bar at {sig(V_max_loop)} L per mole, and then falls again. At large "
    f"volume the three curves approach one another and the ideal-gas behavior."))

# ---------------------------------------------------------------------------------------
# Table: measured critical constants and the van der Waals constants derived from them
# ---------------------------------------------------------------------------------------
TAB = ["He", "H2", "N2", "Ar", "CH4", "CO2", "NH3", "H2O"]
Zc = {}
for sp in TAB:
    a, b = vdw_ab(sp)
    Vc = 1 / rhoc[sp]
    Zc[sp] = pc[sp] * Vc / (R * Tc[sp])
    key = sp.lower()
    val.add(f"s14-tab-{key}-Tc", fix(Tc[sp], TC_DEC))
    val.add(f"s14-tab-{key}-pc", fix(pc[sp], PC_DEC))
    val.add(f"s14-tab-{key}-Vc", fix(Vc, 4))
    val.add(f"s14-tab-{key}-Zc", fix(Zc[sp], 3))
    val.add(f"s14-tab-{key}-a", fix(a, 4))
    val.add(f"s14-tab-{key}-b", fix(b, 4))
    # a and b reproduce from the printed Tc, pc and R
    Tp, pp, Rp = float(fix(Tc[sp], TC_DEC)), float(fix(pc[sp], PC_DEC)), float(sig(R, 6))
    assert fix(27 * Rp**2 * Tp**2 / (64 * pp), 4) == fix(a, 4), sp
    assert fix(Rp * Tp / (8 * pp), 4) == fix(b, 4), sp
# water in the prose after Eq. (critical constants): two or three figures (D24); the table keeps
# its own. a to two figures (5.5): three would print 5.53 beside the table's 5.5350, which reads
# as a misprint although a = 5.53496
a_h2o, _ = vdw_ab("H2O")
val.add("s14-h2o-a-r", sig(a_h2o, 2))
val.add("s14-h2o-Tc-r", sig(Tc["H2O"], 3))
val.add("s14-Zc-vdw", "0.375")           # 3/8, exact
val.add("s14-Zc-min", fix(min(Zc.values()), 3))
val.add("s14-Zc-max", fix(max(Zc.values()), 3))
# the text names the gases at the ends of the range and the order of the departures
assert min(Zc, key=Zc.get) == "H2O" and max(Zc, key=Zc.get) == "He"
assert sorted(Zc, key=Zc.get, reverse=True)[:2] == ["He", "H2"]
assert sorted(Zc, key=Zc.get)[:2] == ["H2O", "NH3"]
val.add("s14-L-cm3", "1000")              # cm3 per L, exact
Vc_co2 = 1 / rhoc["CO2"]
val.add("s14-co2-Vc", sig(Vc_co2))
val.add("s14-co2-Vc-ratio", sig(Vc_vdw / Vc_co2))

# ---------------------------------------------------------------------------------------
# Worked example: carbon dioxide in a 1.00 L extraction vessel at 320 K and 100 bar
# ---------------------------------------------------------------------------------------
ex_V, ex_T, ex_p = 1.00, 320.0, 100.0
ex_Vid = R * ex_T / ex_p
ex_c2 = b_co2 + R * ex_T / ex_p
ex_c1 = a_co2 / ex_p
ex_c0 = a_co2 * b_co2 / ex_p
roots = vdw_roots(ex_T, ex_p, a_co2, b_co2)
assert len(roots) == 1                     # above Tc: one real root
ex_lo, ex_hi = 0.05, ex_Vid
ex_root, ex_steps = bisect(lambda V: cubic(V, ex_T, ex_p, a_co2, b_co2), ex_lo, ex_hi)
assert abs(ex_root - roots[0]) < 1e-8
assert ex_lo > b_co2 and ex_root < ex_Vid       # bracket: above b; ideal value is an upper bound here
# first bisection step, and the number of steps that fix the root to three significant figures
ex_mid = 0.5 * (ex_lo + ex_hi)
ex_fmid = cubic(ex_mid, ex_T, ex_p, a_co2, b_co2)
assert ex_fmid > 0 and ex_root < ex_mid           # the lower half is kept
ex_tol = 1e-4                                        # interval width in L mol-1
ex_n3 = math.ceil(math.log2((ex_hi - ex_lo) / ex_tol))
val.add("s14-ex-tol", f"{ex_tol:.4f}")
val.add("s14-ex-mid", sig(ex_mid))
val.add("s14-ex-fmid", sig(ex_fmid, 2))
val.add("s14-ex-nsteps", str(ex_n3))
co2_320 = DATA["species"]["CO2"]["isotherm_320K"]["value"]
ex_meas_Vm = 1 / rho_at(co2_320, ex_p)
# the same calculation at 125 bar, on the steep near-critical part of the measured isotherm
ex_p2 = 125.0
ex_Vm2 = vdw_roots(ex_T, ex_p2, a_co2, b_co2)
assert len(ex_Vm2) == 1
val.add("s14-ex-p2", "125")
val.add("s14-ex-pct2", f"{100 * (ex_Vm2[0] * rho_at(co2_320, ex_p2) - 1):.0f}")
val.add("s14-ex-V", "1.00")
val.add("s14-ex-T", "320")
val.add("s14-ex-p", "100")
val.add("s14-ex-RTp", sig(R * ex_T / ex_p, 4))
# version 2 (PC-031): the Method line gives b with guard digits (the table rounds it to 0.0428),
# so that the printed coefficients follow from the printed a and b
val.add("s14-ex-b", sig(b_co2, 5))
_a_pr, _b_pr = float(fix(a_co2, 4)), float(sig(b_co2, 5))
assert sig(_b_pr + R * ex_T / ex_p, 4) == sig(ex_c2, 4)
assert sig(_a_pr / ex_p, 4) == sig(ex_c1, 4) and sig(_a_pr * _b_pr / ex_p, 4) == sig(ex_c0, 4)
val.add("s14-ex-c2", sig(ex_c2, 4))
val.add("s14-ex-c1", sig(ex_c1, 4))
val.add("s14-ex-c0", sig(ex_c0, 4))
val.add("s14-ex-lo", fix(ex_lo, 2))
val.add("s14-ex-hi", sig(ex_hi))
val.add("s14-ex-flo", sig(cubic(ex_lo, ex_T, ex_p, a_co2, b_co2), 2))
val.add("s14-ex-fhi", sig(cubic(ex_hi, ex_T, ex_p, a_co2, b_co2), 2))
val.add("s14-ex-Vid", sig(ex_Vid))
val.add("s14-ex-nid", sig(ex_V / ex_Vid))
val.add("s14-ex-Vm", sig(ex_root))
val.add("s14-ex-n", sig(ex_V / ex_root))
val.add("s14-ex-Vmeas", sig(ex_meas_Vm))
val.add("s14-ex-nmeas", sig(ex_V / ex_meas_Vm))
val.add("s14-ex-Zmeas", sig(ex_p * BAR * ex_meas_Vm * LITRE / (R_EOS * ex_T), 2))
val.add("s14-ex-Tr", sig(ex_T / Tc["CO2"]))
val.add("s14-ex-pr", sig(ex_p / pc["CO2"]))
# Your turn: nitrogen at 300 K and 200 bar
yt_T, yt_p = 300.0, 200.0
yt_roots = vdw_roots(yt_T, yt_p, a_n2, b_n2)
assert len(yt_roots) == 1
val.add("s14-yt-T", "300")
val.add("s14-yt-p", "200")
val.add("s14-yt-Vm", sig(yt_roots[0]))

# ---------------------------------------------------------------------------------------
# Figure 2: corresponding states from measured data (reference equations of state)
# ---------------------------------------------------------------------------------------
CS = [("N2", "nitrogen", GARNET, "o"), ("Ar", "argon", BLUE, "s"),
      ("CH4", "methane", DGOLD, "^"), ("CO2", "carbon dioxide", NAVY, "D")]
cs_data = {}
for sp, name, color, mk in CS:
    rows = DATA["species"][sp]["isotherms_Tr_1.2_2.0"]["value"]
    for r in rows:
        Tr = r["T"] / Tc[sp]
        key = round(Tr, 1)
        assert abs(Tr - key) < 1e-5
        pr = r["p"] / pc[sp]
        Z = r["p"] * BAR / (r["rho"] * 1000 * R_EOS * r["T"])
        cs_data.setdefault((sp, key), []).append((pr, Z, r))
fig, ax = plt.subplots(figsize=(3.25, 2.55))
ax.axhline(1.0, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
# version 2 (PC-859): open markers only, nested sizes, the largest drawn first, so that points of
# different gases that coincide stay visible; the two reduced temperatures are told apart by
# their bands and the direct labels, no longer by the fill
CS_MS = {"N2": 6.0, "Ar": 4.4, "CH4": 4.8, "CO2": 2.9}
for sp, name, color, mk in sorted(CS, key=lambda c: -CS_MS[c[0]]):
    for k, Trk in enumerate((1.2, 2.0)):
        pts = cs_data[(sp, Trk)]
        ax.plot([q[0] for q in pts], [q[1] for q in pts], ls="none", marker=mk, ms=CS_MS[sp],
                mfc="none", mec=color, mew=0.8, label=name if k == 0 else None)
_h, _l = ax.get_legend_handles_labels()
_order = [_l.index(name) for sp, name, *_ in CS]      # legend in the caption's order
ax.text(3.2, 1.035, r"$T_\mathrm{r}$ = 2.0", fontsize=8, ha="center", va="bottom")
ax.text(3.0, 0.50, r"$T_\mathrm{r}$ = 1.2", fontsize=8, ha="center", va="top")
ax.text(1.0, 1.004, "ideal gas", fontsize=8, ha="center", va="bottom", color=SLATEB)
CS_XMAX, CS_YMIN, CS_YMAX = 6.3, 0.4, 1.12
ax.set_xlim(0, CS_XMAX)
ax.set_ylim(CS_YMIN, CS_YMAX)
ax.set_xlabel(r"Reduced pressure, $p_\mathrm{r}$")
ax.set_ylabel(r"Compression factor, $Z$")
# legend in the empty band between the two reduced temperatures, clear of every marker
ax.legend([_h[i] for i in _order], [_l[i] for i in _order],
          loc="center", bbox_to_anchor=(3.6, 0.80), bbox_transform=ax.transData, fontsize=7.5,
          frameon=False, handletextpad=0.3, borderaxespad=0.3, labelspacing=0.3)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch01_04_corresponding." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch01_04_corresponding.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Reduced pressure"] + [f"Z, {name}, Tr = {Trk:.1f}" for Trk in (1.2, 2.0)
                                        for sp, name, c, m in CS])
    npts = len(cs_data[("N2", 1.2)])
    for i in range(npts):
        prs = {round(cs_data[(sp, Trk)][i][0], 6) for sp, *_ in CS for Trk in (1.2, 2.0)}
        assert len(prs) == 1
        w.writerow([f"{cs_data[('N2', 1.2)][i][0]:.1f}"] +
                   [f"{cs_data[(sp, Trk)][i][1]:.3f}" for Trk in (1.2, 2.0) for sp, *_ in CS])


def zmin(sp, Trk):
    pts = cs_data[(sp, Trk)]
    return min(pts, key=lambda q: q[1])


TR1, TR2 = 1.2, 2.0
val.add("s14-cs-Tr1", fix(TR1, 1))
val.add("s14-cs-Tr2", fix(TR2, 1))
prmin_n2 = zmin("N2", 1.2)[0]
assert all(abs(zmin(sp, 1.2)[0] - prmin_n2) < 1e-6 for sp, *_ in CS)   # same minimum for all
val.add("s14-cs-n2-prmin", fix(prmin_n2, 1))
z12_simple = [zmin(sp, 1.2)[1] for sp in ("N2", "Ar", "CH4")]
val.add("s14-cs-simple-lo", fix(min(z12_simple), 3))
val.add("s14-cs-simple-hi", fix(max(z12_simple), 3))


def spread_of(gases, Trs):
    """Largest ratio max(Z)/min(Z) - 1 among the gases at one reduced pressure and temperature."""
    n_pts = len(cs_data[("N2", 1.2)])
    return max(max(cs_data[(sp, Trk)][i][1] for sp in gases) /
               min(cs_data[(sp, Trk)][i][1] for sp in gases) - 1
               for Trk in Trs for i in range(n_pts))


ALL4 = [sp for sp, *_ in CS]
spread = spread_of(ALL4, (1.2,))                       # text: Tr = 1.2
spread_simple = spread_of(("N2", "Ar", "CH4"), (1.2,))
spread_both = spread_of(ALL4, (1.2, 2.0))              # long description: both Tr
val.add("s14-cs-spread", f"{100 * spread:.0f}")
assert float(f"{100 * spread:.0f}") >= 100 * spread     # "up to" stays true: rounded up
val.add("s14-cs-spread-simple", f"{100 * spread_simple:.1f}")
T12 = {sp: cs_data[(sp, 1.2)][0][2]["T"] for sp, *_ in CS}
val.add("s14-cs-n2-T12", sig(T12["N2"], 4))     # four figures, as the P3 solution prints them (flag C8)
val.add("s14-cs-ch4-T12", sig(T12["CH4"], 4))
# measured critical compression factors: nearly equal for N2, Ar, CH4, lower for CO2
zc_simple = [Zc[sp] for sp in ("N2", "Ar", "CH4")]
assert Zc["CO2"] < min(zc_simple)
val.add("s14-cs-zc-lo", fix(min(zc_simple), 3))
val.add("s14-cs-zc-hi", fix(max(zc_simple), 3))
z_first = [cs_data[(sp, TR1)][0][1] for sp in ALL4]
z_last = [cs_data[(sp, TR1)][-1][1] for sp in ALL4]
pr_first, pr_last = cs_data[("N2", TR1)][0][0], cs_data[("N2", TR1)][-1][0]


def span(zs):
    """'0.79 to 0.81', or one value when both ends round alike."""
    lo, hi = fix(min(zs), 2), fix(max(zs), 2)
    return lo if lo == hi else f"{lo} to {hi}"

val.add("s14-f2-alt", (
    f"Graph of compression factor against reduced pressure: four gases fall nearly on one "
    f"curve at reduced temperature {fix(TR1, 1)} and on another at {fix(TR2, 1)}."))
val.add("s14-f2-long", (
    f"The horizontal axis shows reduced pressure from 0 to {fix(CS_XMAX, 1)} and the vertical "
    f"axis the compression factor Z from {fix(CS_YMIN, 1)} to {fix(CS_YMAX, 2)}; a dotted line "
    f"marks Z = 1, the ideal gas. Values for nitrogen (circles), argon (squares), methane "
    f"(triangles), and carbon dioxide (diamonds), all drawn as open markers of different sizes, calculated from reference equations of state "
    f"fitted to measured data, are plotted at reduced pressures {fix(pr_first, 1)} to "
    f"{fix(pr_last, 1)}. At reduced temperature {fix(TR1, 1)} (the lower band), Z falls from "
    f"{span(z_first)} to a minimum near reduced pressure {fix(prmin_n2, 1)} and then rises "
    f"again, to {span(z_last)} at the highest pressure. The minimum is {fix(min(z12_simple), 3)} to "
    f"{fix(max(z12_simple), 3)} for nitrogen, argon, and methane and "
    f"{fix(zmin('CO2', TR1)[1], 3)} for carbon dioxide. At reduced temperature {fix(TR2, 1)} "
    f"(the upper band), Z stays between {fix(min(zmin(sp, TR2)[1] for sp in ALL4), 2)} and "
    f"{fix(max(cs_data[(sp, TR2)][-1][1] for sp in ALL4), 2)}. At the same reduced temperature "
    f"and pressure the four gases differ by at most {100 * spread_both:.0f} percent."))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 pressure of methane in a small vessel
a_ch4, b_ch4 = vdw_ab("CH4")
e1_n, e1_V, e1_T = 1.00, 0.250, 300.0
e1_Vm = e1_V / e1_n
e1_id = R * e1_T / e1_Vm
e1_rep = R * e1_T / (e1_Vm - b_ch4)
e1_att = a_ch4 / e1_Vm**2
val.add("s14-e1-n", "1.00")
val.add("s14-e1-V", "0.250")
val.add("s14-e1-T", "300")
val.add("s14-e1-a", fix(a_ch4, 4))
val.add("s14-e1-b", fix(b_ch4, 4))
val.add("s14-e1-Vm", fix(e1_Vm, 3))
val.add("s14-e1-RT", sig(R * e1_T, 4))
val.add("s14-e1-pid", sig(e1_id))
val.add("s14-e1-free", sig(e1_Vm - b_ch4))
# the two terms with one more digit, so that the printed subtraction gives the printed p
val.add("s14-e1-rep", sig(e1_rep, 4))
val.add("s14-e1-att", sig(e1_att, 4))
assert sig(float(sig(e1_rep, 4)) - float(sig(e1_att, 4))) == sig(e1_rep - e1_att)
val.add("s14-e1-p", sig(e1_rep - e1_att))
val.add("s14-e1-pct", f"{100 * (1 - (e1_rep - e1_att) / e1_id):.0f}")

# E2 which gases liquefy at 300 K (no numbers beyond the table)
liq300 = [sp for sp in TAB if Tc[sp] > 300.0]
assert liq300 == ["CO2", "NH3", "H2O"]

# E3 ammonia: van der Waals critical volume 3b against measured Vc
a_nh3, b_nh3 = vdw_ab("NH3")
val.add("s14-e3-b", fix(b_nh3, 4))
val.add("s14-e3-3b", sig(3 * b_nh3, 3))
val.add("s14-e3-Vc", fix(1 / rhoc["NH3"], 4))
val.add("s14-e3-ratio", sig(3 * b_nh3 * rhoc["NH3"]))
val.add("s14-e3-Zc", fix(Zc["NH3"], 3))
val.add("s14-e3-ratio-Zc", sig(0.375 / Zc["NH3"]))

# E4 corresponding state of nitrogen to CO2 at 320 K and 100 bar
# from the table's printed Tc and pc, as the solution shows them
e4_Tr = ex_T / round(Tc["CO2"], TC_DEC)
e4_pr = ex_p / round(pc["CO2"], PC_DEC)
val.add("s14-e4-Tr", sig(e4_Tr, 4))
val.add("s14-e4-pr", sig(e4_pr, 4))
val.add("s14-e4-T", sig(e4_Tr * round(Tc["N2"], TC_DEC)))
val.add("s14-e4-p", sig(e4_pr * round(pc["N2"], PC_DEC)))

# E5 math skill: ideal-gas isotherm has no extremum or inflection (symbolic; no numbers)

# P1 argon: van der Waals B(T) and Boyle temperature against measured
p1_T = 300.0
p1_B_vdw = (b_ar - a_ar / (R * p1_T)) * 1000        # cm3 mol-1
val.add("s14-p1-a", fix(a_ar, 4))
val.add("s14-p1-b", fix(b_ar, 4))
val.add("s14-p1-T", "300")
val.add("s14-p1-aRT", sig(a_ar / (R * p1_T), 3))
val.add("s14-p1-Bvdw", sig(p1_B_vdw, 3))
assert sig(1000 * (float(fix(b_ar, 4)) - float(sig(a_ar / (R * p1_T), 3))), 3) == sig(p1_B_vdw, 3)
assert S13["s13-T300"] == "300" and p1_T == 300.0      # the table of Section 1.3 is at 300 K
assert p1_B_vdw < B_ar_300 < 0                          # the solution: right sign, too large
val.add("s14-p1-TBvdw", sig(TB_vdw_ar))
val.add("s14-p1-Tc", fix(Tc["Ar"], TC_DEC))
val.add("s14-p1-pct", f"{100 * (TB_vdw_ar / TB_ar - 1):.0f}")

# P2 math skill: the three roots of the cubic for CO2 at 250 K and its vapor pressure
p2_T = 250.0
p2_p = float(sig(sat_by_T[p2_T]["p"]))   # the rounded value the problem states
# version 2 (PC-031): the solution says "a and b of carbon dioxide from Table 1.4", so the
# problem is solved with the table's printed a and b, not with their unrounded values
a_co2_tab, b_co2_tab = float(fix(a_co2, 4)), float(fix(b_co2, 4))
p2_roots = vdw_roots(p2_T, p2_p, a_co2_tab, b_co2_tab)
assert len(p2_roots) == 3
p2_c2 = b_co2_tab + R * p2_T / p2_p
p2_c1 = a_co2_tab / p2_p
p2_c0 = a_co2_tab * b_co2_tab / p2_p
val.add("s14-p2-T", "250")
val.add("s14-p2-p", sig(p2_p))
val.add("s14-p2-c2", sig(p2_c2, 4))
val.add("s14-p2-c1", sig(p2_c1, 4))
val.add("s14-p2-c0", sig(p2_c0, 4))
for k, r in enumerate(p2_roots, start=1):
    val.add(f"s14-p2-r{k}", sig(r))
# sign table at the test volumes used in the solution
p2_tests = [0.05, 0.10, 0.50, 1.50]
for k, V in enumerate(p2_tests):
    val.add(f"s14-p2-V{k}", fix(V, 2))
    s = cubic(V, p2_T, p2_p, a_co2_tab, b_co2_tab)
    val.add(f"s14-p2-f{k}", sig(s, 2))
assert [cubic(V, p2_T, p2_p, a_co2_tab, b_co2_tab) < 0 for V in p2_tests] == [True, False, True, False]
p2_meas_l = 1 / sat_by_T[p2_T]["rho_liquid"]
p2_meas_v = 1 / sat_by_T[p2_T]["rho_vapor"]
val.add("s14-p2-Vl", sig(p2_meas_l))
val.add("s14-p2-Vv", sig(p2_meas_v))

# P3 corresponding-states estimate of the density of methane from nitrogen data
p3_Tr, p3_pr = 1.2, 2.0
n2_pt = [q for q in cs_data[("N2", 1.2)] if abs(q[0] - p3_pr) < 1e-6][0]
ch4_pt = [q for q in cs_data[("CH4", 1.2)] if abs(q[0] - p3_pr) < 1e-6][0]
p3_T = ch4_pt[2]["T"]
p3_p = ch4_pt[2]["p"]
p3_Z = n2_pt[1]
# the estimate a student makes from the printed Z, p and ZRT
p3_ZRT = float(fix(p3_Z, 3)) * R * float(sig(p3_T, 4))
p3_rho_est = float(sig(p3_p, 4)) / float(sig(p3_ZRT, 4))
p3_rho_id = p3_p / (R * p3_T)
p3_rho_meas = ch4_pt[2]["rho"]
val.add("s14-p3-Tr", "1.2")
val.add("s14-p3-pr", "2.0")
val.add("s14-p3-Tc", fix(Tc["CH4"], TC_DEC))
val.add("s14-p3-pc", fix(pc["CH4"], PC_DEC))
val.add("s14-p3-T", sig(p3_T, 4))
val.add("s14-p3-p", sig(p3_p, 4))
val.add("s14-p3-Z", fix(p3_Z, 3))
val.add("s14-p3-ZRT", sig(p3_ZRT, 4))
val.add("s14-p3-rhoest", sig(p3_rho_est))
val.add("s14-p3-rhoid", sig(p3_rho_id))
val.add("s14-p3-rhomeas", sig(p3_rho_meas))
assert p3_rho_est < p3_rho_meas                     # the solution says "below"
val.add("s14-p3-pct", f"{100 * (1 - p3_rho_est / p3_rho_meas):.0f}")
val.add("s14-p3-pctid", f"{100 * (1 - p3_rho_id / p3_rho_meas):.0f}")

# values are pasted into TeX: no comment or special characters except in math-free text
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print(f"R = {R:.6f} L bar/(K mol); CO2 a = {a_co2:.5f}, b = {b_co2:.6f}")
print(f"QE: id {qe_id:.2f}, rep {qe_rep:.2f}, att {qe_att:.2f}, p {qe_p:.2f} bar")
print(f"TB N2 vdw {TB_vdw_n2:.1f} meas {TB_n2:.2f}; Ar vdw {TB_vdw_ar:.1f} meas {TB_ar:.2f}")
print(f"loop {T_low:.0f} K: min {p_min_loop:.2f} bar at {V_min_loop:.4f}, max {p_max_loop:.2f} at {V_max_loop:.4f}; psat {psat_low:.3f}")
print(f"example: Vid {ex_Vid:.4f}, Vm {ex_root:.4f} ({ex_steps} bisection steps), meas {ex_meas_Vm:.4f}")
print(f"your turn: N2 Vm {yt_roots[0]:.4f}, ideal {R * yt_T / yt_p:.4f}, meas {1 / rho_at(n2_300, yt_p):.4f}")
print("Zc", {k: round(v, 3) for k, v in Zc.items()})
print(f"CS spread {100 * spread:.1f}% (simple {100 * spread_simple:.1f}%, both Tr {100 * spread_both:.1f}%)")
print(f"P2 roots {p2_roots}; measured liquid {p2_meas_l:.4f} vapor {p2_meas_v:.4f}")
print(f"P3: Z {p3_Z:.4f}, rho est {p3_rho_est:.3f}, id {p3_rho_id:.3f}, meas {p3_rho_meas:.3f}")
print(f"E1: id {e1_id:.2f}, vdw {e1_rep - e1_att:.2f}")
