"""Section 2.2 Expansion work and reversibility: every number, the figure and its data.

Writes compute/out/ch02_02.tex (values for the text, boxes, exercises, solutions, alt text and
long description), figures/ch02_02_work_area.{pdf,svg,csv}.

All gases are treated as ideal; the only registry value needed is the gas constant.
Input conditions (amounts, temperatures, pressures, volumes) are chosen here, once, and reach
the text through \\val like every computed result.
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
from registry import ROOT, Values, gas_constant  # noqa: E402

R = gas_constant()          # J K-1 mol-1 (exact: k_B N_A)
BAR = 1e5                   # Pa per bar (definition of the bar)
LITRE = 1e-3                # m3 per L (definition of the liter)
LBAR_J = BAR * LITRE        # J per (L bar) = 100 J, exact

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, SLATE = "#782F40", "#2E6DA4", "#2C2A29"
GOLD, GOLD_TINT = "#CEB888", "#E7DCC4"


def sig(x, n=3):
    """x rounded to n significant figures, as a plain decimal string (no exponent)."""
    if x == 0:
        return "0"
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    d = max(d, 0)
    return f"{round(x, d):.{d}f}"


def w_const(p_ex_bar, V_i_L, V_f_L):
    """Work on the system (J) for expansion or compression against constant p_ex."""
    return -p_ex_bar * BAR * (V_f_L - V_i_L) * LITRE


def w_rev(n, T, V_i, V_f):
    """Work on the system (J), isothermal reversible change of an ideal gas."""
    return -n * R * T * math.log(V_f / V_i)


def V_ideal(n, T, p_bar):
    """Volume (L) of an ideal gas."""
    return n * R * T / (p_bar * BAR) / LITRE


def w_steps(n, T, p_list):
    """Work (J) for an isothermal expansion through a list of pressures: start at p_list[0],
    then expand against each later pressure in turn until the gas pressure equals it."""
    total, parts = 0.0, []
    for p_a, p_b in zip(p_list[:-1], p_list[1:]):
        w = w_const(p_b, V_ideal(n, T, p_a), V_ideal(n, T, p_b))
        parts.append(w)
        total += w
    return total, parts


val = Values("ch02_02")
val.add("w22-lbar-j", f"{LBAR_J:.0f}")

# ---------------------------------------------------------------------------------------
# Running case (lead, reversible change, figure): 1.00 mol at 298 K, 2.00 bar -> 1.00 bar
# ---------------------------------------------------------------------------------------
n, T = 1.00, 298.0
p_i, p_mid, p_f = 2.00, 1.50, 1.00
V_i, V_mid, V_f = (V_ideal(n, T, p) for p in (p_i, p_mid, p_f))
w1 = w_const(p_f, V_i, V_f)
w2, w2_parts = w_steps(n, T, [p_i, p_mid, p_f])
wr = w_rev(n, T, V_i, V_f)
for key, x in (("n", "1.00"), ("T", "298"), ("pi", "2.00"), ("pmid", "1.50"), ("pf", "1.00")):
    val.add("w22-" + key, x)
val.add("w22-Vi", sig(V_i))
val.add("w22-Vmid", sig(V_mid))
val.add("w22-Vf", sig(V_f))
val.add("w22-dV", sig(V_f - V_i))
val.add("w22-w1", sig(w1 / 1e3))                 # kJ, signed (on the system)
val.add("w22-w1-mag", sig(-w1 / 1e3))
val.add("w22-w2", sig(w2 / 1e3))
val.add("w22-w2-mag", sig(-w2 / 1e3))
val.add("w22-w2a-mag", sig(-w2_parts[0] / 1e3))  # first step of the two
val.add("w22-w2b-mag", sig(-w2_parts[1] / 1e3))  # second step
val.add("w22-wrev", sig(wr / 1e3))
val.add("w22-wrev-mag", sig(-wr / 1e3))
val.add("w22-qrev", sig(-wr / 1e3))              # q = -w (Delta U = 0), kJ
val.add("w22-q1", sig(-w1 / 1e3))
val.add("w22-extra", sig((w1 - wr) / 1e3, 2))    # reversible minus one step, kJ (difference: 2 s.f.)
val.add("w22-extra2", sig((w2 - wr) / 1e3, 2))   # reversible minus two steps, kJ (2 s.f.)
val.add("w22-w1-pct", f"{100 * w1 / wr:.0f}")
val.add("w22-w2-pct", f"{100 * w2 / wr:.0f}")
val.add("w22-ratio", sig(V_f / V_i))
val.add("w22-ln-ratio", sig(math.log(V_f / V_i), 4))   # intermediates: 4 s.f.
val.add("w22-nrt", sig(n * R * T / 1e3, 4))      # kJ
val.add("w22-w1-lbar", sig(-p_f * (V_f - V_i)))  # L bar, signed

# ---------------------------------------------------------------------------------------
# Quick example: carbon dioxide from subliming dry ice pushes back the atmosphere
# ---------------------------------------------------------------------------------------
qe_n, qe_T, qe_p = 0.0200, 298.0, 1.00
qe_dV = V_ideal(qe_n, qe_T, qe_p)
qe_w = w_const(qe_p, 0.0, qe_dV)
val.add("w22-qe-n", "0.0200")
val.add("w22-qe-T", "298")
val.add("w22-qe-p", "1.00")
val.add("w22-qe-dV", sig(qe_dV))
val.add("w22-qe-w-lbar", sig(-qe_p * qe_dV))     # p_ex dV in L bar (positive)
val.add("w22-qe-w", sig(qe_w))                   # J, signed

# ---------------------------------------------------------------------------------------
# Worked example: compressing 2.00 mol of nitrogen at 300 K from 1.00 bar to 5.00 bar
# ---------------------------------------------------------------------------------------
ex_n, ex_T, ex_pi, ex_pf = 2.00, 300.0, 1.00, 5.00
ex_Vi, ex_Vf = V_ideal(ex_n, ex_T, ex_pi), V_ideal(ex_n, ex_T, ex_pf)
ex_wrev = -ex_n * R * ex_T * math.log(ex_pi / ex_pf)
ex_w1 = w_const(ex_pf, ex_Vi, ex_Vf)
val.add("w22-ex-n", "2.00")
val.add("w22-ex-T", "300")
val.add("w22-ex-pi", "1.00")
val.add("w22-ex-pf", "5.00")
val.add("w22-ex-nrt", sig(ex_n * R * ex_T / 1e3, 4))
val.add("w22-ex-ratio", sig(ex_pf / ex_pi))
val.add("w22-ex-ln", sig(math.log(ex_pf / ex_pi), 4))
val.add("w22-ex-fm1", sig(ex_pf / ex_pi - 1))
val.add("w22-ex-wrev", sig(ex_wrev / 1e3))
val.add("w22-ex-Vi", sig(ex_Vi))
val.add("w22-ex-Vf", sig(ex_Vf))
val.add("w22-ex-dV", sig(ex_Vf - ex_Vi))
val.add("w22-ex-w1", sig(ex_w1 / 1e3))
val.add("w22-ex-factor", sig(ex_w1 / ex_wrev))
# Your turn: 0.250 mol at 350 K, 5.00 L -> 20.0 L, reversible
yt_n, yt_T, yt_Vi, yt_Vf = 0.250, 350.0, 5.00, 20.0
yt_w = w_rev(yt_n, yt_T, yt_Vi, yt_Vf)
val.add("w22-yt-n", "0.250")
val.add("w22-yt-T", "350")
val.add("w22-yt-Vi", "5.00")
val.add("w22-yt-Vf", "20.0")
val.add("w22-yt-w", sig(yt_w / 1e3))

# ---------------------------------------------------------------------------------------
# Exercises and problems
# ---------------------------------------------------------------------------------------
# E2.1 constant external pressure
e1_Vi, e1_Vf, e1_p = 2.00, 5.00, 0.800
e1_w = w_const(e1_p, e1_Vi, e1_Vf)
val.add("w22-e1-Vi", "2.00")
val.add("w22-e1-Vf", "5.00")
val.add("w22-e1-p", "0.800")
val.add("w22-e1-dV", sig(e1_Vf - e1_Vi))
val.add("w22-e1-lbar", sig(-e1_p * (e1_Vf - e1_Vi)))
val.add("w22-e1-w", sig(e1_w))

# E2.2 reversible isothermal expansion of argon at body temperature
e2_n, e2_T, e2_Vi, e2_Vf = 0.500, 310.0, 1.50, 4.50
e2_w = w_rev(e2_n, e2_T, e2_Vi, e2_Vf)
val.add("w22-e2-n", "0.500")
val.add("w22-e2-T", "310")
val.add("w22-e2-Vi", "1.50")
val.add("w22-e2-Vf", "4.50")
val.add("w22-e2-nrt", sig(e2_n * R * e2_T / 1e3, 4))  # kJ
val.add("w22-e2-ratio", sig(e2_Vf / e2_Vi))
val.add("w22-e2-ln", sig(math.log(e2_Vf / e2_Vi), 4))
val.add("w22-e2-w", sig(e2_w / 1e3))
val.add("w22-e2-q", sig(-e2_w / 1e3))

# E2.3 math skill: area under 1/x
e3_a, e3_b, e3_c, e3_d = 1, 2, 3, 6
assert abs(math.log(e3_b / e3_a) - math.log(e3_d / e3_c)) < 1e-12
val.add("w22-e3-a", str(e3_a))
val.add("w22-e3-b", str(e3_b))
val.add("w22-e3-c", str(e3_c))
val.add("w22-e3-d", str(e3_d))
val.add("w22-e3-ratio", str(e3_b // e3_a))
val.add("w22-e3-area", sig(math.log(e3_b / e3_a)))

# E2.4 reversible isothermal compression of air in a compressor (pressure form)
e4_n, e4_T, e4_pi, e4_pf = 1.00, 300.0, 1.00, 10.0
e4_w = -e4_n * R * e4_T * math.log(e4_pi / e4_pf)
val.add("w22-e4-n", "1.00")
val.add("w22-e4-T", "300")
val.add("w22-e4-pi", "1.00")
val.add("w22-e4-pf", "10.0")
val.add("w22-e4-nrt", sig(e4_n * R * e4_T / 1e3, 4))
val.add("w22-e4-ln", sig(math.log(e4_pf / e4_pi), 4))
val.add("w22-e4-w", sig(e4_w / 1e3))

# P2.1 one step, three steps and reversible, 4.00 bar -> 1.00 bar at 298 K
p1_n, p1_T = 1.00, 298.0
p1_ps = [4.00, 3.00, 2.00, 1.00]
p1_w1 = w_const(p1_ps[-1], V_ideal(p1_n, p1_T, p1_ps[0]), V_ideal(p1_n, p1_T, p1_ps[-1]))
p1_w3, p1_parts = w_steps(p1_n, p1_T, p1_ps)
p1_wr = -p1_n * R * p1_T * math.log(p1_ps[0] / p1_ps[-1])
val.add("w22-p1-n", "1.00")
val.add("w22-p1-T", "298")
for k, p in enumerate(p1_ps):
    val.add(f"w22-p1-p{k}", f"{p:.2f}")
for k, p in enumerate(p1_ps):
    val.add(f"w22-p1-V{k}", sig(V_ideal(p1_n, p1_T, p)))
val.add("w22-p1-nrt", sig(p1_n * R * p1_T / 1e3, 4))
for k in range(1, 4):  # fraction of nRT done in step k: 1 - p_k/p_(k-1)
    val.add(f"w22-p1-f{k}", sig(1 - p1_ps[k] / p1_ps[k - 1]))
val.add("w22-p1-fsum", sig(sum(1 - p1_ps[k] / p1_ps[k - 1] for k in range(1, 4)), 4))
val.add("w22-p1-fone", sig(1 - p1_ps[-1] / p1_ps[0]))
val.add("w22-p1-w1", sig(p1_w1 / 1e3))
for k, w in enumerate(p1_parts, start=1):
    val.add(f"w22-p1-s{k}", sig(w / 1e3))
val.add("w22-p1-w3", sig(p1_w3 / 1e3))
val.add("w22-p1-ln", sig(math.log(p1_ps[0] / p1_ps[-1]), 4))
val.add("w22-p1-wrev", sig(p1_wr / 1e3))
val.add("w22-p1-pct1", f"{100 * p1_w1 / p1_wr:.0f}")
val.add("w22-p1-pct3", f"{100 * p1_w3 / p1_wr:.0f}")

# P2.2 idealized compressed-air store at 300 K, 1.00 bar <-> 70.0 bar, per mole
p2_n, p2_T, p2_plow, p2_phigh = 1.00, 300.0, 1.00, 70.0
p2_wcomp = -p2_n * R * p2_T * math.log(p2_plow / p2_phigh)
p2_wexp = -p2_wcomp
p2_V_hi, p2_V_lo = V_ideal(p2_n, p2_T, p2_phigh), V_ideal(p2_n, p2_T, p2_plow)
p2_w1 = w_const(p2_plow, p2_V_hi, p2_V_lo)
val.add("w22-p2-n", "1.00")
val.add("w22-p2-T", "300")
val.add("w22-p2-plow", "1.00")
val.add("w22-p2-phigh", "70.0")
val.add("w22-p2-nrt", sig(p2_n * R * p2_T / 1e3, 4))
val.add("w22-p2-f", sig(1 - p2_plow / p2_phigh, 4))
val.add("w22-p2-ln", sig(math.log(p2_phigh / p2_plow), 4))
val.add("w22-p2-wcomp", sig(p2_wcomp / 1e3))
val.add("w22-p2-wexp", sig(p2_wexp / 1e3))
val.add("w22-p2-Vhi", sig(p2_V_hi))
val.add("w22-p2-Vlo", sig(p2_V_lo))
val.add("w22-p2-w1", sig(p2_w1 / 1e3))
val.add("w22-p2-pct", f"{100 * p2_w1 / p2_wexp:.0f}")

# ---------------------------------------------------------------------------------------
# Figure: work as area under the external pressure, (a) one step, (b) two steps, both
# against the reversible isotherm of the running case
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    # math text in Arial: STIX glyphs lack a Unicode map and fail PDF/UA-2
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "hatch.linewidth": 0.6, "hatch.color": GARNET,
})


def p_iso(V):
    return n * R * T / (V * LITRE) / BAR


XMIN, XMAX, YMAX = 8.0, 28.0, 2.4
V_curve = np.linspace(XMIN, XMAX, 400)
V_fill = np.linspace(V_i, V_f, 300)
def p_ext(V, steps):
    """External pressure (bar) at volume V on a staircase: steps = [(V_end, p_ex), ...]."""
    out = np.full_like(V, steps[-1][1])
    for V_end, p in reversed(steps):
        out[V <= V_end] = p
    return out


paths = {
    "a": ([V_i, V_i, V_f], [p_i, p_f, p_f], [(V_f, p_f)], "one step", sig(-w1 / 1e3),
          sig((w1 - wr) / 1e3, 2)),
    "b": ([V_i, V_i, V_mid, V_mid, V_f], [p_i, p_mid, p_mid, p_f, p_f],
          [(V_mid, p_mid), (V_f, p_f)], "two steps", sig(-w2 / 1e3), sig((w2 - wr) / 1e3, 2)),
}
fig, axes = plt.subplots(2, 1, figsize=(3.25, 3.9), sharex=True)
fig.subplots_adjust(hspace=0.12)
for ax, (tag, (Vs, ps, steps, name, wtxt, losttxt)) in zip(axes, paths.items()):
    # The figure's message is the work an irreversible path gives up: the region between the
    # isotherm and the external pressure, hatched in garnet. The work the path does deliver,
    # the area under its external pressure, is a plain gold-tint fill.
    ax.fill_between(V_fill, 0, p_ext(V_fill, steps), color=GOLD_TINT, lw=0)
    ax.fill_between(V_fill, p_ext(V_fill, steps), p_iso(V_fill), facecolor="none",
                    edgecolor=GARNET, hatch="////", lw=0)
    ax.plot(V_curve, p_iso(V_curve), color=GARNET, lw=1.5)
    ax.plot(Vs, ps, color=BLUE, lw=1.4, ls=(0, (5, 2)))
    ax.plot([V_i, V_f], [p_i, p_f], "o", color=SLATE, ms=3.2, zorder=5)
    ax.text(V_i - 0.35, p_i - 0.02, "i", fontsize=8, ha="right", va="top")
    ax.text(V_f + 0.35, p_f + 0.04, "f", fontsize=8, ha="left", va="bottom")
    ax.text((V_i + V_f) / 2, 0.45, f"{name}\n−$w$ = {wtxt} kJ", ha="center", va="center",
            fontsize=8)
    ax.text(18.2, 2.36, f"reversible (isotherm)\n−$w$ = {sig(-wr / 1e3)} kJ", color=GARNET,
            fontsize=8, ha="left", va="top")
    # label for the hatched region, in the white space above the isotherm, with one leader
    # to each hatched piece (aimed at the middle of the piece's height)
    targets = [14.8] if tag == "a" else [13.4, 20.0]
    for k, V_lead in enumerate(targets):
        p_lead = 0.5 * (p_iso(V_lead) + p_ext(np.array([V_lead]), steps)[0])
        ax.annotate(f"work given up\n{losttxt} kJ" if k == 0 else "", xy=(V_lead, p_lead),
                    xytext=(22.0, 1.62), fontsize=8, ha="left", va="center",
                    arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=0))
    ax.text(XMIN + 0.4, YMAX - 0.08, f"({tag})", fontsize=8, ha="left", va="top",
            fontweight="bold")
    ax.set_xlim(XMIN, XMAX)
    ax.set_ylim(0, YMAX)
    ax.set_ylabel("Pressure/bar")
    ax.set_yticks([0, 0.5, 1.0, 1.5, 2.0])
axes[1].set_xlabel(r"Volume, $V$/L")
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch02_02_work_area." + ext))

# Data table for the HTML edition
with open(os.path.join(FIG, "ch02_02_work_area.csv"), "w", newline="", encoding="utf-8") as fh:
    wr_csv = csv.writer(fh)
    wr_csv.writerow(["Volume/L", "Pressure on the isotherm/bar",
                     "External pressure, one step/bar", "External pressure, two steps/bar"])
    for VV in np.linspace(V_i, V_f, 12):
        p_two = p_mid if VV < V_mid else p_f
        wr_csv.writerow([f"{VV:.2f}", f"{p_iso(VV):.3f}", f"{p_f:.2f}", f"{p_two:.2f}"])

val.add("w22-fig-alt", (
    f"Two pressure–volume graphs: a one-step expansion gives up {sig((w1 - wr) / 1e3, 2)} kJ "
    f"of the reversible work, a two-step expansion only {sig((w2 - wr) / 1e3, 2)} kJ."))
val.add("w22-fig-long", (
    f"In both panels the horizontal axis shows volume from {XMIN:.0f} to {XMAX:.0f} L and the "
    f"vertical axis pressure from 0 to {YMAX:.1f} bar. A solid curve is the isotherm of "
    f"{n:.2f} mol of ideal gas at {T:.0f} K, falling from the initial state i, {sig(V_i)} L and "
    f"{p_i:.2f} bar, to the final state f, {sig(V_f)} L and {p_f:.2f} bar; the area under it, "
    f"{sig(-wr / 1e3)} kJ, is the reversible work. In panel (a) the dashed external pressure "
    f"drops at once to {p_f:.2f} bar. The plain area under it, {sig(-w1 / 1e3)} kJ, is the work "
    f"the gas does, and the hatched region between it and the isotherm, "
    f"{sig((w1 - wr) / 1e3, 2)} kJ, is the work given up. In panel (b) the external pressure "
    f"drops first to {p_mid:.2f} bar until the gas reaches {sig(V_mid)} L and then to "
    f"{p_f:.2f} bar; the gas does {sig(-w2 / 1e3)} kJ, and the hatched region shrinks to "
    f"{sig((w2 - wr) / 1e3, 2)} kJ."))
# values are pasted into TeX: no comment or special characters
for key, text in val.items:
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
val.write()
print("running case: V_i %.3f V_mid %.3f V_f %.3f L; w1 %.1f w2 %.1f wrev %.1f J"
      % (V_i, V_mid, V_f, w1, w2, wr))
print("example: wrev %.1f J, w1 %.1f J; your turn %.1f J" % (ex_wrev, ex_w1, yt_w))
print("E1 %.1f J, E2 %.1f J, E4 %.1f J" % (e1_w, e2_w, e4_w))
print("P1: w1 %.1f, w3 %.1f (%s), wrev %.1f J" % (p1_w1, p1_w3, [round(x, 1) for x in p1_parts], p1_wr))
print("P2: wcomp %.1f, wexp %.1f, w1 %.1f J" % (p2_wcomp, p2_wexp, p2_w1))
