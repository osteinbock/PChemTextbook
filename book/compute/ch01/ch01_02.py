"""Section 1.2 Molecular speeds and collisions: every number, the figure and its data.

Writes compute/out/ch01_02.tex (values for the text, boxes, exercises, solutions, alt text and
long description) and figures/ch01_02_mb_speeds.{pdf,svg,csv}.

Registry inputs: k_B, N_A (R = k_B N_A), molar masses, and viscosities at 298.15 K and 1 bar,
from which the hard-sphere collision diameters are derived with the Chapman-Enskog result
    eta = (5/16) sqrt(pi m k_B T) / (pi d^2)     (the registry's "derive" note).
The diameters are rounded to three significant figures and used at that precision everywhere,
so the table, the worked example and the solutions agree digit for digit.
Input conditions (temperatures, pressures, speed limits) are chosen here, once, and reach the
text through \\val like every computed result.

The mean speeds of the Maxwell-Boltzmann distribution come from Gaussian integrals that the text
states without proof; this script checks each of them by integrating f(v) numerically.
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
from registry import ROOT, Values, const, gas_constant, species  # noqa: E402

R = gas_constant()           # J K-1 mol-1 (exact: k_B N_A)
KB = const("k_B")            # J K-1
NA = const("N_A")            # mol-1
BAR = 1e5                    # Pa per bar (definition)
T_VISC = 298.15              # K, temperature of the registry viscosities

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, SLATE, SLATEB = "#782F40", "#2E6DA4", "#2C2A29", "#565554"
GOLD, GOLD_TINT = "#CEB888", "#E7DCC4"


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    if d >= 0:
        return f"{round(x, d):.{d}f}"
    return f"{round(x, d):.0f}"


def sci(x, n=3):
    """(mantissa, exponent) strings of x in scientific notation with n significant figures."""
    e = int(math.floor(math.log10(abs(x))))
    m = round(x / 10 ** e, n - 1)
    if abs(m) >= 10:
        m, e = m / 10, e + 1
    return f"{m:.{n - 1}f}", f"{e}"


def add_sci(key, x, n=3):
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def M_kg(name):
    return species(name, "molar_mass") / 1000.0      # kg mol-1


def v_mp(T, M):
    return math.sqrt(2 * R * T / M)


def v_mean(T, M):
    return math.sqrt(8 * R * T / (math.pi * M))


def v_rms(T, M):
    return math.sqrt(3 * R * T / M)


def f_mb(v, T, M):
    """Maxwell-Boltzmann distribution of speeds, s m-1."""
    a = M / (2 * R * T)
    return 4 * math.pi * (a / math.pi) ** 1.5 * v ** 2 * np.exp(-a * v ** 2)


def frac_above(v1, T, M):
    """Fraction of molecules faster than v1 (closed form of the integral of f from v1 to inf)."""
    x = v1 / v_mp(T, M)
    return math.erfc(x) + 2 * x / math.sqrt(math.pi) * math.exp(-x * x)


def frac_between(v1, v2, T, M):
    return frac_above(v1, T, M) - frac_above(v2, T, M)


def strips(T, M, v_top, width):
    """Area, mean and mean square from rectangles of the given width (midpoint rule)."""
    v = np.arange(width / 2, v_top, width)
    fv = f_mb(v, T, M) * width
    return fv.sum(), (v * fv).sum(), (v ** 2 * fv).sum()


def d_hard_sphere(name):
    """Collision diameter (m) from the viscosity at 298.15 K, hard-sphere Chapman-Enskog."""
    eta = species(name, "viscosity_298K_1bar") * 1e-6        # Pa s
    m = M_kg(name) / NA
    return math.sqrt(5 / 16 * math.sqrt(math.pi * m * KB * T_VISC) / (math.pi * eta))


def number_density(T, p_bar):
    return p_bar * BAR / (KB * T)                             # m-3


def z_coll(T, p_bar, M, d):
    """Collision frequency (s-1) of one molecule in a pure gas of hard spheres."""
    return math.sqrt(2) * math.pi * d ** 2 * v_mean(T, M) * number_density(T, p_bar)


def mfp(T, p_bar, d):
    """Mean free path (m)."""
    return KB * T / (math.sqrt(2) * math.pi * d ** 2 * p_bar * BAR)


val = Values("ch01_02")
T, P = 298.0, 1.00                     # running conditions: 298 K, 1.00 bar
val.add("s12-T", "298")
val.add("s12-p", "1.00")

# Book values of the collision diameters: derived, then rounded to 3 s.f. and used as rounded
GASES = ["He", "N2", "O2", "Ar", "CO2"]
D = {g: float(sig(d_hard_sphere(g) * 1e9, 3)) * 1e-9 for g in GASES}       # m
MM = {g: M_kg(g) for g in GASES + ["H2"]}
M_N2 = MM["N2"]
d_N2 = D["N2"]

# ---------------------------------------------------------------------------------------
# Lead and running case: nitrogen at 298 K and 1.00 bar
# ---------------------------------------------------------------------------------------
vm_n2 = v_mean(T, M_N2)
z_n2 = z_coll(T, P, M_N2, d_N2)
lam_n2 = mfp(T, P, d_N2)
val.add("s12-n2-vmean", sig(vm_n2))
add_sci("s12-n2-z", z_n2)
val.add("s12-n2-lam-nm", sig(lam_n2 * 1e9))
val.add("s12-n2-lam-over-d", f"{lam_n2 / d_N2:.0f}")
# fraction of the volume the molecules themselves fill (hard spheres of diameter d)
phi = number_density(T, P) * math.pi / 6 * d_N2 ** 3
val.add("s12-n2-volfrac-pct", sig(100 * phi, 2))

# ---------------------------------------------------------------------------------------
# Kinetic energy and rms speed (after the derivation)
# ---------------------------------------------------------------------------------------
ke_mol = 1.5 * R * T
ke_one = 1.5 * KB * T
val.add("s12-ke-mol", sig(ke_mol / 1e3))                 # kJ mol-1
add_sci("s12-ke-one", ke_one)                            # J
val.add("s12-n2-M", f"{species('N2', 'molar_mass'):.4f}")  # g mol-1 as printed in the registry
val.add("s12-n2-M-kg", f"{M_N2:.7f}")                    # kg mol-1
val.add("s12-n2-vrms", sig(v_rms(T, M_N2)))
add_sci("s12-n2-vrms-sq", 3 * R * T / M_N2, 4)          # m2 s-2, intermediate (4 s.f.)
val.add("s12-rt", sig(R * T, 4))                         # J mol-1, intermediate
add_sci("s12-rtm", R * T / M_N2, 4)                     # m2 s-2, intermediate
add_sci("s12-n2-vmean-sq", 8 * R * T / (math.pi * M_N2), 4)
val.add("s12-r", f"{R:.4f}")                             # J K-1 mol-1 for the worked steps

# ---------------------------------------------------------------------------------------
# Exponential Math note: the factor exp(-Mv^2/2RT) at v_mp and 2 v_mp
# ---------------------------------------------------------------------------------------
val.add("s12-exp1", sig(math.exp(-1)))
val.add("s12-exp4", sig(math.exp(-4)))

# ---------------------------------------------------------------------------------------
# Figure: nitrogen at 298 K and at a hot temperature, tail above 1000 m/s shaded
# ---------------------------------------------------------------------------------------
T_HOT, V_CUT = 1000.0, 1000.0
val.add("s12-Thot", "1000")
val.add("s12-vcut", "1000")
fa_cold = frac_above(V_CUT, T, M_N2)
fa_hot = frac_above(V_CUT, T_HOT, M_N2)
val.add("s12-fig-cold-pct", sig(100 * fa_cold, 3))    # 3 s.f. so the ratio follows from them
val.add("s12-fig-hot-pct", sig(100 * fa_hot, 3))
val.add("s12-fig-ratio", f"{fa_hot / fa_cold:.0f}")
val.add("s12-T-ratio", sig(T_HOT / T))
val.add("s12-vmp-cold", sig(v_mp(T, M_N2)))
val.add("s12-vmp-hot", sig(v_mp(T_HOT, M_N2)))
# numerical check of the tail areas (strips 0.1 m/s wide up to 5000 m/s)
for TT, fa in ((T, fa_cold), (T_HOT, fa_hot)):
    vv = np.arange(V_CUT + 0.05, 5000.0, 0.1)
    assert abs((f_mb(vv, TT, M_N2) * 0.1).sum() - fa) < 1e-5

# ---------------------------------------------------------------------------------------
# Three measures of speed; mass dependence; numerical check (Quick example)
# ---------------------------------------------------------------------------------------
val.add("s12-n2-vmp", sig(v_mp(T, M_N2)))
val.add("s12-ratio-mean", sig(math.sqrt(4 / math.pi), 4))
val.add("s12-ratio-rms", sig(math.sqrt(1.5), 4))
val.add("s12-he-vmean", sig(v_mean(T, MM["He"])))
val.add("s12-co2-vmean", sig(v_mean(T, MM["CO2"])))
val.add("s12-he-co2-ratio", sig(v_mean(T, MM["He"]) / v_mean(T, MM["CO2"])))
val.add("s12-n2-equiv-T", sig(T * M_N2 / MM["He"]))      # N2 temperature with He's distribution
# Quick example: strips 1 m/s wide from 0 to 2000 m/s for nitrogen at 298 K
area, first, second = strips(T, M_N2, 2000.0, 1.0)
val.add("s12-qe-width", "1")
val.add("s12-qe-top", "2000")
val.add("s12-qe-nstrips", "2000")
val.add("s12-qe-area", f"{area:.4f}")
val.add("s12-qe-mean", sig(first, 4))
val.add("s12-qe-mean-formula", sig(vm_n2, 4))
val.add("s12-qe-rms", sig(math.sqrt(second), 4))
val.add("s12-qe-rms-formula", sig(v_rms(T, M_N2), 4))
assert abs(area - 1) < 1e-4 and abs(first - vm_n2) < 0.1 and abs(math.sqrt(second) - v_rms(T, M_N2)) < 0.1
# and the peak: largest f on a fine grid sits at v_mp
vg = np.arange(1.0, 2000.0, 0.01)
assert abs(vg[np.argmax(f_mb(vg, T, M_N2))] - v_mp(T, M_N2)) < 0.02

# ---------------------------------------------------------------------------------------
# Common misconception: the cold and hot distributions overlap
# ---------------------------------------------------------------------------------------
vmean_hot = v_mean(T_HOT, M_N2)
val.add("s12-mc-vmean-hot", sig(vmean_hot))
val.add("s12-mc-cold-faster-pct", sig(100 * frac_above(vmean_hot, T, M_N2), 2))
val.add("s12-mc-hot-slower-pct", sig(100 * (1 - frac_above(vm_n2, T_HOT, M_N2)), 2))

# ---------------------------------------------------------------------------------------
# Collisions: nitrogen at 298 K and 1.00 bar, step by step (worked example)
# ---------------------------------------------------------------------------------------
sigma_n2 = math.pi * d_N2 ** 2
nd = number_density(T, P)
vrel = math.sqrt(2) * vm_n2
val.add("s12-n2-d-nm", sig(d_N2 * 1e9))
val.add("s12-n2-sigma-nm2", sig(sigma_n2 * 1e18, 4))     # intermediate, 4 s.f.
val.add("s12-n2-vmean4", sig(vm_n2, 4))
val.add("s12-n2-vrel", sig(vrel, 4))
add_sci("s12-n2-nd", nd, 4)
add_sci("s12-n2-sigma-m2", sigma_n2, 4)
add_sci("s12-kb-sci", KB, 7)                             # exact by definition (registry)
val.add("s12-kb", val.items[-2][1])                      # its mantissa, 1.380649
add_sci("s12-p-pa", P * BAR)
val.add("s12-sqrt2", sig(math.sqrt(2), 4))
add_sci("s12-n2-lam-m", lam_n2)
val.add("s12-tvisc", f"{T_VISC:.0f}")   # 298 (D24: 298.15 K only where the standard temperature is meant)
assert abs(vrel * sigma_n2 * nd - z_n2) / z_n2 < 1e-12
# Your turn: carbon dioxide at 350 K and 2.00 bar
yt_T, yt_p = 350.0, 2.00
val.add("s12-yt-T", "350")
val.add("s12-yt-p", "2.00")
add_sci("s12-yt-z", z_coll(yt_T, yt_p, MM["CO2"], D["CO2"]))
val.add("s12-yt-lam-nm", sig(mfp(yt_T, yt_p, D["CO2"]) * 1e9))

# Limiting cases: a high-vacuum chamber; the gas in a sealed vessel heated at constant volume
p_vac = 1.00e-8
val.add("s12-vac-p-m", "1.00")
val.add("s12-vac-p-e", "-8")
val.add("s12-vac-lam-m", sig(mfp(T, p_vac, d_N2)))
val.add("s12-vac-pa", sig(p_vac * BAR))                  # the same pressure in Pa

# ---------------------------------------------------------------------------------------
# Table: molar mass, mean speed, collision diameter and mean free path at 298 K and 1.00 bar
# ---------------------------------------------------------------------------------------
NAMES = {"He": "he", "N2": "n2t", "O2": "o2", "Ar": "ar", "CO2": "co2"}
lam_over_d = []
for g in GASES:
    k = "s12-tab-" + NAMES[g]
    val.add(k + "-M", f"{species(g, 'molar_mass'):.2f}")
    val.add(k + "-vmean", sig(v_mean(T, MM[g])))
    val.add(k + "-d", sig(D[g] * 1e9))
    val.add(k + "-lam", f"{mfp(T, P, D[g]) * 1e9:.1f}")   # one decimal for the whole column
    lam_over_d.append(mfp(T, P, D[g]) / D[g])
val.add("s12-tab-lod-min", sig(min(lam_over_d), 2))        # "about": two figures
val.add("s12-tab-lod-max", sig(max(lam_over_d), 2))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E1 rms speed of oxygen at body temperature
e1_T = 310.0
val.add("s12-e1-T", "310")
val.add("s12-e1-M", f"{species('O2', 'molar_mass'):.4f}")
val.add("s12-e1-M-kg", f"{MM['O2']:.7f}")
add_sci("s12-e1-sq", 3 * R * e1_T / MM["O2"], 4)
val.add("s12-e1-vrms", sig(v_rms(e1_T, MM["O2"])))

# E2 temperature at which carbon dioxide has the mean speed of nitrogen at 298 K
val.add("s12-e2-CO2-M", f"{species('CO2', 'molar_mass'):.4f}")
val.add("s12-e2-ratio", sig(MM["CO2"] / M_N2, 4))
val.add("s12-e2-T", sig(T * MM["CO2"] / M_N2))
assert abs(v_mean(T * MM["CO2"] / M_N2, MM["CO2"]) - vm_n2) < 1e-9

# E3 (math skill) area under f(v) between 400 and 500 m/s for nitrogen at 298 K
e3_v1, e3_v2, e3_vmid = 400.0, 500.0, 450.0
a_n2 = M_N2 / (2 * R * T)
val.add("s12-e3-v1", "400")
val.add("s12-e3-v2", "500")
val.add("s12-e3-vmid", "450")
val.add("s12-e3-width", "100")
val.add("s12-e3-expo", sig(a_n2 * e3_vmid ** 2, 4))
val.add("s12-e3-expf", sig(math.exp(-a_n2 * e3_vmid ** 2), 4))
val.add("s12-e3-pref-m", sci(4 * math.pi * (a_n2 / math.pi) ** 1.5, 4)[0])
val.add("s12-e3-pref-e", sci(4 * math.pi * (a_n2 / math.pi) ** 1.5, 4)[1])
f_mid = float(f_mb(e3_vmid, T, M_N2))
add_sci("s12-e3-f", f_mid, 4)
add_sci("s12-e3-v2sq", e3_vmid ** 2, 4)
est = f_mid * (e3_v2 - e3_v1)
exact = frac_between(e3_v1, e3_v2, T, M_N2)
val.add("s12-e3-est", sig(est, 4))
val.add("s12-e3-exact", sig(exact, 4))
val.add("s12-e3-diff-pct", sig(100 * abs(est - exact) / exact, 1))
vv = np.arange(e3_v1 + 0.5, e3_v2, 1.0)
assert abs(f_mb(vv, T, M_N2).sum() - exact) < 1e-5

# E4 (math skill) ratios of f at 2 v_mp and v_mp/2 to f at v_mp
val.add("s12-e4-r2", sig(4 * math.exp(-3)))
val.add("s12-e4-e3", sig(math.exp(-3), 4))
val.add("s12-e4-rhalf", sig(0.25 * math.exp(0.75)))
val.add("s12-e4-e075", sig(math.exp(0.75), 4))
for x, r in ((2.0, 4 * math.exp(-3)), (0.5, 0.25 * math.exp(0.75))):
    vmp = v_mp(T, M_N2)
    assert abs(f_mb(x * vmp, T, M_N2) / f_mb(vmp, T, M_N2) - r) < 1e-12

# E5 helium at 298 K and 0.500 bar
e5_p = 0.500
val.add("s12-e5-p", "0.500")
val.add("s12-e5-sigma", sig(math.pi * D["He"] ** 2 * 1e18, 4))
add_sci("s12-e5-sigma-m2", math.pi * D["He"] ** 2, 4)
add_sci("s12-e5-nd", number_density(T, e5_p), 4)
val.add("s12-e5-vrel", sig(math.sqrt(2) * v_mean(T, MM["He"]), 4))
val.add("s12-e5-vmean", sig(v_mean(T, MM["He"]), 4))
add_sci("s12-e5-z", z_coll(T, e5_p, MM["He"], D["He"]))
val.add("s12-e5-lam-nm", sig(mfp(T, e5_p, D["He"]) * 1e9))

# E6 sealed rigid flask heated from 300 K to 600 K
val.add("s12-e6-T1", "300")
val.add("s12-e6-T2", "600")
val.add("s12-e6-fac", sig(math.sqrt(600.0 / 300.0)))
val.add("s12-e6-pfac", sig(600.0 / 300.0))

# P1 vacuum chamber: pressure at which the mean free path of nitrogen at 298 K is 0.500 m
p1_lam = 0.500
p1_p = KB * T / (math.sqrt(2) * math.pi * d_N2 ** 2 * p1_lam) / BAR      # bar
val.add("s12-p1-lam", "0.500")
add_sci("s12-p1-pbar", p1_p)
val.add("s12-p1-pa", sig(p1_p * BAR))
val.add("s12-p1-sigma", sig(math.pi * d_N2 ** 2 * 1e18, 4))
add_sci("s12-p1-kt", KB * T, 4)
add_sci("s12-p1-den", math.sqrt(2) * math.pi * d_N2 ** 2 * p1_lam, 4)
val.add("s12-p1-z", sig(z_coll(T, p1_p, M_N2, d_N2)))
val.add("s12-p1-tcross-ms", sig(p1_lam / vm_n2 * 1e3))  # ms to cross the chamber

# P2 argon in a 10.0 L flask at 298 K and 2.00 bar
p2_V, p2_p = 10.0, 2.00
p2_n = p2_p * BAR * p2_V * 1e-3 / (R * T)
val.add("s12-p2-V", "10.0")
val.add("s12-p2-p", "2.00")
val.add("s12-p2-n", sig(p2_n))
val.add("s12-p2-ke-kj", sig(1.5 * p2_p * BAR * p2_V * 1e-3 / 1e3))
val.add("s12-p2-pv-kj", sig(p2_p * BAR * p2_V * 1e-3 / 1e3))
val.add("s12-p2-Ar-M", f"{species('Ar', 'molar_mass'):.3f}")
val.add("s12-p2-Ar-M-kg", f"{MM['Ar']:.6f}")              # kg mol-1, as used in v_rms
val.add("s12-p2-vrms", sig(v_rms(T, MM["Ar"])))
val.add("s12-p2-he-vrms", sig(v_rms(T, MM["He"])))
val.add("s12-p2-ratio", sig(math.sqrt(MM["Ar"] / MM["He"])))
assert abs(p2_n * 1.5 * R * T - 1.5 * p2_p * BAR * p2_V * 1e-3) < 1e-9

# ---------------------------------------------------------------------------------------
# Figure: f(v) of nitrogen at 298 K and 1000 K, tails above 1000 m/s shaded
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "hatch.linewidth": 0.6, "hatch.color": GARNET,
})
VMAX, SCALE, YTOP = 2000.0, 1e3, 2.2   # plot f in units of 1e-3 s m-1
v = np.linspace(0, VMAX, 801)
f_cold, f_hot = f_mb(v, T, M_N2) * SCALE, f_mb(v, T_HOT, M_N2) * SCALE
tail = v >= V_CUT
fig, ax = plt.subplots(figsize=(3.25, 2.3))
ax.fill_between(v[tail], 0, f_hot[tail], color=GOLD_TINT, lw=0)
ax.fill_between(v[tail], 0, f_cold[tail], facecolor="none", edgecolor=GARNET, hatch="//////",
                lw=0)
ax.plot(v, f_cold, color=GARNET, lw=1.5)
ax.plot(v, f_hot, color=BLUE, lw=1.4, ls=(0, (5, 2)))
ax.axvline(V_CUT, color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
ax.text(v_mp(T, M_N2) + 90, f_mb(v_mp(T, M_N2), T, M_N2) * SCALE, f"{T:.0f} K", color=GARNET,
        ha="left", va="center")
ax.text(1060, 0.86, f"{T_HOT:.0f} K", color=BLUE, ha="left", va="bottom")
# the 1000 K tail label sits inside the gold area, clear of the dashed curve
ax.text(1030, 0.25, f"area {sig(fa_hot, 2)}", ha="left", va="center")
# the 298 K tail label sits left of the dotted line, outside the gold area, with a leader
ax.annotate(f"area {sig(fa_cold, 2)}", xy=(1035, 0.012), xytext=(850, 0.15), ha="right",
            va="center", arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.7, shrinkA=1, shrinkB=0))
ax.set_xlim(0, VMAX)
ax.set_ylim(0, YTOP)
ax.set_xlabel(r"Speed, $v$/(m s$^{-1}$)")
ax.set_ylabel(r"Distribution, $f$/(10$^{-3}$ s m$^{-1}$)")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch01_02_mb_speeds." + ext))

with open(os.path.join(FIG, "ch01_02_mb_speeds.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Speed/(m s−1)", "f at 298 K/(10−3 s m−1)", "f at 1000 K/(10−3 s m−1)"])
    for vv_ in np.arange(0, VMAX + 1, 100.0):
        w.writerow([f"{vv_:.0f}", f"{f_mb(vv_, T, M_N2) * SCALE:.3f}",
                    f"{f_mb(vv_, T_HOT, M_N2) * SCALE:.3f}"])

peak_cold = f_mb(v_mp(T, M_N2), T, M_N2) * SCALE
peak_hot = f_mb(v_mp(T_HOT, M_N2), T_HOT, M_N2) * SCALE
# speed above which the 298 K curve stays below 2 percent of its peak (for the description)
v_low = v[(v > v_mp(T, M_N2)) & (f_cold < 0.02 * peak_cold)][0]
f_hot_end = f_mb(VMAX, T_HOT, M_N2) * SCALE
val.add("s12-fig-alt", (
    f"Graph of nitrogen speed distributions: heating from {T:.0f} to {T_HOT:.0f} K raises the "
    f"fraction faster than {V_CUT:.0f} meters per second from {sig(fa_cold, 2)} to "
    f"{sig(fa_hot, 2)}."))
val.add("s12-fig-long", (
    f"The horizontal axis shows speed from 0 to {VMAX:.0f} meters per second and the vertical "
    f"axis the distribution f from 0 to {YTOP:.1f} thousandths of a second per meter. The solid "
    f"curve for {T:.0f} K rises from zero to a peak of {sig(peak_cold)} thousandths at "
    f"{sig(v_mp(T, M_N2))} meters per second and falls below 2 percent of its peak by "
    f"{sig(v_low, 2)} meters per second. The dashed curve for {T_HOT:.0f} K is lower and "
    f"broader, with a peak of {sig(peak_hot)} thousandths at {sig(v_mp(T_HOT, M_N2))} meters "
    f"per second; at {VMAX:.0f} meters per second it is still {sig(f_hot_end, 2)} thousandths. "
    f"A dotted vertical line marks {V_CUT:.0f} meters per second. To its right, the shaded "
    f"area under the {T_HOT:.0f} K curve is {sig(fa_hot, 2)} and the hatched area under the "
    f"{T:.0f} K curve is {sig(fa_cold, 2)}; each is the fraction of molecules faster than "
    f"{V_CUT:.0f} meters per second at that temperature."))

for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()

print("d/nm:", {g: round(D[g] * 1e9, 3) for g in GASES})
print("N2 298 K: vmp %.1f vmean %.2f vrms %.1f m/s; z %.4g s-1; lambda %.4g nm; lam/d %.0f"
      % (v_mp(T, M_N2), vm_n2, v_rms(T, M_N2), z_n2, lam_n2 * 1e9, lam_n2 / d_N2))
print("tails above 1000 m/s: %.4f (298 K), %.4f (1000 K)" % (fa_cold, fa_hot))
print("strips: area %.6f mean %.3f rms %.3f" % (area, first, math.sqrt(second)))
print("misconception: cold faster than %.0f: %.4f; hot slower than %.0f: %.4f"
      % (vmean_hot, frac_above(vmean_hot, T, M_N2), vm_n2, 1 - frac_above(vm_n2, T_HOT, M_N2)))
print("E3: est %.4f exact %.4f; P1 p %.4g bar, z %.4g s-1" % (est, exact, p1_p,
                                                            z_coll(T, p1_p, M_N2, d_N2)))
