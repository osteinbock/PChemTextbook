"""Section 16.2 Angular momentum as a vector: every number, Figure 16.x (cones of the vector model).

Writes compute/out/ch16_02.tex (values for the text, boxes, practice items, challenges,
solutions, alt text and long description) and figures/ch16_02_cones.{pdf,svg,csv}.
Figure 1 (the cross product) is a TikZ schematic, figures/src/ch16_02_cross.tex, with no numbers.

Registry inputs (registry/data.json): constants.h (hbar = h/2 pi, exact), constants.m_e (P4 only).
Everything else is a chosen vector or a chosen quantum number; the section has no measured data.

Registry numbers check (work/ch15/flags_registry.json, findings N1-N8): every finding concerns
an entry this section does not read (CO line, lipoxygenase, corral, nuclides note, H2 and D2
digits, STM locator, outline wording). Nothing to handle here; the script reads only h and m_e,
which no finding touches.

Printed results follow from printed (rounded) inputs wherever a step prints its inputs; the
asserts below check it.
"""
import csv
import math
import os
import sys
from fractions import Fraction

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from registry import ROOT, Values, const, sig  # noqa: E402

FIG = os.path.join(ROOT, "figures")
os.makedirs(FIG, exist_ok=True)
GARNET, BLUE, DGOLD, NAVY = "#782F40", "#2E6DA4", "#946A00", "#1B3A5C"
SLATE, SLATEB, GOLD_TINT = "#2C2A29", "#565554", "#E7DCC4"

val = Values("ch16_02")


def sci(x, n=3):
    """(mantissa, exponent) strings of x with n significant figures, via the shared sig()."""
    e = int(math.floor(math.log10(abs(x))))
    m = sig(x / 10 ** e, n)
    if abs(float(m)) >= 10:
        e += 1
        m = sig(x / 10 ** e, n)
    return m, str(e)


def add_sci(key, x, n=3):
    """Add key-m and key-e; return the printed value as a float."""
    m, e = sci(x, n)
    val.add(key + "-m", m)
    val.add(key + "-e", e)
    return float(m) * 10 ** int(e)


def addv(key, x, n=3):
    """Add sig(x, n) and return the printed value as a float."""
    return float(val.add(key, sig(x, n)))


def deg(x):
    return math.degrees(x)


def decimals(key, x, d):
    """x with d decimals, rounded by the shared sig() (figures = digits before the point + d)."""
    n = int(math.floor(math.log10(abs(x)))) + 1 + d
    s = sig(x, n)
    assert s == f"{x:.{d}f}", (key, x, s)
    return float(val.add(key, s))


def angle1(key, x):
    """An angle in degrees with one decimal (a printed angle the reader pictures)."""
    return decimals(key, deg(x), 1)


def exact(fr):
    """A fraction whose decimal expansion ends, printed exactly (0.4, not 0.400)."""
    from decimal import Decimal
    s = str(Decimal(fr.numerator) / Decimal(fr.denominator))
    assert Fraction(s) == fr, (fr, s)
    return s


def neg(s):
    """A printed integer for math mode (the minus is a true minus there)."""
    return str(s)


# ---------------------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------------------
H = const("h")                          # J s, exact
HBAR = H / (2 * math.pi)                # J s
ME = const("m_e")                       # kg
HBAR_P = add_sci("s162-hbar", HBAR, 4)  # 1.055 x 10^-34 J s, printed
ME_P = add_sci("s162-me", ME, 4)        # 9.109 x 10^-31 kg

# ---------------------------------------------------------------------------------------
# Entry: l = 1, length 2^(1/2) hbar, components hbar, 0, -hbar
# ---------------------------------------------------------------------------------------
S2 = addv("s162-sqrt2", math.sqrt(2), 3)                  # 1.41
L1_JS = add_sci("s162-l1-L", S2 * HBAR_P, 3)              # from the printed inputs
assert sci(math.sqrt(2) * HBAR, 3) == sci(S2 * HBAR_P, 3)

# ---------------------------------------------------------------------------------------
# Quick example: a = (1, 2, 0), b = (0, 1, 2)
# ---------------------------------------------------------------------------------------
QA, QB = (1, 2, 0), (0, 1, 2)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(u * v for u, v in zip(a, b))


QC = cross(QA, QB)
assert QC == (4, -2, 1)
for name, vec in (("qa", QA), ("qb", QB), ("qc", QC)):
    for comp, c in zip("xyz", vec):
        val.add(f"s162-{name}-{comp}", neg(c))
QC2 = dot(QC, QC)                                          # 21
val.add("s162-qc-sq", str(QC2))
QLEN = addv("s162-qc-len", math.sqrt(QC2), 3)               # 4.58
QA2, QB2 = dot(QA, QA), dot(QB, QB)                         # 5, 5
assert QA2 == QB2 == 5
val.add("s162-qa-sq", str(QA2))
QAB = int(math.sqrt(QA2 * QB2))                          # ab = 5
val.add("s162-qab", str(QAB))
QDOT = dot(QA, QB)                                          # 2
val.add("s162-qdot", str(QDOT))
QCOS = QDOT / math.sqrt(QA2 * QB2)                          # 0.4
QCOS_FR = Fraction(QDOT, int(math.sqrt(QA2 * QB2)))         # exact: 2/5
val.add("s162-qcos", exact(QCOS_FR))                       # 0.4 (exact, numbers N1)
val.add("s162-qcos2", exact(QCOS_FR ** 2))                 # 0.16 (exact)
QSIN = addv("s162-qsin", math.sqrt(1 - QCOS ** 2), 4)       # 0.9165
QTH = angle1("s162-qth", math.acos(QCOS))                   # 66.4
QCHK = addv("s162-qchk", QAB * QSIN, 3)                      # 4.58 from the printed sine
assert sig(QCHK, 3) == sig(QLEN, 3)

# ---------------------------------------------------------------------------------------
# The vector model: cone angles
# ---------------------------------------------------------------------------------------


def cone(l, m):
    return math.acos(m / math.sqrt(l * (l + 1)))


# Worked example, l = 2 (d electron)
L2 = 2
val.add("s162-ex-l", str(L2))
val.add("s162-ex-ll1", str(L2 * (L2 + 1)))                  # 6
EX_LEN = addv("s162-ex-len", math.sqrt(L2 * (L2 + 1)), 3)   # 2.45 (in units of hbar)
EX_JS = add_sci("s162-ex-Ljs", EX_LEN * HBAR_P, 3)          # 2.58 x 10^-34 J s
assert sci(math.sqrt(6) * HBAR, 3) == sci(EX_LEN * HBAR_P, 3)
EX_ANG = []
for m in range(L2, -L2 - 1, -1):
    tag = {2: "p2", 1: "p1", 0: "z0", -1: "m1", -2: "m2"}[m]
    c = m / math.sqrt(L2 * (L2 + 1))
    cp = val.add(f"s162-ex-cos-{tag}", sig(c, 4) if m != 0 else "0")
    a = angle1(f"s162-ex-th-{tag}", cone(L2, m))
    # the printed angle follows from the printed cosine
    assert f"{deg(math.acos(float(cp))):.1f}" == f"{a:.1f}", (m, cp, a)
    EX_ANG.append(a)

# Your turn, l = 1
for m, tag in ((1, "p1"), (0, "z0"), (-1, "m1")):
    angle1(f"s162-yt-th-{tag}", cone(1, m))

# Correspondence, l = 100
LBIG = 100
val.add("s162-big-l", str(LBIG))
BIG_LEN = decimals("s162-big-len", math.sqrt(LBIG * (LBIG + 1)), 1)   # 100.5
BIG_TH = angle1("s162-big-th", cone(LBIG, LBIG))           # 5.7
BIG_PCT = addv("s162-big-pct", 100 * (math.sqrt(LBIG * (LBIG + 1)) / LBIG - 1), 1)  # 0.5 %

# Misconception: l = 1 (length 1.41 hbar against hbar, 45.0 degrees)
angle1("s162-mis-th", cone(1, 1))

# ---------------------------------------------------------------------------------------
# Practice items and challenges
# ---------------------------------------------------------------------------------------
# P1 cross product of two B-F bonds of planar BF3, (1, 1, 0) and (-1, 0, 1): equal lengths, 120 degrees
PA, PB = (1, 1, 0), (-1, 0, 1)
PC = cross(PA, PB)
PCR = cross(PB, PA)
assert PC == (1, -1, 1) and PCR == (-1, 1, -1)
assert dot(PA, PA) == dot(PB, PB)
for name, vec in (("pa", PA), ("pb", PB), ("pc", PC), ("pcr", PCR)):
    for comp, c in zip("xyz", vec):
        val.add(f"s162-p1-{name}-{comp}", neg(c))
val.add("s162-p1-c2", str(dot(PC, PC)))                    # 3
P1LEN = addv("s162-p1-len", math.sqrt(dot(PC, PC)), 3)       # 1.73
val.add("s162-p1-a2", str(dot(PA, PA)))                    # 2
P1AB = int(math.sqrt(dot(PA, PA) * dot(PB, PB)))           # ab = 2
val.add("s162-p1-ab", str(P1AB))
P1DOT = dot(PA, PB)
val.add("s162-p1-dot", str(P1DOT))                         # 1
P1COS = P1DOT / math.sqrt(dot(PA, PA) * dot(PB, PB))
val.add("s162-p1-cos", exact(Fraction(P1DOT, int(math.sqrt(dot(PA, PA) * dot(PB, PB))))))  # -0.5
P1TH = angle1("s162-p1-th", math.acos(P1COS))               # 120.0, the bond angle of BF3
P1SIN = addv("s162-p1-sin", math.sin(math.acos(P1COS)), 3)  # 0.866
P1CHK = addv("s162-p1-chk", P1AB * P1SIN, 3)                  # 1.73
assert sig(P1CHK, 3) == sig(P1LEN, 3)

# P4 an electron at (100 pm, 0, 0) with velocity (0, 1.00e6, 1.00e6) m s-1 (illustrative)
X_PM = 100
val.add("s162-p4-x", str(X_PM))
P4X = add_sci("s162-p4-xm", X_PM * 1e-12, 3)                # 1.00 x 10^-10 m (numbers N4)
V_COMP = 1.00e6
P4V = add_sci("s162-p4-v", V_COMP, 3)                       # 1.00 x 10^6 m s-1
P4P = add_sci("s162-p4-p", ME_P * P4V, 3)                   # 9.11 x 10^-25 kg m s-1
assert sci(ME * V_COMP, 3) == sci(ME_P * P4V, 3)
P4L = add_sci("s162-p4-L", P4X * P4P, 3)                    # 9.11 x 10^-35 J s (each component)
P4LEN = add_sci("s162-p4-len", math.sqrt(2) * P4L, 3)       # 1.29 x 10^-34 J s
assert sci(math.sqrt(2) * P4X * ME * V_COMP, 3) == sci(math.sqrt(2) * P4L, 3)
P4RAT = addv("s162-p4-rat", P4LEN / HBAR_P, 3)              # 1.22 (length in units of hbar)
assert sig(math.sqrt(2) * P4X * ME * V_COMP / HBAR, 3) == sig(P4RAT, 3)

# P5 an f electron, l = 3
L3 = 3
val.add("s162-p5-l", str(L3))
val.add("s162-p5-n", str(2 * L3 + 1))                      # 7 orientations
val.add("s162-p5-ll1", str(L3 * (L3 + 1)))                  # 12
P5LEN = addv("s162-p5-len", math.sqrt(L3 * (L3 + 1)), 3)    # 3.46
P5JS = add_sci("s162-p5-Ljs", P5LEN * HBAR_P, 3)            # 3.65 x 10^-34 J s
assert sci(math.sqrt(12) * HBAR, 3) == sci(P5LEN * HBAR_P, 3)
for m in range(L3, -L3 - 1, -1):
    tag = {3: "p3", 2: "p2", 1: "p1", 0: "z0", -1: "m1", -2: "m2", -3: "m3"}[m]
    c = m / math.sqrt(L3 * (L3 + 1))
    cp = val.add(f"s162-p5-cos-{tag}", sig(c, 4) if m != 0 else "0")
    a = angle1(f"s162-p5-th-{tag}", cone(L3, m))
    assert f"{deg(math.acos(float(cp))):.1f}" == f"{a:.1f}", (m, cp, a)

# P6 smallest l with a smallest cone angle below 10 degrees: tan^2 theta = 1/l
TLIM = 10
val.add("s162-p6-lim", str(TLIM))
P6TAN = addv("s162-p6-tan", math.tan(math.radians(TLIM)), 4)        # 0.1763
P6TAN2 = addv("s162-p6-tan2", math.tan(math.radians(TLIM)) ** 2, 4)  # 0.03109
P6INV = addv("s162-p6-inv", 1 / math.tan(math.radians(TLIM)) ** 2, 4)  # 32.16
assert sig(1 / P6TAN2, 4) == sig(P6INV, 4)
LMIN = math.floor(1 / math.tan(math.radians(TLIM)) ** 2) + 1
assert deg(cone(LMIN, LMIN)) < TLIM < deg(cone(LMIN - 1, LMIN - 1))
val.add("s162-p6-l", str(LMIN))                            # 33
val.add("s162-p6-lb", str(LMIN - 1))                       # 32
decimals("s162-p6-th", deg(cone(LMIN, LMIN)), 2)          # 9.87
decimals("s162-p6-thb", deg(cone(LMIN - 1, LMIN - 1)), 2)  # 10.02

# ---------------------------------------------------------------------------------------
# Figure: five cones for l = 2, side view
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

R6 = math.sqrt(L2 * (L2 + 1))
MS = list(range(L2, -L2 - 1, -1))
fig, ax = plt.subplots(figsize=(3.25, 3.1))
# circle of radius 6^(1/2): every vector has this length
tt = np.linspace(0, 2 * math.pi, 400)
ax.plot(R6 * np.cos(tt), R6 * np.sin(tt), color=SLATEB, lw=0.7, ls=(0, (1.2, 1.6)))
# the z axis
ax.annotate("", xy=(0, 3.05), xytext=(0, -3.05),
            arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=0.8, mutation_scale=8))
ax.text(0.12, 2.98, "z", fontstyle="italic", ha="left", va="top", fontsize=9)
for m in MS:
    perp = math.sqrt(R6 ** 2 - m ** 2)
    # the cone, seen from the side: its other edge and its rim, dashed
    ax.plot([0, -perp], [0, m], color=BLUE, lw=1.0, ls=(0, (5, 2)))
    ax.plot([-perp, perp], [m, m], color=BLUE, lw=1.0, ls=(0, (5, 2)))
    # the vector itself, on the right-hand edge of its cone
    ax.annotate("", xy=(perp, m), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=GARNET, lw=1.4, mutation_scale=9,
                                shrinkA=0, shrinkB=0))
    lab = f"{m:d}".replace("-", "−")
    ax.text(perp + 0.16, m, f"$m_l$ = {lab}", color=GARNET, ha="left", va="center")
# angle of the m_l = 2 cone
th2 = cone(L2, 2)
arc = np.linspace(math.pi / 2 - th2, math.pi / 2, 50)
ax.plot(1.45 * np.cos(arc), 1.45 * np.sin(arc), color=SLATE, lw=0.7)
ax.text(0.1, 1.5, f"{EX_ANG[0]:.1f}°", ha="left", va="bottom", fontsize=7.5)
ax.set_xlim(-3.1, 4.25)
ax.set_ylim(-3.1, 3.1)
ax.set_aspect("equal")
ax.set_xlabel("Component perpendicular to the axis, in units of ħ")
ax.set_ylabel("Component along the axis, $L_z$/ħ")
XT = [-2, 0, 2]                                             # tick positions (layout)
ax.set_yticks(MS)
ax.set_xticks(XT)
for ext in ("pdf", "svg"):
    fig.savefig(os.path.join(FIG, "ch16_02_cones." + ext))
plt.close(fig)

with open(os.path.join(FIG, "ch16_02_cones.csv"), "w", newline="", encoding="utf-8") as fh:
    wtr = csv.writer(fh)
    # quantum number written "m sub l" in words, as in every long description and data table of
    # Chapter 16 (chapter reader, flag C14): a screen reader says "m underscore l" for m_l
    wtr.writerow(["m sub l", "L sub z/ħ", "component perpendicular to z/ħ", "angle to the z axis/°"])
    for m in MS:
        wtr.writerow([m, m, f"{math.sqrt(R6 ** 2 - m ** 2):.3f}", f"{deg(cone(L2, m)):.1f}"])

def num(x):
    """A printed number with a true minus sign (alt text and long description are literal text)."""
    return str(x).replace("-", "−")


def series(items):
    """A list in prose with the serial comma: 'a, b, and c'."""
    items = [num(i) for i in items]
    return ", ".join(items[:-1]) + ", and " + items[-1]


a_list = series(f"{a:.1f}" for a in EX_ANG)
heights = series(MS)
val.add("s162-fig2-alt", (
    f"Side view of the vector model for l = {L2}: five arrows of equal length end at heights "
    f"{heights} on the z axis, none along the axis."))
assert len(dict(val.items)["s162-fig2-alt"]) <= 150
val.add("s162-fig2-long", (
    f"The vertical axis is the component along the z axis in units of ħ, with ticks from "
    f"{num(min(MS))} to {num(max(MS))}, and the horizontal axis the component perpendicular to it, "
    f"with ticks from {num(XT[0])} to {num(XT[-1])}. A dotted circle about the "
    f"origin has the radius {EX_LEN}, the length of the angular momentum for l = {L2} in units of ħ. "
    f"Five solid arrows run from the origin to the circle and end at heights {heights}, "
    f"labeled with their values of m sub l. Each arrow is one edge of a cone about the z axis; the dashed lines show "
    f"the cone's other edge and its rim, seen from the side. The arrows make the angles {a_list} "
    f"degrees with the z axis, and the {EX_ANG[0]:.1f}-degree angle of the top arrow is marked. "
    f"The arrow for m sub l = 0 lies flat, along the horizontal axis. No arrow points along the axis."))

val.write()
print("ch16_02: values and figure written")
