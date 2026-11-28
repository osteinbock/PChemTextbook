"""Section 0.2 Functions, derivatives and integrals in physical chemistry: every number, both
figures, the practice items and the challenges.

Writes compute/out/ch00_02.tex (values for the text, boxes, captions, alt text, long
descriptions, practice items and solutions) and figures/ch00_02_decay.{pdf,svg,csv},
figures/ch00_02_area.{pdf,svg,csv}.

Registry values used (registry/data.json):
  nuclides.I-131.half_life (LNHB, 8.0233 d), printed to three figures, 8.02 d (registry flag N3:
      LNHB and NNDC differ in the fourth figure, so k and every derived time are computed from the
      printed 8.02 d);
  materials.ibuprofen.serum_half_life_fda (a range, 1.8-2.0 h; the text takes 2.0 h and says so;
      Challenge C0.x uses both ends; peak 1-2 h after a dose, from the same label's note);
  materials.blood_acid_base.reference_ranges_arterial (women 7.38-7.44, men 7.37-7.43);
  materials.ph_standard_buffers (phthalate 4.005, equimolal phosphate 6.864 at 25 degC);
  species.N2.isochores_300K (1 mol/L rows) and species.N2.molar_mass;
  kinetics.collision_parameters.lennard_jones_svehla (argon sigma, eps/k_B);
  constants.k_B, constants.N_A (R = k_B N_A); standards.g_n.

Stated conditions (chosen here, not data; each reaches the text through \\val): the temperature
and heating rate of the chain-rule example, the time of the falling stone, the gas amounts,
volumes and temperatures of the area examples and practice items, the tracer activity of the
semi-log practice item.

Printed results follow from printed inputs: wherever a step prints its inputs, the result is
computed here from the rounded values that are printed. Version 2 (D24, formatting.md 7): the
sites PC-031 names (P0.7, P0.11, C0.4 in v1 numbering) are computed from unrounded values and
rounded once, with a guard digit printed where a step needs it; the molar mass of nitrogen prints
three figures in prose.
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import DATA, ROOT, Values, gas_constant, sig, species  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD, GOLDB = "#2C2A29", "#565554", "#CEB888", "#E7DCC4"

R = gas_constant()                                     # J K-1 mol-1
G_N = DATA["standards"]["g_n"]["value"]                # m s-2
K_B = DATA["constants"]["k_B"]["value"]
N_A = DATA["constants"]["N_A"]["value"]

val = Values("ch00_02")


def f(x):
    """Parse a printed string back to a float (printed results follow from printed inputs)."""
    return float(x)


def mant_exp(x, n):
    """x as (mantissa string with n figures, exponent string) for a x 10^e in math mode."""
    e = math.floor(math.log10(abs(x)))
    m = sig(x / 10 ** e, n)
    if f(m) >= 10:                                     # 9.996 -> 10.0: move to the next decade
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def lit(s):
    """A number for literal text (alt text, long description): Unicode minus sign."""
    return s.replace("-", "\u2212")


# ---------------------------------------------------------------------------------------
# Constants of mathematics, printed once
# ---------------------------------------------------------------------------------------
LN2 = sig(math.log(2), 3)                              # 0.693
LN10 = sig(math.log(10), 4)                            # 2.303
LOG2 = sig(math.log10(2), 3)                           # 0.301
val.add("s02-ln2", LN2)
val.add("s02-ln10", LN10)
val.add("s02-log2", LOG2)
val.add("s02-R", f"{R:.3f}")                           # 8.314
val.add("s02-e", sig(math.e, 6))                       # 2.71828, Euler's number

# ---------------------------------------------------------------------------------------
# Iodine-131: half-life printed to three figures (flag N3); k from the printed value
# ---------------------------------------------------------------------------------------
I_TH_REG = DATA["nuclides"]["I-131"]["half_life"]["value"]   # d
I_TH = sig(I_TH_REG, 3)                                # "8.02"
I_K = sig(f(LN2) / f(I_TH), 3)                         # "0.0864" d-1
assert abs(f(I_K) - math.log(2) / I_TH_REG) < 5e-5
val.add("s02-i-th", I_TH)
val.add("s02-i-k", I_K)
val.add("s02-i-2th", sig(2 * f(I_TH), 3))              # 16.0 d, a quarter left
val.add("s02-i-3th", sig(3 * f(I_TH), 3))              # 24.1 d, an eighth left

# Worked example: time for the iodine-131 in a patient to fall to 1.00 percent
EX_PCT = 1.00
ex_ratio = 100 / EX_PCT                                # 100
EX_LN = sig(math.log(ex_ratio), 4)                     # 4.605
ex_t = sig(f(EX_LN) / f(I_K), 3)                       # 53.3 d
val.add("s02-ex-pct", f"{EX_PCT:.2f}")
val.add("s02-ex-frac", f"{EX_PCT / 100:.4f}")          # 0.0100 -> printed with three figures
val.add("s02-ex-ratio", f"{ex_ratio:.0f}")
val.add("s02-ex-ln", EX_LN)
val.add("s02-ex-t", ex_t)
ex_n6, ex_n7 = 6, 7
val.add("s02-ex-t6", sig(ex_n6 * f(I_TH), 3))          # 48.1 d
val.add("s02-ex-t7", sig(ex_n7 * f(I_TH), 3))          # 56.1 d
val.add("s02-ex-f6", sig(100 * 2.0 ** -ex_n6, 3))      # 1.56 percent
val.add("s02-ex-f7", sig(100 * 2.0 ** -ex_n7, 3))      # 0.781 percent
WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
         8: "eight", 9: "nine"}                      # numbers one to nine are spelled out in prose
val.add("s02-ex-n6", WORDS[ex_n6])
val.add("s02-ex-n7", WORDS[ex_n7])
val.add("s02-ex-2n6", f"{2 ** ex_n6}")
val.add("s02-ex-2n7", f"{2 ** ex_n7}")
assert f(I_TH) * ex_n6 < f(ex_t) < f(I_TH) * ex_n7

# ---------------------------------------------------------------------------------------
# Ibuprofen: the label gives a range, 1.8-2.0 h; the text takes 2.0 h and says so
# ---------------------------------------------------------------------------------------
IBU = DATA["materials"]["ibuprofen"]["serum_half_life_fda"]["value"]
IBU_LO, IBU_HI = IBU                                   # 1.8, 2.0 h
B_TH = f"{IBU_HI:.1f}"                                 # "2.0"
B_K = sig(f(LN2) / f(B_TH), 3)                         # 0.347 h-1, a third figure kept
val.add("s02-b-th", B_TH)
val.add("s02-b-thlo", f"{IBU_LO:.1f}")
val.add("s02-b-k", B_K)
val.add("s02-b-peak-lo", "1")                          # label: peak "one to two hours" after a dose
val.add("s02-b-peak-hi", "2")
# Quick example: fraction of a dose left after 24 h
QE_T = 24
qe_n = QE_T / f(B_TH)                                  # 12 half-lives
assert abs(qe_n - 12) < 1e-12
qe_frac = 2.0 ** -qe_n
qe_m, qe_e = mant_exp(qe_frac, 2)                      # 2.4e-4
val.add("s02-qe-t", f"{QE_T}")
val.add("s02-qe-n", f"{qe_n:.0f}")
val.add("s02-qe-2n", f"{2 ** int(qe_n)}")   # 4096 in math mode (four digits ungrouped, D25)
val.add("s02-qe-m", qe_m)
val.add("s02-qe-e", qe_e)
val.add("s02-qe-pct", sig(100 * qe_frac, 2))           # 0.024 percent
# Your turn: time to fall to 10 percent of the peak, t = ln 10 / k
yt_t = sig(f(LN10) / f(B_K), 2)                        # 6.6 h
assert abs(f(yt_t) - IBU_HI * math.log2(10)) < 0.05
val.add("s02-yt-pct", "10")
val.add("s02-yt-t", yt_t)

# Tangent and chords at t = 4.0 h on the curve c/c0 = 2^(-t/t_half)
TAN_T = 4.0
tan_y = 2.0 ** (-TAN_T / f(B_TH))                      # 0.25, two half-lives
tan_slope = sig(f(B_K) * tan_y, 2)                     # 0.087 h-1 (magnitude)
assert tan_slope == sig(math.log(2) / IBU_HI * tan_y, 2)
val.add("s02-tan-t", f"{TAN_T:.1f}")
val.add("s02-tan-y", f"{tan_y:.2f}")
val.add("s02-tan-slope", tan_slope)
val.add("s02-tan-pct", sig(100 * f(tan_slope), 2))     # 8.7 percent of the peak per hour
for key, dt in (("ch1", 1.0), ("ch01", 0.10)):
    y2 = 2.0 ** (-(TAN_T + dt) / f(B_TH))
    val.add(f"s02-{key}-dt", f"{dt:.1f}" if dt >= 1 else f"{dt:.2f}")
    val.add(f"s02-{key}-slope", sig((tan_y - y2) / dt, 2))   # magnitude
# area under the concentration curve from 0 to a long time, relative to the peak: 1/k
val.add("s02-auc", sig(1 / f(B_K), 2))                 # 2.9 h

# ---------------------------------------------------------------------------------------
# In practice: the narrow window of arterial blood pH (women's range; men's has the same width)
# ---------------------------------------------------------------------------------------
BLOOD = DATA["materials"]["blood_acid_base"]["reference_ranges_arterial"]["value"]
wom = [r for r in BLOOD if r["group"] == "women"][0]
men = [r for r in BLOOD if r["group"] == "men"][0]
bl_span = wom["pH_high"] - wom["pH_low"]
assert abs(bl_span - (men["pH_high"] - men["pH_low"])) < 1e-9
BL_SPAN = f"{bl_span:.2f}"                             # 0.06
val.add("s02-bl-lo", f"{wom['pH_low']:.2f}")
val.add("s02-bl-hi", f"{wom['pH_high']:.2f}")
val.add("s02-bl-mlo", f"{men['pH_low']:.2f}")
val.add("s02-bl-mhi", f"{men['pH_high']:.2f}")
val.add("s02-bl-span", BL_SPAN)
bl_fac = 10 ** f(BL_SPAN)                              # 1.148
val.add("s02-bl-fac", sig(bl_fac, 3))
val.add("s02-bl-pct", sig(100 * (bl_fac - 1), 2))      # 15 percent
BL_FALL = 0.30
val.add("s02-bl-fall", f"{BL_FALL:.2f}")
val.add("s02-bl-fallx", WORDS[round(BL_FALL / f(BL_SPAN))])   # five times the window
val.add("s02-bl-fallfac", sig(10 ** BL_FALL, 2))       # 2.0

# ---------------------------------------------------------------------------------------
# Derivative rules: a stone dropped from rest, x = g t^2 / 2, speed g t
# ---------------------------------------------------------------------------------------
ST_T = 1.50                                            # s, chosen
G4 = sig(G_N, 4)                                       # 9.807, as Sections 6.3, 6.4, 7.3 print it
val.add("s02-g", G4)
val.add("s02-st-t", f"{ST_T:.2f}")
val.add("s02-st-v", sig(f(G4) * ST_T, 3))              # 14.7 m/s
assert sig(f(G4) * ST_T, 3) == sig(G_N * ST_T, 3)
val.add("s02-st-x", sig(0.5 * f(G4) * ST_T ** 2, 3))   # 11.0 m
assert sig(0.5 * f(G4) * ST_T ** 2, 3) == sig(0.5 * G_N * ST_T ** 2, 3)
# product rule at constant temperature: if V grows by this percent per second, p falls by it
val.add("s02-pv-pct", "2.0")

# ---------------------------------------------------------------------------------------
# Chain rule: rms speed of nitrogen warmed at a steady rate
# ---------------------------------------------------------------------------------------
M_N2 = species("N2", "molar_mass") / 1000              # kg/mol
CH_T = 300.0                                           # K, chosen
CH_RATE = 5.0                                          # K per minute, chosen
vrms = math.sqrt(3 * R * CH_T / M_N2)
CH_V = sig(vrms, 3)                                    # 517 m/s
CH_DVDT = sig(f(CH_V) / (2 * CH_T), 3)                 # 0.862 m s-1 K-1
CH_DVDTIME = sig(f(CH_DVDT) * CH_RATE, 2)              # 4.3 m s-1 per minute
assert abs(f(CH_DVDT) - vrms / (2 * CH_T)) < 1e-3
val.add("s02-ch-T", f"{CH_T:.0f}")
val.add("s02-ch-rate", f"{CH_RATE:.1f}")
# v2 (D24, formatting.md 7): prose prints three figures, 0.0280 kg/mol (v1: 0.0280134); the
# speed is computed from the unrounded molar mass, as before
val.add("s02-ch-M", sig(M_N2, 3))                       # 0.0280 kg/mol
assert CH_V == sig(math.sqrt(3 * R * CH_T / f(sig(M_N2, 3))), 3)
val.add("s02-ch-v", CH_V)
val.add("s02-ch-dvdT", CH_DVDT)
val.add("s02-ch-dvdt", CH_DVDTIME)

# ---------------------------------------------------------------------------------------
# Integral as an area: 0.500 mol of ideal gas at 400 K, volume doubled from 8.00 L to 16.0 L.
# Chapter editor, 2026-11-13 (flag C6): Section 2.2 uses 1.00 mol at 298 K doubling its volume,
# so the area example here is a different case for the same mathematics. AR_RT is nRT in kJ.
# ---------------------------------------------------------------------------------------
AR_N, AR_T, AR_V1, AR_V2 = 0.500, 400.0, 8.00, 16.0    # mol, K, L, L
AR_RT = sig(AR_N * R * AR_T / 1000, 3)                 # nRT = 1.66 kJ
AR_W = sig(f(AR_RT) * f(LN2), 3)                       # 1.15 kJ
assert AR_W == sig(AR_N * R * AR_T * math.log(2) / 1000, 3)
p1 = AR_N * R * AR_T / (AR_V1 / 1000) / 1e5            # bar
p2 = AR_N * R * AR_T / (AR_V2 / 1000) / 1e5
val.add("s02-ar-n", f"{AR_N:.3f}")
val.add("s02-ar-T", f"{AR_T:.0f}")
val.add("s02-ar-V1", f"{AR_V1:.2f}")
val.add("s02-ar-V2", f"{AR_V2:.1f}")
val.add("s02-ar-RT", AR_RT)
val.add("s02-ar-w", AR_W)
val.add("s02-ar-p1", sig(p1, 3))                       # 2.48 bar
val.add("s02-ar-p2", sig(p2, 3))                       # 1.24 bar
# bounding rectangles: p x (V2 - V1); 1 bar L = 100 J
val.add("s02-ar-rhi", sig(f(sig(p1, 3)) * (AR_V2 - AR_V1) / 10, 3))   # kJ
val.add("s02-ar-rlo", sig(f(sig(p2, 3)) * (AR_V2 - AR_V1) / 10, 3))
val.add("s02-ar-barL", "100")
val.add("s02-ar-dV", f"{AR_V2 - AR_V1:.1f}")

# ---------------------------------------------------------------------------------------
# Partial derivative: nitrogen isochore at 1 mol/L, centered difference over 299-301 K
# ---------------------------------------------------------------------------------------
ISO = species("N2", "isochores_300K")
rows = {r["T"]: r["p"] for r in ISO if r["rho"] == 1.0}
PD_P1, PD_P2 = f"{rows[299.0]:.4f}", f"{rows[301.0]:.4f}"
pd_meas = sig((f(PD_P2) - f(PD_P1)) / 2.0, 3)          # 0.0876 bar/K
pd_ideal = sig(R * 1.0 * 1000 / 1e5, 3)                # nR/V per mol/L: 0.0831 bar/K
val.add("s02-pd-rho", "1")
val.add("s02-pd-T1", "299")
val.add("s02-pd-T2", "301")
val.add("s02-pd-T", "300")
val.add("s02-pd-dT", "2")
val.add("s02-pd-p1", PD_P1)
val.add("s02-pd-p2", PD_P2)
val.add("s02-pd-dp", f"{f(PD_P2) - f(PD_P1):.4f}")
val.add("s02-pd-meas", pd_meas)
val.add("s02-pd-ideal", pd_ideal)
val.add("s02-pd-pct", sig(100 * (f(pd_meas) / f(pd_ideal) - 1), 2))   # 5.4 percent

# ---------------------------------------------------------------------------------------
# Straight lines: slope of log10 N against t for iodine-131, and the misconception
# ---------------------------------------------------------------------------------------
SL = sig(f(I_K) / f(LN10), 3)                          # 0.0375 decades per day
val.add("s02-sl", SL)
# time per decade by the route the text prints: t_half / log10 2 = 8.02 d / 0.301
SL_DEC = sig(f(I_TH) / f(LOG2), 3)                     # 26.6 d per decade
assert SL_DEC == sig(f(I_TH) * math.log(10) / math.log(2), 3)   # exact route from 8.02 d
val.add("s02-sl-dec", SL_DEC)
mc_th = sig(f(LN2) / f(SL), 3)                         # 18.5 d, the wrong half-life
assert mc_th == sig(f(LN10) * f(I_TH), 3)              # ln 10 times the printed half-life
val.add("s02-mc-th", mc_th)
val.add("s02-b-sl", sig(f(B_K) / f(LN10), 3))          # ibuprofen, decades per hour (figure)

# ---------------------------------------------------------------------------------------
# Figure 1: ibuprofen concentration relative to the peak, linear and logarithmic axes
# ---------------------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "Arial", "mathtext.it": "Arial:italic",
    "mathtext.bf": "Arial:bold", "mathtext.sf": "Arial", "font.size": 8, "axes.linewidth": 0.7,
    "axes.edgecolor": SLATE, "axes.labelcolor": SLATE, "xtick.color": SLATE, "ytick.color": SLATE,
    "text.color": SLATE, "xtick.direction": "in", "ytick.direction": "in",
    "svg.fonttype": "none", "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})
TMAX = 12.0
th = IBU_HI
ts = [i * 0.1 for i in range(int(TMAX * 10) + 1)]
ys = [2.0 ** (-t / th) for t in ts]
kk = math.log(2) / th
fig, (a1, a2) = plt.subplots(2, 1, figsize=(3.25, 4.3))
fig.subplots_adjust(hspace=0.38)
# (a) linear axis with the tangent at TAN_T
a1.plot(ts, ys, color=GARNET, lw=1.4)
tl = [TAN_T - 2.3, TAN_T + 2.6]
a1.plot(tl, [tan_y - kk * tan_y * (t - TAN_T) for t in tl], color=BLUE, lw=1.0, ls=(0, (5, 2)))
a1.plot([TAN_T], [tan_y], "o", color=BLUE, ms=3.5)
a1.text(4.9, 0.31, f"dashed tangent at {TAN_T:.1f} h:\nslope \u2212{tan_slope} per hour",
        color=BLUE, ha="left", va="bottom")
a1.set_xlim(0, TMAX)
a1.set_ylim(0, 1.05)
a1.set_xticks(range(0, 13, 2))
a1.set_xlabel("Time, $t$/h")
a1.set_ylabel("Concentration\nrelative to the peak")
a1.text(-0.2, 1.08, "(a)", transform=a1.transAxes, fontweight="bold", va="bottom")
# (b) base-10 logarithmic axis: a straight line; equal steps of one half-life
a2.semilogy(ts, ys, color=GARNET, lw=1.4)
hl = [2 * i for i in range(7)]
a2.plot(hl, [2.0 ** (-t / th) for t in hl], "o", color=GARNET, ms=3.5)
for i in range(6):
    t0, t1 = hl[i], hl[i + 1]
    y0, y1 = 2.0 ** (-t0 / th), 2.0 ** (-t1 / th)
    a2.plot([t0, t1, t1], [y0, y0, y1], color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
a2.text(hl[1] + 0.25, 2.0 ** (-hl[1] / th) * 1.2, "each step: one half-life,\n"
        f"{B_TH} h, and a factor of 1/2", ha="left", va="bottom", color=SLATE)
a2.set_xlim(0, TMAX)
a2.set_ylim(0.01, 1.3)
a2.set_xticks(range(0, 13, 2))
a2.set_yticks([0.01, 0.1, 1])
a2.set_yticklabels(["0.01", "0.1", "1"])
a2.set_xlabel("Time, $t$/h")
a2.set_ylabel("Concentration\nrelative to the peak")
a2.text(-0.2, 1.08, "(b)", transform=a2.transAxes, fontweight="bold", va="bottom")
for ax in (a1, a2):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch00_02_decay." + ext))
if os.environ.get("S02_PREVIEW"):                      # PNG for looking at the figure only
    fig.savefig(os.path.join(os.environ["S02_PREVIEW"], "ch00_02_decay.png"), dpi=200)
plt.close(fig)
with open(os.path.join(FIG, "ch00_02_decay.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Time/h", "Concentration relative to the peak"])
    for t in [0.5 * i for i in range(int(TMAX * 2) + 1)]:
        w.writerow([f"{t:.1f}", f"{2.0 ** (-t / th):.4f}"])
end_frac = 2.0 ** (-TMAX / th)
val.add("s02-f1-tmax", f"{TMAX:.0f}")
val.add("s02-f1-end", sig(end_frac, 2))               # 0.016
val.add("s02-f1-nhalf", f"{TMAX / th:.0f}")
val.add("s02-f1-alt", (
    "Two graphs of a computed drug concentration against time: a falling curve on a linear axis "
    "and a straight line on a logarithmic axis."))
assert len(val.items[-1][1]) <= 150
val.add("s02-f1-long", (
    f"Both panels show the serum concentration of ibuprofen divided by its peak value, computed "
    f"for a half-life of {B_TH} h, over {TMAX:.0f} h. In panel (a), on a linear axis from 0 to 1, "
    f"the curve falls steeply at first and then ever more slowly, from 1 at time zero to 0.5 at "
    f"{B_TH} h, 0.25 at {TAN_T:.1f} h and {sig(end_frac, 2)} at {TMAX:.0f} h. A dashed tangent line "
    f"touches the curve at {TAN_T:.1f} h; its slope is {lit('-' + tan_slope)} per hour. In panel (b) "
    f"the same values are plotted on a base-10 logarithmic axis from 0.01 to 1, where they fall on "
    f"a straight line. Dots mark every {B_TH} h, and dotted steps between them show that each "
    f"half-life is the same horizontal distance and the same vertical drop, a factor of one half."))

# ---------------------------------------------------------------------------------------
# Figure 2: the area under p(V) for 0.500 mol at 400 K from 8.00 L to 16.0 L
# ---------------------------------------------------------------------------------------
VMIN, VMAX = 3.0, 24.0
YMAX = 6.0                                             # bar; the curve at VMIN (5.54 bar) is drawn
vs = [VMIN + 0.1 * i for i in range(int((VMAX - VMIN) * 10) + 1)]
ps = [AR_N * R * AR_T / (v / 1000) / 1e5 for v in vs]
assert max(ps) < YMAX
fig, ax = plt.subplots(figsize=(3.25, 2.5))
vsh = [v for v in vs if AR_V1 - 1e-9 <= v <= AR_V2 + 1e-9]
ax.fill_between(vsh, [AR_N * R * AR_T / (v / 1000) / 1e5 for v in vsh], 0, color=GOLDB, lw=0)
SV, SW = 9.0, 0.45                                     # one strip, for the picture of a sum
sp = AR_N * R * AR_T / (SV / 1000) / 1e5
# gold fill on the gold tint is only 1.4:1, so the strip gets a thin slate outline
ax.add_patch(matplotlib.patches.Rectangle((SV, 0), SW, sp, facecolor=GOLD, edgecolor=SLATE,
                                          lw=0.6))
ax.plot(vs, ps, color=GARNET, lw=1.4)
ax.annotate("one strip:\nheight $p$, width d$V$", xy=(SV + SW / 2, sp + 0.03), xytext=(12.5, 3.0),
            ha="left", va="center", color=SLATE,
            arrowprops=dict(arrowstyle="-", color=SLATE, lw=0.6, shrinkA=1, shrinkB=0))
ax.text(12.9, 0.5, f"area\n{AR_W} kJ", ha="center", va="center", color=SLATE)
ax.text(16.8, AR_N * R * AR_T / (16.8 / 1000) / 1e5 + 0.12, f"$p$ = $nRT$/$V$, {AR_T:.0f} K",
        color=GARNET, ha="left", va="bottom")
ax.set_xlim(0, VMAX)
ax.set_ylim(0, YMAX)
ax.set_yticks(range(0, 7))
ax.set_xticks([0, 4, 8, 12, 16, 20, 24])
ax.set_xlabel("Volume, $V$/L")
ax.set_ylabel("Pressure, $p$/bar")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch00_02_area." + ext))
if os.environ.get("S02_PREVIEW"):
    fig.savefig(os.path.join(os.environ["S02_PREVIEW"], "ch00_02_area.png"), dpi=200)
plt.close(fig)
with open(os.path.join(FIG, "ch00_02_area.csv"), "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["Volume/L", "Pressure/bar"])
    for v in [VMIN + 1.0 * i for i in range(int(VMAX - VMIN) + 1)]:
        w.writerow([f"{v:.1f}", f"{AR_N * R * AR_T / (v / 1000) / 1e5:.3f}"])
val.add("s02-f2-vmin", f"{VMIN:.0f}")
val.add("s02-f2-vmax", f"{VMAX:.0f}")
val.add("s02-f2-pmin", sig(AR_N * R * AR_T / (VMAX / 1000) / 1e5, 2))
val.add("s02-f2-pmax", sig(AR_N * R * AR_T / (VMIN / 1000) / 1e5, 3))
val.add("s02-f2-alt", (
    f"Graph of pressure against volume for {AR_N:.3f} mol of ideal gas at {AR_T:.0f} K, with the "
    f"area under the curve from {AR_V1:.0f} to {AR_V2:.0f} L shaded."))
assert len(val.items[-1][1]) <= 150
val.add("s02-f2-long", (
    f"A single falling curve, the pressure of {AR_N:.3f} mol of ideal gas at {AR_T:.0f} K, "
    f"computed from p = nRT/V, on a volume axis from 0 to {VMAX:.0f} L and a pressure axis from "
    f"0 to {YMAX} bar. The pressure falls from {sig(AR_N * R * AR_T / (VMIN / 1000) / 1e5, 3)} bar at "
    f"{VMIN:.0f} L to {sig(p1, 3)} bar at {AR_V1:.2f} L, {sig(p2, 3)} bar at {AR_V2:.1f} L and "
    f"{sig(AR_N * R * AR_T / (VMAX / 1000) / 1e5, 2)} bar at {VMAX:.0f} L. The region under the "
    f"curve between {AR_V1:.2f} and {AR_V2:.1f} L is shaded and labeled with its area, {AR_W} kJ. "
    f"One narrow strip inside it, near {SV:.0f} L, is shaded darker, outlined, and labeled as a "
    f"strip of height p and width dV."))

# ---------------------------------------------------------------------------------------
# Practice items
# ---------------------------------------------------------------------------------------
# P1 iodine-131: fraction left after 30.0 d, rate at that time, time to fall to 5.00 percent
P1_T, P1_PCT = 30.0, 5.00
# v2 (D24, PC-031): every result from the stated 8.02 d at full precision, rounded once (v1 printed
# 0.0749 from the rounded k = 0.0864 per day); the solution shows k and the fraction with a
# fourth figure, so that its printed steps give its printed results
p1_kf = math.log(2) / f(I_TH)                          # per day, unrounded
p1_k4 = sig(p1_kf, 4)                                  # 0.08643
p1_x = sig(p1_kf * P1_T, 4)                            # 2.593
p1_frac = sig(math.exp(-p1_kf * P1_T), 3)              # 0.0748
p1_frac4 = sig(math.exp(-p1_kf * P1_T), 4)             # 0.07481
p1_rate = sig(p1_kf * math.exp(-p1_kf * P1_T), 3)      # 0.00647 per day
p1_ln = sig(math.log(100 / P1_PCT), 4)                 # ln 20 = 2.996
p1_t = sig(math.log(100 / P1_PCT) / p1_kf, 3)          # 34.7 d
assert p1_frac == sig(math.exp(-f(p1_x)), 3) and p1_rate == sig(f(p1_k4) * f(p1_frac4), 3)
assert p1_t == sig(f(p1_ln) / f(p1_k4), 3)
assert abs(f(p1_frac) - 2.0 ** (-P1_T / I_TH_REG)) < 5e-4
val.add("s02-p1-k4", p1_k4)
val.add("s02-p1-frac4", p1_frac4)
val.add("s02-p1-t", f"{P1_T:.1f}")
val.add("s02-p1-x", p1_x)
val.add("s02-p1-frac", p1_frac)
val.add("s02-p1-pctleft", sig(100 * f(p1_frac), 3))
val.add("s02-p1-rate", p1_rate)
val.add("s02-p1-ratepct", sig(100 * f(p1_rate), 3))
val.add("s02-p1-pct", f"{P1_PCT:.2f}")
val.add("s02-p1-ratio", f"{100 / P1_PCT:.0f}")
val.add("s02-p1-ln", p1_ln)
val.add("s02-p1-tt", p1_t)
val.add("s02-p1-nhalf", sig(P1_T / f(I_TH), 3))       # 3.74 half-lives
# P2 pH: two standard buffers at 25 degC, and a factor of 5.0 back to a pH change
BUF = DATA["materials"]["ph_standard_buffers"]
ph_a = [r["pH"] for r in BUF["phthalate_srm185i"]["value"] if r["t"] == 25][0]
ph_b = [r["pH"] for r in BUF["phosphate_equimolal_srm186g"]["value"] if r["t"] == 25][0]
P2_A, P2_B = f"{ph_a:.3f}", f"{ph_b:.3f}"
p2_d = f"{f(P2_B) - f(P2_A):.3f}"                      # 2.859
p2_fac = sig(10 ** f(p2_d), 3)                         # 723
p2_ln = sig(f(LN10) * f(p2_d), 3)                      # 6.58
assert p2_ln == sig(math.log(10 ** (ph_b - ph_a)), 3)
P2_X = 5.0
val.add("s02-p2-tc", "25")                             # degC, the certificates' row
val.add("s02-p2-tk", "298")                            # 25 degC in kelvin, to the kelvin
val.add("s02-p2-a", P2_A)
val.add("s02-p2-b", P2_B)
val.add("s02-p2-d", p2_d)
val.add("s02-p2-fac", p2_fac)
val.add("s02-p2-ln", p2_ln)
val.add("s02-p2-x", f"{P2_X:.1f}")
val.add("s02-p2-dph", sig(math.log10(P2_X), 2))        # 0.70
# P3 sealed rigid steel cylinder of nitrogen warmed at a steady rate: dp/dt by the chain rule
P3_N, P3_V, P3_RATE = 2.00, 10.0, 3.0                  # mol, L, K per minute
p3_slope = sig(P3_N * f(f"{R:.3f}") / (P3_V / 1000) / 1e5, 3)   # bar/K, 0.0166
p3_dpdt = sig(f(p3_slope) * P3_RATE, 2)                # bar per minute, 0.050
val.add("s02-p3-n", f"{P3_N:.2f}")
val.add("s02-p3-V", f"{P3_V:.1f}")
val.add("s02-p3-rate", f"{P3_RATE:.1f}")
p3_pa_m, p3_pa_e = mant_exp(P3_N * f(f"{R:.3f}") / (P3_V / 1000), 3)    # 1.66e3 Pa/K
val.add("s02-p3-slopePa-m", p3_pa_m)
val.add("s02-p3-slopePa-e", p3_pa_e)
assert f(p3_slope) == f(p3_pa_m) * 10 ** int(p3_pa_e) / 1e5
val.add("s02-p3-slope", p3_slope)
val.add("s02-p3-dpdt", p3_dpdt)
val.add("s02-p3-hour", sig(f(p3_dpdt) * 60, 2))        # bar per hour
# (b) the same gas behind a moving piston (chapter editor, flag C18: the quotient rule), at the
# moment when T = 300 K and V = 10.0 L, with the volume growing at a stated rate
P3_T, P3_DV = 300.0, 0.050                             # K; L per minute, chosen
p3b_p = sig(P3_N * f(f"{R:.3f}") * P3_T / (P3_V / 1000) / 1e5, 3)   # bar, 4.99
p3b_fT = sig(100 * P3_RATE / P3_T, 2)                  # percent per minute, 1.0
p3b_fV = sig(100 * P3_DV / P3_V, 2)                    # percent per minute, 0.50
# quotient rule: dp/dt = nR (V dT/dt - T dV/dt)/V^2 = p (dT/dt / T - dV/dt / V)
p3b_dpdt = sig(f(p3b_p) * (f(p3b_fT) - f(p3b_fV)) / 100, 2)          # bar per minute, 0.025
assert p3b_dpdt == sig(P3_N * R * (P3_V / 1000 * P3_RATE - P3_T * P3_DV / 1000)
                       / (P3_V / 1000) ** 2 / 1e5, 2)
val.add("s02-p3-T", f"{P3_T:.0f}")
val.add("s02-p3-dV", f"{P3_DV:.3f}")
val.add("s02-p3b-p", p3b_p)
val.add("s02-p3b-fT", p3b_fT)
val.add("s02-p3b-fV", p3b_fV)
val.add("s02-p3b-fp", sig(f(p3b_fT) - f(p3b_fV), 2))   # percent per minute, 0.50
val.add("s02-p3b-dpdt", p3b_dpdt)
assert abs(2 * f(p3b_dpdt) - f(p3_dpdt)) < 1e-9        # "half as fast" in the solution
# P4 work as an area: volume triples, then compressed back to a third
P4_N, P4_T, P4_V1 = 2.00, 350.0, 4.00                  # mol, K, L
P4_V2 = 3 * P4_V1                                      # 12.0 L
# a fourth figure in RT and a fifth in ln 3, so that the printed chain gives the one-step result
P4_RT = sig(R * P4_T / 1000, 4)                        # 2.910 kJ/mol
P4_LN3 = sig(math.log(3), 5)                           # 1.0986
p4_w = sig(P4_N * f(P4_RT) * f(P4_LN3), 3)             # 6.39 kJ
assert p4_w == sig(P4_N * R * P4_T * math.log(3) / 1000, 3)
val.add("s02-p4-n", f"{P4_N:.2f}")
val.add("s02-p4-T", f"{P4_T:.0f}")
val.add("s02-p4-V1", f"{P4_V1:.2f}")
val.add("s02-p4-V2", f"{P4_V2:.1f}")
val.add("s02-p4-RT", P4_RT)
val.add("s02-p4-ln3", P4_LN3)
val.add("s02-p4-w", p4_w)
# P5 a straight line on a semi-log plot through two read points: the half-life of a tracer
P5_A0, P5_T = 400.0, 20.0                              # MBq at t = 0, d
# v2 (D24, PC-031): the reading at 20.0 d is a synthetic datum, now generated with the printed
# 8.02 d (71.0 MBq; v1 used the registry's 8.0233 d, 71.1 MBq, whose unrounded chain gives 8.03 d),
# and every step is computed from the unrounded logarithms, rounded once. The logarithms print
# with four decimals, so that the printed difference gives the printed slope.
P5_A1 = sig(P5_A0 * 2.0 ** (-P5_T / f(I_TH)), 3)       # 71.0 MBq, as read from the line
p5_sf = (math.log10(P5_A0) - math.log10(f(P5_A1))) / P5_T   # decades per day, unrounded
p5_l0, p5_l1 = f"{math.log10(P5_A0):.4f}", f"{math.log10(f(P5_A1)):.4f}"   # 2.6021, 1.8513
p5_sl = sig(p5_sf, 3)                                  # 0.0375 decades per day (magnitude)
p5_k = sig(math.log(10) * p5_sf, 3)                    # 0.0864 per day
p5_th = sig(math.log(2) / (math.log(10) * p5_sf), 3)   # 8.02 d
assert p5_sl == sig((f(p5_l0) - f(p5_l1)) / P5_T, 3)
assert p5_k == sig(f(LN10) * f(p5_sl), 3) and p5_th == sig(f(LN2) / f(p5_k), 3) == I_TH
val.add("s02-p5-a0", f"{P5_A0:.0f}")
val.add("s02-p5-a1", P5_A1)
val.add("s02-p5-t", f"{P5_T:.1f}")
val.add("s02-p5-l0", p5_l0)
val.add("s02-p5-l1", p5_l1)
val.add("s02-p5-sl", p5_sl)
val.add("s02-p5-k", p5_k)
val.add("s02-p5-th", p5_th)
print("P5", P5_A1, p5_l0, p5_l1, p5_sl, p5_k, p5_th)
# P6 power rule for integrals: work to pull a +e/-e ion pair apart from r0 to infinity,
# the area under e^2/(4 pi eps0 r^2), which is e^2/(4 pi eps0 r0)
E_CH = DATA["constants"]["e"]["value"]                 # C (exact)
EPS0 = DATA["constants"]["epsilon_0"]["value"]         # F m-1 (CODATA 2022)
P6_R = 300.0                                           # pm, chosen
p6_e_m, p6_e_e = mant_exp(E_CH, 4)                     # 1.602e-19 C
p6_eps_m, p6_eps_e = mant_exp(EPS0, 4)                 # 8.854e-12 F/m
p6_r_m, p6_r_e = mant_exp(P6_R * 1e-12, 3)             # 3.00e-10 m
e_pr = f(p6_e_m) * 10 ** int(p6_e_e)
eps_pr = f(p6_eps_m) * 10 ** int(p6_eps_e)
r_pr = f(p6_r_m) * 10 ** int(p6_r_e)
p6_den_m, p6_den_e = mant_exp(4 * math.pi * eps_pr * r_pr, 4)       # 3.338e-20 F
p6_e2_m, p6_e2_e = mant_exp(e_pr ** 2, 4)                           # 2.566e-38 C^2
den_pr = f(p6_den_m) * 10 ** int(p6_den_e)
e2_pr = f(p6_e2_m) * 10 ** int(p6_e2_e)
p6_w_m, p6_w_e = mant_exp(e2_pr / den_pr, 3)                         # 7.69e-19 J
w_exact = E_CH ** 2 / (4 * math.pi * EPS0 * P6_R * 1e-12)
assert (p6_w_m, p6_w_e) == mant_exp(w_exact, 3)
NA_M, NA_E = mant_exp(N_A, 4)                                        # 6.022e23
w_pr = f(p6_w_m) * 10 ** int(p6_w_e)
p6_wmol = sig(w_pr * f(NA_M) * 10 ** int(NA_E) / 1000, 3)            # 463 kJ/mol
assert p6_wmol == sig(w_exact * N_A / 1000, 3)
val.add("s02-p6-r", f"{P6_R:.0f}")
for key, (m, e) in (("e", (p6_e_m, p6_e_e)), ("eps", (p6_eps_m, p6_eps_e)),
                    ("r", (p6_r_m, p6_r_e)), ("den", (p6_den_m, p6_den_e)),
                    ("e2", (p6_e2_m, p6_e2_e)), ("w", (p6_w_m, p6_w_e)), ("NA", (NA_M, NA_E))):
    val.add(f"s02-p6-{key}-m", m)
    val.add(f"s02-p6-{key}-e", e)
val.add("s02-p6-wmol", p6_wmol)
print("P6", p6_den_m, p6_den_e, p6_e2_m, p6_e2_e, p6_w_m, p6_w_e, p6_wmol)

# ---------------------------------------------------------------------------------------
# Challenges
# ---------------------------------------------------------------------------------------
# C1 area under the ibuprofen curve relative to the peak for both ends of the label's range
c1_lo = sig(IBU_LO / f(LN2), 2)                        # 2.6 h
c1_hi = sig(IBU_HI / f(LN2), 2)                        # 2.9 h
c1_ratio = sig(IBU_HI / IBU_LO, 3)                     # 1.11
val.add("s02-c1-lo", c1_lo)
val.add("s02-c1-hi", c1_hi)
val.add("s02-c1-klo", sig(f(LN2) / IBU_LO, 3))         # 0.385 h-1
val.add("s02-c1-ratio", c1_ratio)
val.add("s02-c1-pct", sig(100 * (f(c1_ratio) - 1), 2)) # 11 percent
# (d) the area beyond 6.0 h, three half-lives (chapter editor, flag C15: the Quick example already
# gives the 24 h fraction)
C1_T = 6.0                                             # h, chosen
c1_n = C1_T / IBU_HI
assert abs(c1_n - 3) < 1e-12
val.add("s02-c1-t", f"{C1_T:.1f}")
val.add("s02-c1-n", f"{c1_n:.0f}")
val.add("s02-c1-nw", WORDS[round(c1_n)])
val.add("s02-c1-tail", sig(100 * 2.0 ** -c1_n, 3))     # 12.5 percent of the area beyond 6.0 h
# C2 the Lennard-Jones potential of two argon atoms: minimum, depth and curvature
LJ = [r for r in DATA["kinetics"]["collision_parameters"]["lennard_jones_svehla"]["value"]
      if r["species"] == "Ar"][0]
C2_SIG = f"{LJ['sigma'] * 100:.1f}"                    # 354.2 pm
C2_EK = f"{LJ['eps_over_k']:.1f}"                      # 93.3 K
c2_root = sig(2 ** (1 / 6), 5)                         # 1.1225, a fifth figure so that
c2_rmin = sig(f(c2_root) * f(C2_SIG), 4)               # 397.6 pm keeps the four of sigma
assert c2_rmin == sig(2 ** (1 / 6) * LJ["sigma"] * 100, 4)
c2_eps = sig(K_B * f(C2_EK), 3)                        # J per pair
c2_eps_m, c2_eps_e = mant_exp(f(c2_eps), 3)
c2_epsmol = sig(f(C2_EK) * f(f"{R:.3f}") / 1000, 3)    # kJ/mol, (eps/k_B) R = 0.776
assert c2_epsmol == sig(K_B * LJ["eps_over_k"] * N_A / 1000, 3)
# v2 (D24, PC-031): the curvature from the unrounded depth and r_min (v1 printed 0.588 from the
# rounded 1.29e-21 J); part (c) shows the depth with a fourth figure
c2_eps_f = K_B * LJ["eps_over_k"]                      # J per pair
c2_rmin_f = 2 ** (1 / 6) * LJ["sigma"] * 100 * 1e-12   # m
c2_curv = 72 * c2_eps_f / c2_rmin_f ** 2               # J m-2 = N m-1
val.add("s02-c2-eps4-m", mant_exp(c2_eps_f, 4)[0])     # 1.288
assert sig(c2_curv, 3) == sig(72 * f(mant_exp(c2_eps_f, 4)[0]) * 10 ** int(c2_eps_e)
                              / (f(c2_rmin) * 1e-12) ** 2, 3)
val.add("s02-c2-sig", C2_SIG)
val.add("s02-c2-ek", C2_EK)
val.add("s02-c2-root", c2_root)
val.add("s02-c2-rmin", c2_rmin)
val.add("s02-c2-eps-m", c2_eps_m)
val.add("s02-c2-eps-e", c2_eps_e)
val.add("s02-c2-epsmol", c2_epsmol)
kb_m, kb_e = f"{K_B:.6e}".split("e")                   # 1.380649, -23 (exact constant)
val.add("s02-c2-kB-m", kb_m)
val.add("s02-c2-kB-e", str(int(kb_e)))
val.add("s02-c2-curv", sig(c2_curv, 3))                # N/m
print("C2", c2_root, c2_rmin, c2_eps, c2_epsmol, c2_curv)

# ---------------------------------------------------------------------------------------
for key, text in val.items:
    if key.endswith("-2n"):
        continue                                       # 4{,}096: braces wanted in math mode
    assert not any(c in text for c in "%#&_^\\{}~$"), (key, text)
assert len({k for k, _ in val.items}) == len(val.items)
val.write()
for key, text in val.items:
    if "-long" not in key and "-alt" not in key:
        print(key, "=", text)
